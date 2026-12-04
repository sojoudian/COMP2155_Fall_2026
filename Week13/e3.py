# e3: a thread pool runs the Device class of Week 12 on the three routers.
# Each router gets a loopback and OSPF.
import telnetlib
import time
from concurrent.futures import ThreadPoolExecutor


class Device:
    def __init__(self, host, username, password):
        self.host = host
        self.username = username
        self.password = password

    def connect(self):
        self.tn = telnetlib.Telnet(self.host)
        self.tn.read_until(b"Username: ")
        self.tn.write(self.username.encode() + b"\n")
        self.tn.read_until(b"Password: ")
        self.tn.write(self.password.encode() + b"\n")

    def send(self, command):
        print(f"{self.host}: {command}")
        self.tn.write(command.encode() + b"\n")
        time.sleep(0.5)

    def show(self):
        return self.tn.read_all().decode()


def configure(r):
    router = Device(r["host"], "admin", "cisco123")
    router.connect()
    commands = ["enable", "cisco", "conf t", "int loopback 0",
                f'ip address {r["loopback_ip"]} 255.255.255.255', "exit",
                "router ospf 1", "net 0.0.0.0 0.0.0.0 area 0", "end",
                "terminal length 0", "show ip protocols", "exit"]
    for cmd in commands:
        router.send(cmd)
    output = router.show()
    print(f'===== {r["host"]} =====\n{output}')


if __name__ == "__main__":
    # the addresses from your table
    routers = [
        {"host": "10.0.0.254", "loopback_ip": "1.1.1.1"},
        {"host": "10.0.0.253", "loopback_ip": "2.2.2.2"},
        {"host": "10.0.0.252", "loopback_ip": "3.3.3.3"},
    ]

    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(configure, r) for r in routers]

    # Leaving the with block waits for the jobs to finish.
    # result() shows the error of a job, for example a wrong address.
    for job in jobs:
        job.result()
    print("All routers finished")

# e3: a Device class. Each router gets a loopback and OSPF.
import telnetlib
import time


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
        print(f"Sending command: {command}")
        self.tn.write(command.encode() + b"\n")
        time.sleep(0.5)

    def show(self):
        return self.tn.read_all().decode()


# the addresses from your table
routers = [
    {"host": "10.0.0.254", "loopback_ip": "1.1.1.1"},
    {"host": "10.0.0.253", "loopback_ip": "2.2.2.2"},
    {"host": "10.0.0.252", "loopback_ip": "3.3.3.3"},
]

for r in routers:
    router = Device(r["host"], "admin", "cisco123")
    router.connect()
    commands = ["enable", "cisco", "conf t", "int loopback 0",
                f'ip address {r["loopback_ip"]} 255.255.255.255', "exit",
                "router ospf 1", "net 0.0.0.0 0.0.0.0 area 0", "end",
                "terminal length 0", "show ip protocols", "exit"]
    for cmd in commands:
        router.send(cmd)
    print(router.show())

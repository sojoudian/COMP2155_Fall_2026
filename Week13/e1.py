# e1: one thread for each router. Each thread gets the router address
# as an argument and runs "show ip interface brief".
import telnetlib
import time
from threading import Thread


def show_brief(host):
    tn = telnetlib.Telnet(host)
    tn.read_until(b"Username: ")
    tn.write(b"admin\n")
    tn.read_until(b"Password: ")
    tn.write(b"cisco123\n")

    tn.write(b"terminal length 0\n")
    tn.write(b"show ip interface brief\n")
    tn.write(b"exit\n")
    time.sleep(1)

    output = tn.read_all().decode()
    print(f"===== {host} =====\n{output}")


if __name__ == "__main__":
    routers = ["10.0.0.254", "10.0.0.253", "10.0.0.252"]  # the addresses from your table

    workers = [Thread(target=show_brief, args=(host,)) for host in routers]

    for worker in workers:
        worker.start()

    for worker in workers:
        worker.join()  # Wait for the worker to finish.

    print("All routers finished")

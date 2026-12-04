# e2: add a static route on the three routers, first one router after
# the other, then with a group of threads. Compare the two times.
import telnetlib
import time
from threading import Thread


def add_route(host):
    tn = telnetlib.Telnet(host)
    tn.read_until(b"Username: ")
    tn.write(b"admin\n")
    tn.read_until(b"Password: ")
    tn.write(b"cisco123\n")

    tn.write(b"terminal length 0\n")
    tn.write(b"enable\n")
    tn.write(b"cisco\n")  # the enable password
    tn.write(b"conf t\n")
    tn.write(b"ip route 192.168.100.0 255.255.255.0 Null0\n")
    tn.write(b"end\n")
    tn.write(b"show ip route static\n")
    tn.write(b"exit\n")
    time.sleep(1)

    output = tn.read_all().decode()
    print(f"===== {host} =====\n{output}")


if __name__ == "__main__":
    routers = ["10.0.0.254", "10.0.0.253", "10.0.0.252"]  # the addresses from your table

    start = time.time()
    for host in routers:
        add_route(host)
    one_by_one = time.time() - start

    start = time.time()
    workers = [Thread(target=add_route, args=(host,)) for host in routers]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    with_threads = time.time() - start

    print(f"One router after the other: {one_by_one:.1f} seconds")
    print(f"With threads:               {with_threads:.1f} seconds")

# e2: add a static route on the three routers.
import telnetlib
import time

routers = ["10.0.0.254", "10.0.0.253", "10.0.0.252"]  # the addresses from your table

for host in routers:
    print(f"Connecting to {host}")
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

    print(tn.read_all().decode())

# e3: add a static route on the three routers.
import telnetlib
import time

# the addresses from your table
router1 = {"host": "10.0.0.254", "user": "admin", "password": "cisco123"}
router2 = {"host": "10.0.0.253", "user": "admin", "password": "cisco123"}
router3 = {"host": "10.0.0.252", "user": "admin", "password": "cisco123"}

routers = [router1, router2, router3]

for router in routers:
    print(f'Connecting to {router["host"]}')

    tn = telnetlib.Telnet(host=router["host"])

    tn.read_until(b"Username: ")
    tn.write(router["user"].encode() + b"\n")

    tn.read_until(b"Password: ")
    tn.write(router["password"].encode() + b"\n")

    tn.write(b"terminal length 0\n")
    tn.write(b"enable\n")
    tn.write(b"cisco\n")  # this is the enable password

    tn.write(b"conf t\n")
    tn.write(b"ip route 192.168.100.0 255.255.255.0 Null0\n")
    tn.write(b"end\n")
    tn.write(b"show ip route\n")
    tn.write(b"exit\n")
    time.sleep(1)

    output = tn.read_all()
    output = output.decode()
    print(output)
    print("#" * 50)

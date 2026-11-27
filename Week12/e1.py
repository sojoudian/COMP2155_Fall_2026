# e1: connect to R1 with telnet and run a command.
import telnetlib
import time

tn = telnetlib.Telnet("10.0.0.254")  # the R1 address from your table

tn.read_until(b"Username: ")
tn.write(b"admin\n")
tn.read_until(b"Password: ")
tn.write(b"cisco123\n")

tn.write(b"terminal length 0\n")
tn.write(b"show ip interface brief\n")
tn.write(b"exit\n")
time.sleep(1)

print(tn.read_all().decode())

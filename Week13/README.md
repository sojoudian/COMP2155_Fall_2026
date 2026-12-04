# Week 13: Threads with Python

One command installs `tessera` and starts three routers: R1 and R2 are Cisco 7200 routers, and R3 is a Cisco IOL router. Each router gets a free address of your LAN (Wi-Fi or cable). The Python files of this week use threads: they connect to the three routers with telnet (`telnetlib`) at the same time, not one router after the other.

## Step 1: Start the routers

### macOS and Linux

Open a terminal, and run this command:

```
curl -fsSL https://raw.githubusercontent.com/sojoudian/COMP2155_Fall_2026/master/Week13/setup.sh | bash
```

`sudo` asks for your password.

### Windows

Open PowerShell, and run this command:

```
irm https://raw.githubusercontent.com/sojoudian/COMP2155_Fall_2026/master/Week13/setup.ps1 | iex
```

1. Click "Yes" to start PowerShell as Administrator.
2. If Npcap is not installed, the Npcap installer opens. Click "I Agree", then "Install", then "Finish".

You can also install Npcap before you run the command. Download it from https://npcap.com/#download, and use the default options.

## Step 2: Find the router addresses

At the end, the script shows a table with the LAN address of each router:

```
LAN en0 (Wi-Fi) 10.0.0.0/24
ROUTER  INTERFACE        LAN ADDRESS
R1      FastEthernet0/0  10.0.0.254
R2      FastEthernet0/0  10.0.0.253
R3      Ethernet0/0      10.0.0.252
This computer and the other hosts on the LAN reach the routers at these addresses.
The routers see this computer as 10.0.0.251.
```

Your addresses are different.

| | |
|---|---|
| User | `admin` |
| Password | `cisco123` |
| Enable password | `cisco` |

The user `admin` starts in user mode (`R1>`). Type `enable` and the enable password to go to privileged mode (`R1#`).

The script uses only free addresses. If other hosts or another lab on your computer use some addresses, the script skips them and shows them on one line above the table:

```
week13: in use: 10.0.0.254 (aa:bb:cc:00:2c:00), 10.0.0.250 (this computer routes it to utun10: another lab)
```

## Step 3: Test the routers

Use the R1 address from your table. The address 10.0.0.254 is only an example:

```
ping 10.0.0.254
telnet 10.0.0.254
```

Do the same test with the R2 and R3 addresses. SSH is on too:

```
ssh -o KexAlgorithms=+diffie-hellman-group14-sha1 -o HostKeyAlgorithms=+ssh-rsa -o Ciphers=+aes128-cbc -o MACs=+hmac-sha1 admin@10.0.0.254
```

R3 is an IOL router: use `ssh admin@` and the R3 address, with no options.

## Step 4: Run the Python files

`telnetlib` is in Python 3.12 and older. Python 3.13 and later do not have it. On Python 3.13 and later, install it first:

```
python -m pip install standard-telnetlib
```

The files use the example addresses 10.0.0.254 (R1), 10.0.0.253 (R2) and 10.0.0.252 (R3). Change them to the addresses of your table before you run a file.

| File | What it does |
|---|---|
| `e1.py` | Starts one thread for each router, and gives the router address to the thread as an argument. Each thread runs `show ip interface brief`. |
| `e2.py` | Adds the static route `192.168.100.0/24` to `Null0` on R1, R2 and R3: first one router after the other, then with a group of threads. At the end, it shows the two times. |
| `e3.py` | A thread pool (`ThreadPoolExecutor`) runs the `Device` class of Week 12 on the three routers. It gives each router a loopback (1.1.1.1, 2.2.2.2, 3.3.3.3) and starts OSPF. |

Run a file from this folder, for example:

```
python e1.py
```

After `e3.py`, wait 60 seconds. Then connect to R1 and type:

```
show ip ospf neighbor
show ip route ospf
```

R1 shows R2 and R3 as neighbors, and the routes to 2.2.2.2 and 3.3.3.3.

The threads print at the same time, so the lines of the three routers can be mixed. Each thread prints the output of its router in one block, after the line `===== ADDRESS =====`.

The OSPF packets of the routers stay in the lab. They do not go to your LAN (`lan: isolate` in `week13.yaml`). Thus the routers of the other students on your LAN are not your neighbors.

### A router in PNETLab

If you use a router in PNETLab and a script stops with `ConnectionRefusedError`, type these lines on the router:

```
configure terminal
username admin secret cisco123
enable secret cisco
line vty 0 4
 transport input telnet ssh
 login local
end
write memory
```

## Step 5: Stop the routers

macOS and Linux:

```
sudo tessera lab down ~/.tessera/week13/week13.yaml
```

Windows (PowerShell as Administrator):

```
tessera lab down $HOME\.tessera\week13\week13.yaml
```

To start the routers again, do Step 1 again. The script keeps your saved configs (`write memory`) in the folder `.tessera/week13` of your home folder.

## Remove everything

This removes all that Step 1 did: the routers, the folder `.tessera/week13` (your saved configs too) and `tessera`.

macOS and Linux:

```
curl -fsSL https://raw.githubusercontent.com/sojoudian/COMP2155_Fall_2026/master/Week13/uninstall.sh | bash
```

Windows (click "Yes" for Administrator):

```
irm https://raw.githubusercontent.com/sojoudian/COMP2155_Fall_2026/master/Week13/uninstall.ps1 | iex
```

On Windows, it also removes the network adapter, the network profiles and the Wintun driver of tessera. If the script installed Npcap, it removes Npcap. If Npcap was on your computer before, the script asks first, because Wireshark and Nmap use Npcap too.

## Problems

- **`ModuleNotFoundError: No module named 'telnetlib'`.** Your Python is 3.13 or later. Run `python -m pip install standard-telnetlib`.
- **`e1.py` or `e2.py` shows `Exception in thread` and `TimeoutError` or `ConnectionRefusedError`.** The address in the file is not the address of a router, or the router does not run. The other threads continue. Change the address to the address of your table.
- **The script waits and shows nothing.** The address in the file is not the address of your router. Change it to the address of your table.
- **`Password:` again after `enable`.** The enable password is `cisco`, not `cisco123`.
- **Port 22910, 22920, 22930, 23910, 23920 or 23930 is in use.** Another lab on your computer uses the port. Stop that lab with `tessera lab down` and its `.yaml` file. Then do Step 1 again.
- **No table at the end.** Read the error above the table. Your computer must be on a LAN (Wi-Fi or cable).
- **"N free addresses in 10.0.0.0/24: want 4".** Your LAN has not enough free addresses. Stop your other labs with `tessera lab down`, or use another LAN. Then do Step 1 again.
- **`WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!` from `ssh`.** Your computer has an old key for this address. Remove it with `ssh-keygen -R 10.0.0.254` (use your address). Then connect again.
- **`%IP-4-DUPADDR` in `show logging` of a router.** Another host uses the address of the router. Do Step 1 again: the script finds new free addresses.

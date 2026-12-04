# e4: the important code of Week 13. The same job runs on the three
# routers at the same time: first with a group of threads, then with a
# thread pool.
import telnetlib
import time
from concurrent.futures import ThreadPoolExecutor
from threading import Thread


def run(host, command):
    tn = telnetlib.Telnet(host)
    tn.read_until(b"Username: ")
    tn.write(b"admin\n")
    tn.read_until(b"Password: ")
    tn.write(b"cisco123\n")

    tn.write(b"terminal length 0\n")
    tn.write(command.encode() + b"\n")
    tn.write(b"exit\n")
    time.sleep(1)

    output = tn.read_all().decode()
    print(f"===== {host} =====\n{output}")


if __name__ == "__main__":
    routers = ["10.0.0.254", "10.0.0.253", "10.0.0.252"]  # the addresses from your table

    # 1. A group of threads: one thread for each router.
    #    args gives the arguments to the function of the thread.
    workers = [Thread(target=run, args=(host, "show ip interface brief"))
               for host in routers]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()  # Wait for the thread to finish.
    print("All threads finished")

    # 2. A thread pool: the pool starts the threads and manages them.
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(run, host, "show clock") for host in routers]
    # Leaving the with block waits for the jobs to finish.
    # result() shows the error of a job, for example a wrong address.
    for job in jobs:
        job.result()
    print("All jobs finished")

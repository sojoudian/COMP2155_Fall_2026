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

    # 1. No threads: one router after the other.
    start = time.time()
    for host in routers:
        run(host, "show ip interface brief")
    one_by_one = time.time() - start

    # 2. A group of threads: one thread for each router.
    #    args gives the arguments to the function of the thread.
    start = time.time()
    workers = [Thread(target=run, args=(host, "show ip interface brief"))
               for host in routers]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()  # Wait for the thread to finish.
    with_threads = time.time() - start
    print("All threads finished")
    print(f"One router after the other: {one_by_one:.1f} seconds")
    print(f"With threads:               {with_threads:.1f} seconds")

    # 3. A thread pool: the pool starts the threads and manages them.
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(run, host, "show clock") for host in routers]
    # Leaving the with block waits for the jobs to finish.
    # result() shows the error of a job, for example a wrong address.
    for job in jobs:
        job.result()
    print("All jobs finished")

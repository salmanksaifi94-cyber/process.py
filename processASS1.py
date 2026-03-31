# Name='salman'
# Roll_No=2501840005
# Assignment=1



class Process:
    def __init__(self, pid, at, bt):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.ct = 0
        self.tat = 0
        self.wt = 0

# Taking input
n = int(input("Enter number of processes: "))
processes = []

for i in range(n):
    pid = f"P{i+1}"
    at = int(input(f"Enter Arrival Time for {pid}: "))
    bt = int(input(f"Enter Burst Time for {pid}: "))
    processes.append(Process(pid, at, bt))

# Display
print("\nPID\tAT\tBT")
for p in processes:
    print(f"{p.pid}\t{p.at}\t{p.bt}")


def fcfs(processes):
    processes.sort(key=lambda x: x.at)
    time = 0

    for p in processes:
        if time < p.at:
            time = p.at
        time += p.bt
        p.ct = time
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt

    print("\n--- FCFS ---")
    print("PID\tAT\tBT\tCT\tTAT\tWT")
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")

    
def sjf(processes):
    processes.sort(key=lambda x: x.at)
    completed = []
    time = 0
    ready = []

    while processes or ready:
        while processes and processes[0].at <= time:
            ready.append(processes.pop(0))

        if ready:
            ready.sort(key=lambda x: x.bt)
            p = ready.pop(0)
            time += p.bt
            p.ct = time
            p.tat = p.ct - p.at
            p.wt = p.tat - p.bt
            completed.append(p)
        else:
            time += 1

    print("\n--- SJF ---")
    print("PID\tAT\tBT\tCT\tTAT\tWT")
    for p in completed:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")


def calculate_avg(processes):
    total_wt = sum(p.wt for p in processes)
    total_tat = sum(p.tat for p in processes)
    n = len(processes)

    print("\nAverage Waiting Time:", total_wt / n)
    print("Average Turnaround Time:", total_tat / n)


# Copy original list for reuse
import copy

fcfs_list = copy.deepcopy(processes)
sjf_list = copy.deepcopy(processes)

fcfs(fcfs_list)
calculate_avg(fcfs_list)

sjf(sjf_list)
calculate_avg(sjf_list)
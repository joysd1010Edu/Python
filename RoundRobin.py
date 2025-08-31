n = int(input("Enter number of processes: "))

processes = []
burst_time = []
for i in range(n):
    processes.append("P" + str(i+1))
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    burst_time.append(bt)

time_quantum = int(input("Enter Time Quantum: "))

remaining = burst_time[:]
print(remaining)
waiting_time = [0] * n
turnaround_time = [0] * n 
time = 0

while True:
    done = True
    for i in range(n):
        if remaining[i] > 0: 
            done = False 
            if remaining[i] > time_quantum: 
                time += time_quantum 
                remaining[i] -= time_quantum 
            else: 
                time += remaining[i] 
                waiting_time[i] = time - burst_time[i] 
                turnaround_time[i] = time
                remaining[i] = 0 
    if done:
        break

print("\nProcess | BT | WT | TAT")
for i in range(n):
    print(f"{processes[i]:>7} | {burst_time[i]:2} | {waiting_time[i]:2} | {turnaround_time[i]:3}")

print("\nAverage Waiting Time =", sum(waiting_time)/n)
print("Average Turnaround Time =", sum(turnaround_time)/n)

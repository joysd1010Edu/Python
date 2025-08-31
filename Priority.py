process=[]
number_of_process=int(input("Enter the number of process: "))
for i in range(number_of_process):
    process_id = i + 1
    burst_time = int(input(f"Enter burst time for process {i+1}: "))
    priority = int(input(f"Enter priority for process {i+1} (lower number means higher priority): "))
    process.append({'id': process_id, 'burst_time': burst_time, 'priority': priority})
process.sort(key=lambda x: x['priority'])
for i in range(len(process)):
    if i == 0:
        waiting_time = 0
    else:
        waiting_time += process[i-1]['burst_time']
    process[i]['waiting_time'] = waiting_time

for i in range(len(process)):
    process[i]['turnaround_time'] = process[i]['burst_time'] + process[i]['waiting_time']

for i in range(len(process)):
    print(f"Process ID: {process[i]['id']}, Burst Time: {process[i]['burst_time']}, Waiting Time: {process[i]['waiting_time']}, Turnaround Time: {process[i]['turnaround_time']}")

average_waiting_time = sum(p['waiting_time'] for p in process) / len(process)
average_turnaround_time = sum(p['turnaround_time'] for p in process) / len(process)

print(f"Average Waiting Time: {average_waiting_time}")
print(f"Average Turnaround Time: {average_turnaround_time}")

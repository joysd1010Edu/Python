n = int(input("Enter number of processes: "))
m = int(input("Enter number of resources: "))

alloc = []
print("Enter Allocation matrix:")
for i in range(n):
    alloc.append(list(map(int, input().split())))

maxm = []
print("Enter Max matrix:")
for i in range(n):
    maxm.append(list(map(int, input().split())))

avail = list(map(int, input("Enter Available resources: ").split()))

need = [[maxm[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]
finish = [0]*n
safe_seq = []

while len(safe_seq) < n:
    done = False
    for i in range(n):
        if not finish[i] and all(need[i][j] <= avail[j] for j in range(m)):
            avail = [avail[j] + alloc[i][j] for j in range(m)]
            safe_seq.append(i)
            finish[i] = 1
            done = True
    if not done:
        break

if len(safe_seq) == n:
    print("Safe sequence:", " -> ".join("P"+str(i) for i in safe_seq))
else:
    print("System is in UNSAFE state")

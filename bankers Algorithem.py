
# Name='salman'
# Roll_No=2501840005
# Assignment=1


n = 5  # processes
m = 3  # resources

allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2]
]

maximum = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3]
]

available = [3, 3, 2]


need = []
for i in range(n):
    row = []
    for j in range(m):
        row.append(maximum[i][j] - allocation[i][j])
    need.append(row)

print("Need Matrix:")
for row in need:
    print(row)

finish = [False] * n
safe_sequence = []
work = available.copy()

while len(safe_sequence) < n:
    found = False
    for i in range(n):
        if not finish[i]:
            if all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += allocation[i][j]
                safe_sequence.append(i)
                finish[i] = True
                found = True
    if not found:
        break

if len(safe_sequence) == n:
    print("System is in SAFE state")
    print("Safe sequence:", safe_sequence)
else:
    print("System is NOT in safe state")
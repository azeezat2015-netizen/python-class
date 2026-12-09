# Step 1: validate input with a while loop
while True:
    n = int(input("Enter a number N (1-20): "))
    if 1 <= n <= 20:
        break
    print("Invalid! Must be between 1 and 20.")

# Step 2: descending triangle using for + range()
for row in range(n):
    for num in range(n, row, -1):   # row 1: N..1, row 2: N..2, ... last row: N
        print(num, end=" ")
    print()

# Step 3 & 4: non-multiples of N from 1 to N*2, using continue and break
count = 0
for i in range(1, n * 2 + 1):
    if i % n == 0:
        continue            # skip multiples of N
    print(i)
    count += 1
    if count == 5:
        break               # stop after 5 non-multiples
n = int(input("Enter a positive integer N: "))
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i, end=" ")
print()
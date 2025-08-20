n = int(input("Enter an integer N: "))
if n == 0:
    count = 1
else:
    count = 0
    temp_n = abs(n)
    while temp_n > 0:
        temp_n //= 10
        count += 1
print(f"The number {n} has {count} digits.")
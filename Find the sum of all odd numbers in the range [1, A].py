a = int(input("Enter an integer A: "))
odd_sum = 0
for i in range(1, a + 1):
    if i % 2 != 0:
        odd_sum += i
print(f"The sum of odd numbers in the range [1, {a}] is: {odd_sum}")
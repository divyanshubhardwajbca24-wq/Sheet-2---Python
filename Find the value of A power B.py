a = int(input("Enter integer A: "))
b = int(input("Enter integer B: "))
result = 1
for _ in range(b):
    result *= a
print(f"The value of {a}^{b} is: {result}")
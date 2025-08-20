a = int(input("Enter an integer A: "))
even_sum = 0
for i in range(1, a + 1):
    if i % 2 == 0:
        even_sum += i
print(f"The sum of even numbers between 1 and {a} is: {even_sum}")
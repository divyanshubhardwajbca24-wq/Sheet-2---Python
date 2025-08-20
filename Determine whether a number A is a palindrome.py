a = int(input("Enter an integer A to check if it's a palindrome: "))
original_a = a
reversed_a = 0
while a > 0:
    digit = a % 10
    reversed_a = (reversed_a * 10) + digit
    a //= 10

if original_a == reversed_a:
    print("Yes")
else:
    print("No")
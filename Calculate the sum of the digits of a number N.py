n = int(input("Enter an integer N: "))
digit_sum = 0
temp_n = abs(n)
while temp_n > 0:
    digit_sum += temp_n % 10
    temp_n //= 10
print(f"The sum of the digits is: {digit_sum}")
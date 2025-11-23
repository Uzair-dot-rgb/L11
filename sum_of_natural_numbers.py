n = int(input("Enter the value you want to find the sum of : "))
sum = 0
i = 1

while i <= n:
    sum = sum + i
    i = i + 1
print(f"Sum of first {n} natural numbers is : {sum}")
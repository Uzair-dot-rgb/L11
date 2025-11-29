num = int(input("Enter your number : "))
digit = 0
while num > 0:
    digit += 1
    num = num // 10
    print("Number of digits : ", digit)

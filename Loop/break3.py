#Take 10 numbers from the user. stop if input is 0.

for i in range(10):
    num = int(input("Enter number: "))

    if num == 0:
        break
    print(num)
# print number 1 to 50 except multiples of 4.

for i in range(1, 51):
    if i % 4 == 0:
        continue
    print(i)
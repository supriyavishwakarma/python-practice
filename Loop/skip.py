#skip numbers divisible by 3 b/t 1 and 30.

for i in range(1, 31):
    if i % 3 == 0:
        continue
    print(i)
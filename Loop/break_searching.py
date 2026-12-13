nums = (1,4,9,16,25,36,49,64,81,100)
x = 36

index = 0
while index < len(nums):
    if nums[index] == x:
        print("Found at index", index)
        break          #no need to ckeck further
    index += 1

    print("End of search")




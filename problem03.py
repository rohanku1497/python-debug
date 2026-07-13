def remove_even(numbers):
    new=[]
    for num in numbers:
        if num % 2 != 0:
            new.append(num)

    return new


nums = [2, 4, 5, 6, 7, 8]

print(remove_even(nums))
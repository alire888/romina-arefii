def second_largest(numbers):
    largest = None
    second = None

    for num in numbers:
        if largest is None or num > largest:
            second = largest
            largest = num
        elif num != largest and (second is None or num > second):
            second = num

    return second


# تست
numbers = [12, 5, 20, 8, 20, 15, 12]
print(second_largest(numbers))      # خروجی: 15
print(second_largest([7, 7, 7]))    # خروجی: None
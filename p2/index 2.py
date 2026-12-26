def find_duplicates(numbers):
    seen = []
    duplicates = []

    for num in numbers:
        if num in seen:
            if num not in duplicates:
                duplicates.append(num)
        else:
            seen.append(num)

    return duplicates


# تست
numbers = [5, 2, 8, 5, 3, 2, 5, 9]
print(find_duplicates(numbers))     # خروجی: [5, 2]
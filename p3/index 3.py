def count_vowels(text):
    count = 0

    for letter in text.lower():
        if letter in "aeiou":
            count = count + 1

    return count


text = input("Enter a text: ")
result = count_vowels(text)
print(result)
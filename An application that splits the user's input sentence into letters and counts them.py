
text = input("Enter your text: ")
letter_count = {}

for letter in text:
    if letter in letter_count:
        letter_count[letter] += 1
    else:
        letter_count[letter] = 1

print("Results:")
for letter, count in letter_count.items():
    print(f"'{letter}':", count)




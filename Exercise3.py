word = "pynative"
print(f"Original String is {word}")
print("Printing only even index chars")
for i in range(0, len(word), 2):
    print(word[i])



word = "pynative"
print(f"Original String is {word}")
print("Printing only even index chars")
for char in word[::2]:
    print(char)


word = "pynative"
print(f"Original String is {word}")
print("Printing only odd index chars")
for i in range(1, len(word), 2):
    print(word[i])


word = "pynative"
print(f"Original String is {word}")
print("Printing only odd index chars")
for char in word[1::2]:
    print(char)
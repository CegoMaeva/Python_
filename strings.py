print('It\'s a sunny day')
print("She said \"hi\"")
print("Line 1\nLine 2")

#For text on many lines, use three quotes. Python keeps the line breaks you type.
poem = """Roses are red,
... violets are blue."""
print(poem)

word = "Python"
print(word[0])
print(word[3])
#Negative indexes count from the end. -1 is the last character.
print(word[-1])

print(word[0:2])
print(word[2:6])
print(word[:3])
print(word[-3:])

word = "J" + word[1:]
print(word)

name = "Ada"
age = 36
print(f"{name} is {age} years old.")
print(f"Total: {2 + 3}")

print("{} is {} years old.".format("Ada", 36))
print("Price: {:.2f}".format(4.5))
print("{city}, {country}".format(city="London", country="UK"))


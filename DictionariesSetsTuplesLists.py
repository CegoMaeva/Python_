fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[-1])
print(len(fruits))
fruits.append("date")
print(fruits)
fruits[1] = "blueberry"
print(fruits)
print("cherry" in fruits)

a = [1, 2]
b = a
b.append(3)
print(a)

#Tuples: fixed sequences
#A tuple looks like a list, but you write it with parentheses and it cannot change. Use a tuple for a group of values that belong together and should not change, such as a point with an x value and a y value:
point = (4, 9)
print(point[0])
print(len(point))

x, y = point
print(x)
print(y)
print(type((5)))
print(type((5,)))

#Dictionaries: look up by key
#A dictionary stores pairs. Each pair has a key and a value. You use the key to find the value. Use a dictionary when you know the name of an item and want its value, such as a price for a fruit:
prices = {"apple": 0.5, "banana": 0.25}
print(prices["apple"])
prices["cherry"] = 0.75
print(prices)
print(prices.get("kiwi"))
print(prices.get("kiwi", 0))
print("banana" in prices)

#Sets: unique items
#A set stores items with no duplicates. It also does not keep a fixed position for each item. You write a set with curly braces, like a dictionary, but without the key-value pairs. Use a set when you want to know which items are in a group, and you do not want the same item twice:
tags = {"python", "backend", "python"}
print(len(tags))
tags.add("api")
print("api" in tags)
print(sorted(tags)) #The second "python" is not stored, so the set has two items. The sorted function returns the items as a list in alphabetical order. Use sorted when you want to print a set in a stable order, because the order of items in a set can differ from one run to another.

a = {1, 2, 3, 4}
b = {3, 4, 5}
print(sorted(a & b))
print(sorted(a | b))
print(sorted(a - b))
#a & b gives the items in both sets: 3 and 4.
#a | b gives all items from both sets, with no duplicates.
#a - b gives the items in a that are not in b: 1 and 2.


#EXERCISES
scores=[70,85,90]
scores.append(100)
print(scores)
print(scores[-1])
print(len(scores))

stock={"pen":12}
print(stock["pen"])
print(stock.get("pencil", 0))
print(stock)
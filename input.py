# username = input("Enter your username: ")
# print(f"Hello, {username}! Welcome to the program.")

# age = int(input("Enter your age: "))
# print(f"Hello {username}! You will be {age+1} years old next year.")

# prototype = ("This is the end.")
# print(prototype, sep="-")
# print("No new line here", end=" ")
# print("same line continues.")

# fruits = ["apple", "banana", "cherry"]
# print(fruits)
# print(fruits[0], fruits[-1])   # index starts at 0; -1 is the last
# print(fruits[0:2])             # slicing works like strings
# print(len(fruits))
# print("banana" in fruits)

# fruits = ["apple", "banana", "cherry"]
# fruits.append("mango")          # add to the end
# fruits.insert(1, "kiwi")        # add at a position
# fruits.extend(["lemon", "pear"])# add many
# print(fruits)

# # fruits.remove("banana")         # remove by value
# # last = fruits.pop()             # remove and return the last item
# # print(last, fruits)

# # fruits[0] = "green apple"       # change by index
# # del fruits[1]                   # delete by index
# print(fruits)
# print(fruits.index("mango"), fruits.count("mango"))

# num = [4, 5, 1, 5, 7, 6, 4, 9]
# num.reverse()
# print(num)
# num.sort()
# print(num)

# words = ["hello", "world", "python"]
# words.append("programming")
# words.sort(key=len)  # sort by length of the words
# print(words)

# person = {"name": "Alice", "age": 30, "city": "New York"}
# print(person)
# person["Email"] = "alice@gmail.com"
# person["Phone"] = "123-456-7890"
# print(person)
# taken_out = person.pop("age")
# print(taken_out, person)
# print(person["name"])
# del person["Email"]
# print(person)
# if (person["city"] == "New York"):
#     print("Alice lives in America.")
# else:
#     print("Alice does not live in New York.")
# print(person.get("Email", "Alice ko email xaina yesma."))  
# print(person.get("Village", "Not found"))
# print(person["name"])
# print(person)
# print(person.values())
# print(person.items())
# print(person.keys())

# nums = {1,2,2,3,3,3}
# print(nums)
# # a = set(nums)
# # print(a)
# # nums.add(4)
# # nums.discard(2)
# # print(nums)
# b = nums.pop()
# print(b, nums)
names = ["Asha", "Ravi", "Maya"]
scores = [90, 75, 82]

for name, score in zip(names, scores):        # two lists together
    print(name,":", score)

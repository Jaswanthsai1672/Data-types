# Store 5 subjects in a list. Ask the user to enter a subject name. If it exists, print "Found", else "Not Found".
# subjects = ["English", "Telugu", "Hindi", "Maths", "Science"]
# sub = input("enter subject name:")
# if sub in subjects:
#     print("found")
# else:
#     print("not found")

# Create a list of marks. If the average is ≥ 50, print "Pass", else "Fail".
# marks =[70,80,75,45,85,50]
# average = sum(marks)/ len(marks)
# print("average:", average)
# if average >=50:
#     print ("pass")
# else:
#     print("fail")

# # Check if the first and last elements of a list are equal.
# num = [10,20,30,40,10]
# if num[0] == num [-1]:
#     print("equal")
# else:
#     print("not equal")

# Create a list of strings. Print "Contains Python" if "Python" is in the list.
# languages = ["Java", "Python", "C"]
# if "Python" in languages:
#     print("Contains Python")

# Create a list of 5 numbers. Print the largest and smallest numbers.
# num = [5,10,20,1,5]
# print ("Largest:", max(num))
# print ("Smallest:", min(num))

# # Count how many times "apple" appears in a list.
# fruits =["apple", "banana", "apple", "orange", "apple"]
# count = fruits.count("apple")
# print(count)

# Store 5 numbers in a list. Print only the even numbers.
# num = [1,2,3,4,5]
# for i in num:
#     if i % 2 == 0:
#         print(i)

# # Check if a list is empty.
# num = []
# if len(num) == 0:
#  print("list is empty")
# else:
#  print ("list is not empty")

# Create a list of 5 numbers. If all numbers are positive, print "All Positive", else "Contains Negative".
# numbers = [1,2,3,4,5]
# if all(num >0 for num in numbers):  
#    print("All positive")
# else:
#    print("contains nagative")

# # Store 5 numbers in a tuple. Check if the number 10 is present.
# num = (1,2,3,4,5)
# if  5 in num:
#     print("5 is present")
# else:
#     print("5 is not present")

# Create a dictionary with student names as keys and marks as values. Check if "Rahul" is in the dictionary.
# students = { "Jaswanth" :90,"Sai" : 85, 'Challa':95}
# if "Jaswnth" in students:
#     print("Jaswanth exists")
# else:
#     print("Jaswanth not exists")

# Take a string input and check if it contains "Python".
# a = int(input("enter first num:"))
# b = int(input("enter second num:"))
# if a == b:
#     print("equal")
# elif a>b:
#     print("first is greater")
# else:
#     print("second is greater") 

# Check if a number is divisible by 2 OR 5.
# num = int(input("enter a num:"))
# if num % 2 == 0 or num % 5 == 0:
#     print("Divisible")
# else:
#     print("not divisible")

# Create a dictionary with 3 employees and their salaries. Print the salary of the employee with the highest pay.
# employees = { "Jaswanth": 100000,"Sai": 50000, "Challa":100000}
# height = max(employees, key=employees.get)
# print("Highest salary employee:", height)
# print("Salary:",employees [height])

# Check if a string entered by the user contains both "a" and "b".
# text = input("enter a string:")
# if "a" in text and "b" in text:
#     print("Cotain both")
# else:
#     print("does not contain")

# Store 5 subjects in a tuple. Ask the user to enter a subject name. If it exists, print "Subject Found", else "Not Found".
# subjects = ("maths,telugu,english,physics,chemistry")
# sub = input("enter subject:")
# if sub in subjects:
#     print("subject found")
# else:
#     print("not found")

# Check if a number entered by the user is both even and between 10 and 50.
# num = int(input("enter a number"))
# if num % 2 == 0 and 10 <= num <=50:
#     print("Valid Number")
# else:
#     print("Invalid Number")

# # Convert a string to uppercase.
# text = "python"
# print(text.upper())

# Convert a string to lowercase.
# text = "PYTHON PROGRAMMING"
# print(text.lower())

# Remove extra spaces from a string.
# text = "  Python"
# print(text.strip())

# Split a string into a list of words.
# text = "I love Python"
# word = text.split()
# print(word)

# Replace one word in a string with another.
# text = "I love Python"
# new_text = text.replace("Java","C")
# print(new_text)

# # Join a list of words into a single string.
# word = ["Java","C","Python","HTML"]
# result = " ".join(word)
# print(result)

# Count how many times a letter appears in a string.
# text = "Jaswanth"
# print(text.count("a"))

# # Find the position of a character in a string.
# text = "Sai"
# print(text.find("a"))

# Check if a string contains only letters and numbers.
# text = "Python123"
# print(text.isalnum())

# Check if a string contains only digits.
# a = "123"
# print(a.isdigit())

# # Add an element to the end of a list.
# num = [1,2,3,4,5]
# num.append(6)
# print(num)

# Add multiple elements to a list at once.
# num = [1,2,3,4,5]
# num.extend([6,7,8,9,10])
# print(num)

# # Insert an element at a specific position in a list.
# num = [1,2,3,5,6]
# num.insert(4,7)
# print(num)

# # Remove a specific element from a list.
# num = [1,2,3,4,6]
# num.remove(6)
# print(num)

# # Remove the last element from a list.
# num = [1,2,3,4,5,6]
# num.pop()
# print(num)

# Arrange the elements of a list in ascending order.
# num = [5,3,4,2,1]
# num.sort()
# print(num)

# Reverse the order of elements in a list.
# num  = [1,2,3,4,5]
# num.reverse()
# print(num)

# # Find the position of an element in a list.
# num = [1,2,3,4,5]
# print(num.index(5))

# # Count how many times a number appears in a list.
# num = [1.2,3,2,4,3,5,3]
# print(num.count(3))

# Remove all elements from a list.
# num = [10,20,30,40,50]
# num.clear()
# print(num)

# print all keys of a dictionary.
# student = {"name":"Jaswanth","age":24}
# print(student.keys())

# # print all values of a dictionary.
# student = {"name":"Sai","id":1,"age":24}
# print (student.values())

#Print all key-value pairs of a dictionary.
# student = {"name":"Challa", "age": 24, "id":2 }
# print(student.items())

# Access the value of a key safely.
# student = {"name":"Sai","age":24}
# print(student.get("age"))

#Add a new key-value pair to a dictionary.
# student = {"name":"Challa","age":24}
# student["id"] = 3
# print(student)

# #Remove a specific key from a dictionary.
# student = {"name":"Sai","age":24,"id":2}
# student.pop("id")
# print(student)

# # Remove the last inserted item from a dictionary.
# student = {"name":"challa","age":24,"marks":100}
# student.popitem()
# print(student)

# Check if a key exists in a dictionary.
# student = {"name":"Challa","marks":100,"age":24,"id": 1}
# if "name" in student:
#     print("key exists")
# else:
#     print("key not exists")

# Create a dictionary with given keys and the same default value.
# values ={"a, b, c, d"}
# new_dict = dict.fromkeys(values,0)
# print(new_dict)

# Make a copy of a dictionary.
# student = {"name":"Jaswanth","age":24}
# new_dict = dict.copy(student)
# print(new_dict)

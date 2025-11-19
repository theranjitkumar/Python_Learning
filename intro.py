'''
🐍 Introduction to Python

Python is a high-level, easy-to-read programming language used for:

✔ Web development
✔ Data science
✔ Machine learning
✔ Automation
✔ App development
✔ Scripting
✔ Game development

Python is popular because:

It has simple, English-like syntax

It works on all platforms (Windows, Mac, Linux)

It has huge community support

Thousands of ready-made libraries

🔹 1. Python Syntax (Very Simple)
Example:
print("Hello, Python!")


Output:

Hello, Python!


This shows how simple Python is — no semicolons, no class needed!

🔹 2. Variables in Python

You don’t need to declare the type.

name = "Ranjit"
age = 30
is_active = True

# 🔹 3. Data Types
# Type	Example

String	"Hello"
Integer	10
Float	3.14
Boolean	True
List	[1, 2, 3]
Tuple	(4, 5, 6)
Dictionary	{"name": "Ranjit", "age": 30}

# 🔹 4. If-Else Example
age = 20

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# 🔹 5. Loop Example
# For Loop:
for i in range(5):
    print("Number:", i)

# 🔹 6. Function Example
def greet(name):
    return "Hello, " + name

print(greet("Ranjit"))

# 🔹 7. Class and Object Example
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def details(self):
        return f"{self.name} is {self.age} years old"

s1 = Student("Ranjit", 30)
print(s1.details())

# 🔹 8. Real-Life Example: Add Two Numbers
a = 10
b = 20
sum = a + b
print("Total:", sum)

⭐ Conclusion

Python is one of the easiest and most powerful languages.
If you keep practicing these basics, you can easily move toward:

Django / Flask (web development)

Pandas / NumPy (data science)

Machine learning

Automation scripts

API development

'''
# Keep coding and have fun! 🐍

for i in range(3):
    print("Happy Coding!")

def say_hello():
    return "Hello, World!"
print(say_hello())



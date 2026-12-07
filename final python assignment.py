#1Q ( Python Fundamentals )

name = input("Enter name: ")

age = input("Enter age: ")

city = input("Enter city: ")

print(name, age, city)

#2Q

num1 = float(input("Enter first number: "))

num2 = float(input("Enter second number: "))

print("Addition =", num1 + num2)

print("Subtraction =", num1 - num2)

print("Multiplication =", num1 * num2)

print("Division =", num1 / num2)

print("Modulus =", num1 % num2)

#3Q

length = float(input("Enter length: "))

width = float(input("Enter width: "))

area = length * width

perimeter = 2 * (length + width)

print("Area =", area)

print("Perimeter =", perimeter)

#4Q

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Temperature in Fahrenheit =", fahrenheit)

#5Q

num = float(input("Enter a number: "))

if num > 0:
    print("Positive Number")

elif num < 0:
    print("Negative Number")

else:
    print("Zero")


 #6Q

num = int(input("Enter a number: "))

if num % 2 == 0:

    print("Even Number")

else:
    print("Odd Number")


  #7Q

a = float(input("enter your first number:"))

b = float(input("enter your second number:"))

c = float(input("enter your third number:"))


if a >= b and a >= c:
   
   print("Greatest Number =", a)

elif b >= a and b >= c:

    print("Greatest Number =", b)

else:
    print("Greatest Number =", c)


  #8Q

year = int(input("enter your year:"))

if year % 4 == 0:

    print("leap year")
else:
    print("non leap year")

#9Q

m1 = float(input("Enter marks of Subject 1: "))
m2 = float(input("Enter marks of Subject 2: "))
m3 = float(input("Enter marks of Subject 3: "))
m4 = float(input("Enter marks of Subject 4: "))
m5 = float(input("Enter marks of Subject 5: "))

total = m1 + m2 + m3 + m4 + m5

percentage = total/5

print("percentage =",percentage,"%")

if percentage >= 90:
    print("grade:A+")

elif percentage >= 80:
    print("grade:A")

elif percentage >=70:
    print("grade:B")

elif percentage >=60:
 print("grade:C") 

else:
    print("grade:fail")


#10Q

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

op = input("Enter +, -, *, / : ")

if op == "+":
    print(a + b)

elif op == "-":
    print(a - b)

elif op == "*":
    print(a * b)

elif op == "/":
    print(a / b)

else:
    print("Invalid Operator")

   
   #11Q ( Loops and Number Problems)

for i in range(1,101):

 print(i)

 #12Q

 num = 10

for i in range(1, 11):
 
 print(num, "x", i, "=", num * i)

#13Q

n = 10

sum = n * (n + 1) // 2

print("Sum =", sum)

#14Q

num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial =", factorial)


#15Q

num = int(input("Enter a number: "))

reverse = 0

while num > 0:

    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed Number =", reverse)

#16Q

num = int(input("Enter a number: "))

count = 0

while num > 0:
    count += 1
    num = num // 10

print("Number of Digits =", count)

#17Q

num = int(input("Enter a number: "))

original = num

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome Number")

else:
    print("Not a Palindrome Number")

 #18Q

num = int(input("Enter a number: "))

if num > 1:
 
 for i in range(2,num):
     
  if num % i == 0:

   print("not a prime number" )
   break

  else:
     print("prime number")

 else: 
    print("not a prime number")


 #19Q

 for num in range(2, 101):
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num)


  #20Q

n = int(input("Enter number of terms: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):

    print(a, end=" ")

    c = a + b

    a = b

    b = c


#21Q (Strings)

    string = input("Enter a string: ")

reverse = ""

for i in string:

    reverse = i + reverse

print("Reversed String =", reverse)


#22Q

string = input("Enter a string: ").lower()

vowels = 0

consonants = 0

for ch in string:

    if ch in "aeiou":

        vowels += 1
    elif ch.isalpha():
        consonants += 1

print("Vowels =", vowels)

print("Consonants =", consonants)


#23Q

string = input("Enter a string: ")

reverse = string[::-1]

if string == reverse:

    print("Palindrome String")
else:
    print("Not a Palindrome String")

#24Q

string = input("Enter a string: ")

for ch in set(string):

    print(ch, "=", string.count(ch))


#25Q

sentence = input("Enter a sentence: ")

words = sentence.split()

longest = words[0]

for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest Word =", longest)

#26Q

string = input("Enter a string: ")

result = string.replace(" ", "")

print("String without spaces =", result)

#27Q

string = input("Enter a string: ")

upper = 0

lower = 0

digit = 0

special = 0

for ch in string:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    else:
        special += 1

print("Uppercase Letters =", upper)

print("Lowercase Letters =", lower)

print("Digits =", digit)

print("Special Characters =", special)


#28Q ( Lists, Tuples, Sets and Dictionaries)

numbers = [10, 20, 1, 90, 200]

largest = numbers[0]

smallest = numbers[0]

for num in numbers:

    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print("Largest =", largest)

print("Smallest =", smallest)

#29Q

numbers = [1, 2, 3, 2, 4, 1, 5]

unique_numbers = list(set(numbers))

print(unique_numbers)

#30Q

numbers = [100,200,500,1000]

largest = second_largest = float('-inf')

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print("second Largest =", second_largest)

#31Q

numbers = [10, 15, 22, 33, 40, 51]

even = []
odd = []

for num in numbers:

    if num % 2 == 0:
        even.append(num)

    else:
        odd.append(num)

print("Even Numbers:", even)
print("Odd Numbers:", odd)

#32Q

list1 = [10,20,30,40,50]

list2 = [60,70,80,90,100]

merged = list1 + list2
merged.sort()

merged =("final list:", merged)

#33Q

list1 = [0, 5, 10 , 20]

list2 = [0, 15,30,45]

common = []

for item in list1:
    if item in list2:
        common.append(item)

print("Common Element:", common)

#34Q

students = {
    "DHRUV": 85,
    "KASAK": 90,
    "KASHISH": 88,
    "SHIVAM": 95,
    "ASHIMA": 93}


highest_student = max(students, key=students.get)

print("Highest Scorer:", highest_student)

print("Marks:", students[highest_student])

#35Q

sentence = input("Enter a sentence: ")

words = sentence.split()

frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word Frequency:")

for word, count in frequency.items():
    print(word, ":", count)

#36Q

set1 = {1, 2, 3, 4}

set2 = {3, 4, 5, 6}

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)

print("Difference (set1 - set2):", set1 - set2)
print("Difference (set2 - set1):", set2 - set1)

#37Q

numbers = (10, 20, 30, 40, 50)

total = sum(numbers)
average = total / len(numbers)

maximum = max(numbers)

minimum = min(numbers)

print("Sum =", total)
print("Average =", average)
print("Maximum =", maximum)
print("Minimum =", minimum)


#38Q ( Functions and Modules)

def gcd(a, b):
    while b != 0:
      a, b = b, a % b
    return a

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("GCD =", gcd(num1, num2))

#39Q

def even_list(lst):

    return [i for i in lst if i % 2 == 0]

print(even_list([1,2,3,4]))

#40Q

def fact(n):
    if n == 1:
     return 1
    return n * fact(n-1)

print(fact(5))

#41Q

def total(*args):

 return sum(args)

print(total(10,20,30))

#42Q

def show(**kwargs):

 for k, v in kwargs.items():

  print(k, ":", v)
show(name="Shivam", age=22)

#43Q

data = [("a",10), ("b",30), ("c",20)]

data.sort(key=lambda x: x[1])

print(data)


#44Q(OOPS)

class Student:

 def __init__(self, name, marks):
        self.name = name
        self.marks = marks

def grade(self):
        if self.marks >= 90:
            return "A+"
        return "A"

s = Student("Shivam", 95)

print(s.grade())

#45Q

class Bank:
   def __init__(self):
        self.__balance = 1000
 
   def show(self):
    print(self.__balance)

b = Bank()
b.show()

#46Q

class Employee:
    def __init__(self, name):
        self.name = name

class Manager(Employee):
    pass

class Developer(Employee):
    pass

m = Manager("Shivam")
print(m.name)

#47Q

class Car:
    def start(self):
        print("Car starts with a key.")

class Bike:
    def start(self):
        print("Bike starts with a self-start button.")

car = Car()
bike = Bike()

car.start()
bike.start()

#48Q

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

c = Circle(5)
r = Rectangle(10, 4)
t = Triangle(8, 6)

print("Circle Area =", c.area())
print("Rectangle Area =", r.area())
print("Triangle Area =", t.area())


#49Q(File Handling)

# Write student names
file = open("students.txt", "w")
file.write("Rahul\n")
file.write("Aman\n")
file.write("Neha\n")
file.write("Priya\n")
file.write("Riya\n")
file.close()

# Read names
file = open("students.txt", "r")
print("Students:")
print(file.read())
file.close()

# Append names
file = open("students.txt", "a")
file.write("Karan\n")
file.write("Simran\n")
file.close()

# Count students
file = open("students.txt", "r")
students = file.readlines()
print("Total Students =", len(students))
file.close()

#50Q

balance = 0

try:
    deposit = float(input("Enter deposit amount: "))

    if deposit < 0:
        raise ValueError("Negative deposit not allowed")

    balance += deposit

    withdraw = float(input("Enter withdrawal amount: "))

    if withdraw > balance:
        raise ValueError("Insufficient balance")

    balance -= withdraw

    print("Transaction Successful")
    print("Final Balance =", balance)

except ValueError as e:
    print("Error:", e)

 #conclusion
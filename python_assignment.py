#Q1

age = int(input("enter age: "))

if age < 13:
    print("child")

elif 13 <= age <= 19:
    print("teenager")

elif 20 <= age <= 59:
    print("adult")

else:
    print("senior citizen")

#Q2

num = int(input("enter a number: "))

if num > 0:
    print("positive")

elif num < 0:
    print("negative")

else:
    print("zero")

#Q3

marks = int(input("enter marks: "))

if 90 <= marks <= 100:
    print("grade: a")

elif 80 <= marks <= 89:
    print("grade: b")

elif 70 <= marks <= 79:
    print("grade: c")

elif 60 <= marks <= 69:
    print("grade: d")

else:
    print("grade: f")

num = int(input("enter a number: "))

#Q4

if num % 2 == 0:
    print("even")
else:
    print("odd")

#Q5

username = input("enter username: ")
password = input("enter password: ")

if username == "admin":
    if password == "1234":
        print("login successful")
    else:
        print("incorrect password")
else:
    print("invalid username")

#Q6

balance = int(input("enter account balance: "))

withdraw = int(input("enter withdrawal amount: "))

if withdraw > balance:
    print("insufficient balance")

else:
    if withdraw % 100 == 0:
        print("withdrawal successful")

    else:
        print("enter amount in multiples of 100")

 #Q7

for i in range(1, 21):
   
   print(i)       

#Q8

num = int(input("enter number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

#Q9

for i in range(2, 51, 2):

    print(i)

 #Q10

n = int(input("enter n: "))
total = 0

for i in range(1, n + 1):
    total += i

print("sum =", total)

#Q11

i = 10

while i >= 1:

    print(i)
    
    i -= 1

#Q12

password = '7890'

is_correct = False

while is_correct == False:

    userinput = input('enter your password')
    if (userinput == password):

        print('password is correct')
        break;
    
    else:
        print('password is incorrect')
        
        print('-------------')

#Q13

secret = 7

guess = 0

while guess != secret:

 guess = int(input("guess the number: "))

print("correct guess!")

#Q14

for i in range(1, 21):

    if i == 13:

     break

    print(i)

#Q15

for i in range(1, 21):

    if i % 2 != 0:

     continue

    print(i)

    #Q16

while True:

    num = int(input("enter number: "))

    if num == 0:

     print("program stopped")

     break

#Q17

while True:

    name = input("enter student name: ")

    total = 0
    fail = False

    for i in range(1, 6):
        marks = int(input("enter marks for subject " + str(i) + ": "))
        total += marks
        if marks < 33:
            fail = True

    percentage = total / 5

    if fail:
        grade = "fail"
    else:
        if percentage >= 90:
            grade = "a"

        elif percentage >= 80:
            grade = "b"

        elif percentage >= 70:
            grade = "c"

        elif percentage >= 60:
            grade = "d"

        else:
            grade = "f"

    print("name:", name)
    print("total:", total)

    print("percentage:", percentage, "%")
    print("grade:", grade)

    choice = input("do you want to enter another student? (yes/no): ")
    if choice == "no":

        break

    elif choice != "yes":
        
        continue


#add two numbers

def add_numbers (a,b):

    print(a+b)

add_numbers(13,13)    

#even/odd

def check_even_odd(n):

    if n % 2 == 0:

        print("even")

    else:
        print("odd")

num = int(input("enter a number: "))

check_even_odd(num)


#largest_number

def find_largest(a, b, c):

    return max(a, b, c)

x = int(input("enter first: "))

y = int(input("enter second: "))

z = int(input("enter third: "))

print("largest =", find_largest(x, y, z))


#factorial

number = 7 # factorial number 

result = 1 # factorial output  # 1 2 6 24 120 720 5040

for i in range(1,number+1): # range(1,8) [1,2,3,4,5,6,7]

    result = result * i

print(result)

#square

a = [num ** 2 for num in range (1,10)]

print(a)

#even

a = [num ** 2 for num in range (1,10)if(num % 2 == 0)]

print(a)

#uppercase

words = ["python", "java", "html", "css"]

uppercase_words = [word.upper() for word in words]

print(uppercase_words)

#filter words

words = ["apple", "cat", "banana", "dog", "grapes"]

filtered_words = [word for word in words if len(word) > 4]

print(filtered_words)
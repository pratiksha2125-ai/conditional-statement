

# if statement example

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Number is positive")

# if-else example
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("Number is Even")
# else:
#     print("Number is Odd")

# if-elif-else example

# marks = int(input("Enter marks: "))

# if marks >= 75:
#     print("Distinction")
# elif marks >= 60:
#     print("First Class")
# elif marks >= 50:
#     print("Second Class")
# else:
#     print("Fail")

# nested if example

# age = int(input("Enter age: "))
# citizen = input("Are you a citizen (yes/no)? ")

# if age >= 18:
#     if citizen == "yes":
#         print("Eligible to vote")
#     else:
#         print("Not a citizen")
# else:
#     print("Not eligible to vote")

# year=int(input("Enter a year:"))

# if(year%4==0 and year %100!=0) or (year %400==0):
#     print("Leap year")

# else:
#     print("Not leap year")num = int(input("Enter a number: "))

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive Number")
# elif num < 0:
#     print("Negative Number")
# else:
#     print("Zero")

# simple login system

# username=input("Enter a username:")
# password=input("Enter a password:")

# if username=="Pratiksha" and password=="1234":
#     print("Login successfully")
# else:
#     print("Invalid Username or Password")

# check character type

# ch=input("Enter a character:")

# if ch.isalpha():
#     print("Alphbets")
# elif ch.isdigit():
#     print("Digit")
# else:
#     print("Special character")

# check vowel or consonat
# ch = input("Enter a character: ")

# if ch in ('a','e','i','o','u','A','E','I','O','U'):
#     print("Vowel")
# else:
#     print("Consonant")

# simple ATM withdraw amount
balance = int (input("Enter your bank balance:"))

amount = int(input("Enter withdrawal amount: "))

if amount <= balance:
    balance = balance - amount
    print("Withdrawal successful")
    print("Remaining Balance:", balance)
else:
    print("Insufficient Balance")
# print("Hello World")
# x=5
# print(x)
# y=10
# print(y)
# z=86
# print(z)

# Increment
# a=12
# b=a+1
# print(b)

#if else
# a= int(input("Enter a number: "))
# if a > 15:
#     print("a is greater than 15")
# else:
#     print("a is less than or equal to 15")

#Logial Operators
# a=3
# b=7
# c=2
# d=7
# print(a!=b and c!=d)

# #input
# a=input()
# print("Value of a="+a)

#Conditional statements
# age=int(input("Enter a age: "))
# if age>=18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

#Find a number is positiv and even
# num = int(input("Enter a number: "))
# #if the reminder when divided by 2 is 0 then it is even
# if num > 0:
#     if num % 2 == 0:
#         print("The number is positive and even")
#     else:
#         print("The number is positive but odd")
# else:
#     if num%2 == 0:
#         print("The number is negative and even")
#     else:
#         print("The number is negative but odd")

#Find the largest number among three numbers
# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# c = int(input("Enter the third number: "))

# if a >b and a >c:
#     print("The largest number is:", a)
# elif b >a and b >c:
#     print("The largest number is:", b)
# elif c >a and c > b:
#     print("The largest number is:", c)      
# else:
#     print("All numbers are equal.")

#Looping statements
# a=1
# b=101
# for i in range(a,b):

# a=1
# b=11
# for i in range(a,b,2):
#     print(i)

# a=10
# b=0
# for i in range(a,b,-1):
#     print(i)

# a=10
# b=0
# for i in range(a,b,-1):
#     if i%5==0:
#         print(i)

#while loop
# i=10
# while i>0:
#     print(i)
#     i=i-1

# i=1
# while i<=10:
#     print(i)
#     i=i+1

#infinite loop
# i=11
# while i!=10:
#     print(i)


#Funtion/Method
# def printMyName(name):
#     print("My name is "+name)

# printMyName("Arch")

from itertools import count


def addTwoNumbers(a,b):
 return(a+b)
# addTwoNumbers(5,10)

# areturn=addTwoNumbers(5,10)
# print(areturn)
# breturn=addTwoNumbers(15,20)
# print(breturn)  
# creturn=addTwoNumbers(25,30)
# print(creturn)

# sum=addTwoNumbers(5,10)+addTwoNumbers(15,20)+addTwoNumbers(25,30)
# print(sum)

#Array
#[]
#List
#a=3
# arr=[1,2,3,4,5]
# # print(arr)
# print(arr[2])


# arr=[]
# arr.append(4)
# arr.append(5)       
# arr.append(6)
# print(arr)

#get input from user and store in array
# a=3
# arr=[]
# arr.append(int(input()))
# print(arr)

# a=int(input())
# arr=[]
# arr.append(a)
# print(arr)

#Array in all languages does not allow you to store different types of data in the same array. But in python we can store different types of data in the same array.    
#but list in python can store different types of data in the same list.
# arr=[1,2,3,4,5,"Arch",True]
# print(arr)

#How tp prnt all the elements of an array
# arr=[1,2,3,4,5,"Arch",True]
# for i in arr:
#   print(i)

#Need to access all array values and manipulate then at once
#as this is a repeated step to be performed we can use for or while loop to access all the values of an array and manipulate them at once.
# for i in range(0,6,2):
#     print(i)

#String
mystring='Hello\'s World'
# print(mystring)
#mystring[0]  - 'H' in interative window
#mystring[0:4] - 'Hell'
mystring.lower()  - 'hello\'s world'
mystring.upper()  - 'HELLO\'S WORLD'    
mystring.count('hello') - Does not count as it is case sensitive
mystring.count('Hello') - 1
mystring.count('l')  - 3
mystring.find('l') - 2 - Returns the index of the first occurrence of the specified value
mystring.replace('Hello', 'Help') - 'Help\'s World' - Replaces a specified value with another value 
 




#List Operations
#mylist=["apple","banana","cherry","orange","kiwi","melon","mango"]
# print(mylist[1])
# print(mylist[1:4])
#print(mylist[0:4:2])
#Slicing
# print(mylist[2:6:3])
#Negative Indexing - Start from the end of the list
# print(mylist[-1])
# print(mylist[:4])
# print(mylist[2:])
#For negative inde, step is important to get the correct output
# print(mylist[-1:-4:-1])

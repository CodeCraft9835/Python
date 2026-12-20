print("Hello world !")

#Indentation 
if (5>2):
    print("5 is greater than 2" , end=" ")
    print("I am having more indentation")

"""
The is a 
multiline 
comment way 
but it's actually
a multiline string
way to print
as we dont assing this to 
any of the variable python will understand its
as a string literal only and cant print it

"""



# Variable declartion in python
x = 5
print(x)
print(type(x))
x = "Apurva"
print(x)
print(type(x))


# Global and local variable concept

x = "awesome"

def myfunc():
    x = "fantastic"
    print("Python is " + x)
myfunc()
print("Python is " + x)


def name():
    global naam
    naam = "Apurva Dutta"
    print(naam)
name()
print(naam)

# Datatypes :
c = 3 + 5j
print(type(c))

"""
How to generate random numbers in python?

"""
import random
print(random.randrange(1,10))


# String literal :
s = """ Hello , Apurva !
How are you ?
 """
print(s[1])
for x in s:
    print(x)
print(len(s))
print("Apurva" in s)
print(s.upper())
print(s.lower())
print(s.strip())
print(s.replace("Apurva" ,"Shree"))
print(s.split(","))

#Formmated strings :
age = 50
text = f"My age is {age}"
print(text)


# Python operators :

# 1 )  Arithmatix operators :

a = 5
b= 2

print( a + b)
print( a - b )
print( a * b )
print( a / b )
print( a % b )
print( a**b )
print( a // b )


# Start from Python Lists :
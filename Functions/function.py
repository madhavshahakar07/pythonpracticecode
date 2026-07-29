"""

#this is  a comment

name = input("Enter your name: ")
# using string functions to manipulate the name
name = name.strip()
name = name.capitalize()
name = name.title()
print("Hello,", name, end="/") 
print("david")




print(" hi this is a quote inside the string \"hello\" ")
print(f"hello, {name}!")

"""

def hello(to="world"):
    print("hello,", to,sep="/")


name = input("Enter your name: ").strip()
hello(name)


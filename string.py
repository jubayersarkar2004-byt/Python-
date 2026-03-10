str ="this is a string.\nwe are creating it in python"
#str2 = 'jubayer'
#str3 = """this is also string"""

print(str)

"""
Strings:
string is a data type that stores a sequence of characters

==>Basic Opration

->concatenation
   "hello"+"world" ----> "helloWorld"


->length of str
len(str)

"""

str1 = "apna college"
str2 = "jubayer"

#concatenation
final_str = str1+str2

print(final_str)

print(str2)

str4 = str1 + " " + str2
print("concatenated string:", str4)

print(str1+str2)

#length of str
print("length of concatenated string:", len(str2))

"""string indexing and slicing

A p n a   c o l l e g e
0 1 2 3 4 5 6 7 8 9 10 11 =>#indexing
-12 -11 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1 => #negative indexing
 

"""

#string indexing
print(str1[0])#first character
print(str1[5])#space
print(str1[-1])#last character
print(str1[-2])#second last character
print(str1[3])#nd character

#SLICING

print("===>Slicing<===")
print(str1[0:4])#apna
print(str1[5:])#college
print(str1[:6])#apna c
print(str1[:])#apna college
print(str2[1:len(str)])
print(str2[1:])#ubayer
print(str2[:4])#juba
print(str2[:])#jubayer
print(str2[-5:-1])#ubay
print(str2[-5:])#ubayer
print(str2[:-1])#jubayer


#string functions

str5 = "hello world"
print(str5)
print("removed whitespace:",str5.strip())#remove leading and trailing whitespace
print("uppercase:",str5.upper())#convert to uppercase
print("lowercase:",str5.lower())#convert to lowercase
print("replaced string:",str5.replace("hello","hi"))#replace hello with hi
print("split string:",str5.split())#split the string into a list of words
print("split at 'o':",str5.split("o"))#split the string at o
print("ends with '  ello  ':",str5.endswith("  ello  "))#check if the string ends with three spaces
print("starts with '   he':",str5.startswith("   he"))#check if the string starts with three spaces and he
print("index of 'world':",str5.find("world"))#find the index of the first occurrence of world
print("count of 'l':",str5.count("l"))#count the number of occurrences of l
print("capitalized:",str5.capitalize())#capitalize the first character of the string
print("titlecased:",str5.title())#capitalize the first character of each word in the string

print("=========>practice<=======")

#wap to input users first name and print its length

name = input("enter your first name: ")
print("length of your first name:", len(name))
 

 #wap to input a string and print the number of words in the string
sentence = input("enter a sentence: ")
words = sentence.split()#split the sentence into a list of words
print("number of words in the sentence:", len(words))

print("words in the sentence:", words)

#wap to find the occurence of $ in a string

str6 = "hi there, how are you? $100 is the price of the product. $50 is the discount."

print("number of occurrences of '$':", str6.count("$"))

#wap to check if a string starts with "hello" and ends with "world"
str7 = "hello there, welcome to the world"
print("starts with 'hello':", str7.startswith("hello"))
print("ends with 'world':", str7.endswith("world"))
print("starts with 'hi':", str7.startswith("hi"))
print("ends with 'hi':", str7.endswith("hi"))

print("=========>challenge<=======")
print("\n")
# a hard question: wap to input a string and print the number of vowels in the string
vowels = "aeiouAEIOU"
count = 0
input_str = input("enter a string: ")
for char in input_str:
    if char in vowels:
        count += 1
print("number of vowels in the string:", count)
print("number of consonants in the string:", len(input_str) - count)



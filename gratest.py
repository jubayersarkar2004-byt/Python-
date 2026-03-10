#wap to input the greatest of 3 numbers by the user.


value1 = int( input("Enter a for max find and is it miltiply by 7: "))
value2 = int( input("enter b: "))
value3 = int( input("ENTER c: "))

if(value1 >= value2 and value1 >= value3):
      print("GREATEST NUMBER:",value1)
elif(value2 >= value1 and value2 >= value3):
    print("GREATEST NUMBER:",value2)      
else:
    print("GREATEST NUMBER :",value3)



#one line code using max()
print("GREATES NUMBER:", max(value1,value2,value3))

#one line code using min()
print("GREATES NUMBER:", min(value1,value2,value3))

#wap to check is a number is mutiple of 7 or not

if(value1 % 7 == 0):
     print(value1,"is multiply by 7")
else:
     print(value1,"is not multiply by 7")     
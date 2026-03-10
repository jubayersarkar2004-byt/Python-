#nested if
# if(condition1):
#   if(condition2):
#     do something
#  else:
#   do something else
# else:
#   do something else
# example

age = 20

if(age >= 18):
    print("can vote ans can drive")
    if(age >= 21):
        print("can drink alcohol")
    else:
        print("cannot drink alcohol")
else:
    print("cannot vote and cannot drive")
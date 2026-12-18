# cantrol flow and loop :
# DAY 2 :
# a = int(input("enter your age : "))
'''
if (a >19 ):
  print("you can vote now\nThank you ;)")

elif(a == 19):
  print("Apply for voter Id card first : ")
elif(a == 0):
  print("Lwda pakad")
else:
  print("you can not vote ;( ")
'''
# MATCH CASE : similar to switch case in other languages 
'''
match a :
  case 1 :
     print("laawde paida to ho ja phale ")
  case 18:
     print("18 ka ho gya to kya voter card to banwa phale jhatuu")
  case 19:
    print("you can vote now :)")
  case _:
    print("Lawde gaad mara koi bhi button daba vote to modi ji ko hi jaye gi ;)")


# FOR LOOP : used to itrate over a list arrray etc...

for i in range(1, 6):
  print(i)

a = int(input("Enter a value to writ its table : "))
for i in range(1, 11):
 print("a X ",i, "=", a*i)
'''
# WHILE LOOP :Never ending loop until the given condition is true . EX ;
'''
count = 1 
while count > 0:
  count = count +1 
  print(count)
  if count ==  69:
    break #    cancel the execution of this loop 
'''

# Q1
'''
check = int(input("Enter number to check "))

if(check > 0 ):
  print("numbeer is Positive ")
elif (check < 0):
  print("Number is negative ")
else:
  print("number is equal to 0")

#Q2

num = int(input("Enter value to check Even or Odd : "))

if( num % 2) == 0:
  print("Value is even ;)") 
else:
  print("Value is odd ;)")

#Q3 :-

day = int(input("Ener a day number "))

match day:
  case 1:
    print("Monday")
  case 2 :
    print("tuesday")
  case 3:
    print("wednessday")
  case 4:
    print("Thrusday")
  case 5 :
    print("Fiday")
  case 6:
    print("Saturday")
  case 7 :
    print("Sunday")
  case 8:
    print("you live on mars...")

#Q4

fst_num = int(input("Enter first value : "))
sec_num = int(input("Enter second value : "))

oper = int(input("Enter operator to perform : \n 1. add \n 2. sub \n 3. multi \n 4.divide \n"))

match oper:
  case 1:
    print ("Add of thr value is : ", fst_num + sec_num)
  case 2:
    print ("Subtract of thr value is : ", fst_num - sec_num)
  case 3:
    print ("Multiplication of thr value is : ", fst_num * sec_num)
  case 4:
    print ("Divide of thr value is : ", fst_num // sec_num)
  case 5:
    print("Bsdk opton dekhh ke ..")

#method 2 asking user in symbols pof operators....


fst_num = int(input("Enter first value : "))
sec_num = int(input("Enter second value : "))

oper = int(input("Enter operator to perform : ))

match oper:
  case " + ":
    print ("Add of thr value is : ", fst_num + sec_num)
  case " - ":
    print ("Subtract of thr value is : ", fst_num - sec_num)
  case " * ":
    print ("Multiplication of thr value is : ", fst_num * sec_num)
  case " / ":
    print ("Divide of thr value is : ", fst_num // sec_num)
  case _:
    print("Bsdk opton dekhh ke ..")

#Q5
num = int(input("Enter value for print table : "))
for i in range(1,11):
  print(num,"X ",i,"=",num*i)
'''
#Q6
'''
sum = 0 
for i in range(1, 101):
 sum = sum + i  
print("Sum opf all numbers from 1 to 100 : ", sum)

sum = 0
i = 1
while i < 101:
  sum += i
  i += 1
print(sum)

password = "bhanuanshika143"
enter_password = input("Enter password to login : ")

while(enter_password != password):
  enter_password = input("Wrong password !! try again :  ")
print("Success ! you are loged in ... ")


num = 25
print(int(str(num)[:: -1]))

for i in range(1, 11):
  if(i == 7):
    break
  print(i)

for i in range(1, 11):
  if(i == 5):
    continue
  print(i)

for i in range(1, 5):
  if(i == 3):
    pass
  print(i)
'''
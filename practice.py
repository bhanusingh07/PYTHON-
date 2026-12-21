# PRACTICING PROGRAMS ..... 

#Q1: even or odd 
'''
def even_odd(num):
  if (num%2 ) == 0:
    print("Input is even",num)
  else:
    print("Input is odd", num)
    return num

num = int(input("Enter num to check even or odd : "))
reault = even_odd(num)

#LARGER IN THREE INPUT 
def large(num1,num2,num3):
  if(num1>num2) and (num1>num3):
      print(f"{num1} is the first and  largest value")
  elif (num2>num1)and(num2>num3):
     print(f"{num2} is the second and largrst value")
  else:
      print(f"{num3} is the third and largest value")
 
num1 = int(input("first value ? : "))
num2 = int(input("sec value ? : "))
num3 = int(input("third value ? : "))
result = large(num1,num2,num3)

print("#=========CALCULATOR========#")
value = int(input("Enter first value "))
value_sec = int(input("Enter second value "))
print("CHOSE  OPERATION TO PERFORM \t"
"\n1.ADD"
"\n2.subtract" 
"\n3.division"
"\n4.multiplication")
operation = int(input("Enter operation number : "))

match operation:
   case 1:
      print("ADDITON is :",value+value_sec)
   case 2:
      print("ADDITON is :",value-value_sec)
   case 3:
      print("ADDITON is :",value/value_sec)
   case 4:
      print("ADDITON is :",value*value_sec)'''

num_table = int(input("Enter number for generate table : "))
for  i in range(1,11):
   print(num_table ,"X ",i,  "=",i*num_table)


# module caling 

import hl_module

n = int(input("enter total number obtained : "))
m = int(input("enter total number of subjects : "))

print(hl_module.cal_percentage(n,m))
print(hl_module.factorial(5))

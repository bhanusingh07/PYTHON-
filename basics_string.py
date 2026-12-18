# STRINGS : sTRING IS DEFINE AS A DATA TYPE WHICH STORE THE CHARQACTER DATA OR WHICH STORE THE DATA IN CHARACTER FORMATE EX :- 
'''
name = "BHANU" # B   H  A   N   U 
print(name[0]) # 0   1  2   3   4 
print(name[1]) # -5 -4  -3 -2  -1 
print(name[2])
print(name[3])
print(name[4])

print(name[-1])#[(LENGTH OF STRING) 5 - 1(POSITION OF ELEMENT)]= 4
print(name[-2])#[(LENGTH OF STRING) 5 - 2(POSITION OF ELEMENT)]= 3
print(name[-3])#[(LENGTH OF STRING) 5 - 3(POSITION OF ELEMENT)]= 2
print(name[-4])#[(LENGTH OF STRING) 5 - 4(POSITION OF ELEMENT)]= 1
print(name[-5])#[(LENGTH OF STRING) 5 - 5(POSITION OF ELEMENT)]= 0
                  
#STRING SLICING : variable[ 0 : 10 : n ]
                        # start end skip
                                  #(n-1) form for 1 = 0
#for example : 
name = "Bhanu353424"
print(name[0:11:3])
'''

#STRING METHODS 
# uper and lower 
'''
s = " Hlw world  "
print(s.upper(),s)
print(s.lower(),s)
print(s.capitalize(),s)
print(s.title(),s)
'''
# strip cases
''' 
print(s.strip(),s)
print(s.lstrip(),s)
print(s.rstrip(),s)
'''
# Finding

# var = "bhanu is bad and bad and bad person "
# print(var.find("bad"))

#Replacing
# print(var.replace("bad", "good"))

# #spliting and joining 

# fruit = 'apples,banana,Pineapple'
# print(fruit.split(","))
# print(",".join(['apples', 'banana', 'Pineapple']))

'''text = 'Python123'
print(text.isalpha())
print(text.isdigit())
print(text.isalnum())
print(text.isspace())'''

#STRING FORMATING (f-STRING)
'''template = "Dear {} you are amazing . take this {}$ back "
'''
a = "jatin"
a1 = 1000000
b = 'rahul'
b1 = 20
c = 'meena'
c1 = 4000

'''s1 = template.format(a,a1)
print(s1)

# or 
print(f"{a} you are amazing . take this {a1}$ back")
print(f"{b} you are amazing . take this {b1}$ back")
print(f"{c} you are amazing . take this {c1}$ back")
'''
#q1
'''name = "Bhanu pratap singh"

print(name[0])
print(name[len(name)-1])
print(len(name))'''
#q2
'''text = "Python programming "

print(text[0:6])
print(text[6:12])

print(text[1::2])

print(text[::-1])'''

#q3

var = " i love python proggramming  "
print(var.strip())
print(var.lstrip())
print(var.rstrip())
print(var.title())
count = 0
for 'ch = o' in var :
  count += 1
print('The o appere in string',count,"time")
#q5
ca = "123abc"
print(ca.isalnum())
#q6
'''template = "My  name is {} and I am {} year old "

f_t = template.format("jhon","25")
print(f_t)
'''
# by  F string
'''a = "john"
a1 = 25
print(f"My name is {a} and I am {a1} year old")'''
#q7
'''sen = "Coding in Python is fun "
print(sen.replace("fun","awesom"))
print(sen.find("Python"))
print(sen.upper())'''
#q8
'''cou_string =  input("Enter  a string to check vowles in it :")
count = 0
for "aeiou" in cou_string:
  count +=1
print(f"There are {count} VOWELS )'''
#q9
'''in_string = input("Enter string to check palandrom ")

if in_string == in_string[::-1]:
  print("string is pelindrome")
'''



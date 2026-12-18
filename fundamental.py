
# Python basics ... 
print("hellow world") # PRINT 
print("hellow bhanu ")
print("hellow singh")

age = 34 # VALUE ASSIGN 

bhanu = 'bhanu is a name ' # STRING ASSIGN

print(bhanu)

a = 10
print(a)
print(type(a)) # typecating  
b = str(a) # changing the data type via storing into new variable 
print(b)
print(type(b))

pi = 3.1416
print(type(pi))
                #CHANGING THE PI DATA TYPE
t = int(pi)
print(type(t))

# TAKING INPUT FROM USER : 
name = input("Enter your name : ")
age = int(input("Enter  your age : "))

print( "hi ,{name} you are {age} year old")


# Escape sequence : 

print("hellow \n world")
print("hellow \t world")
print("hellow \\ world")
print("hellow 'world'")
print('hellow "world" ')
print('bhanu is a bad guy and '"good guy" ,5,sep=" , ")

# print statments :  
# PYHTON OPERATORS 
# Arthmatic operators 

a = 100
b =  2

print(" a + b = " ,a + b)
print(" a - b = " ,a - b)
print(" a * b = " ,a * b)
print(" a % b = " ,a % b)
print(" a / b = " ,a / b)
print(" a // b = " ,a // b)

#Conditional Operator ( Boolean TRUE OR FALSE ) 

print( a > 4) 
print( a < 4)
print( a >= 4)
print( a <= 4)
print(a == 4)#Is a equal to 4 ?
print(a == 100)#Is a equal to 100 ?
print(a != 4)#Is a is not equal to 4 ?

# LOGICAL OPERATORS : OPERATION ON BOOLEAN
# AND , OR , NOT 

c = True
d = False

# LOCIGAL OPERATOR 
# 1.And operator 
print(c and c)
print(c and d)
print(d and c)
print(d and d)

# OR operator 

print(c or c)
print(c or d)
print(d or c)
print(d or d)

#NOT operator 
print(not(c))
print(not(d))
'''

#Assigment operator 
'''
a = 42 
print(a)

a += 4 #add 4 then equal
print(a)

a -= 4 #sub 4 then equal
print(a) 

a *= 2#multi by 2 then equal
print(a)

a /= 2 #div by 2 then equal
print(float(a))

a %= 2 # module by 2 then equal
print(a)

a //= 2 #floar div by 2  then equal
print(a)

a **= 2 #exponential by 2 then equal
print(a)
'''
# PYUTHON PRECTICE SET 1 : 
#Q1
'''
print("Hello, World! Welcome to Python")
print("Twinkle, twinkle, little star,\nHow I wonder what you are!")
'''
#Q2
'''
name = "Bhanu"
age = 23
height =6.1
is_student = True

print("The name of the student is " + name + ". He is "+str(age) + " year old and his heiight is " + str(height) + " and is he a student : "+ str(is_student))
'''
#Q3
'''
fav_food = input("tell me your favourate food : ")
print("Wow I also like ",fav_food)
'''
#Q4
'''
num1 = int(input("Enter your fst value : "))
num2 = int(input("Enter your sec value : "))

sum = num1 + num2
diff = num1 - num2
prod = num1 * num2
quot = num1 / num2

print('sum of values :' ,sum)
print('Difference of values :',diff )
print('Product of values :' ,prod)
print('Quotient of values :',quot )

#Q5
num = int(input("Enter your value : "))

#Method 1

num_square = num1 * num1
num_cube =  num1 * num1 * num1
print("Square of the value: ",num_square)
print("cube of the value: ",num_cube)

#Method 2 : 

print("Square of the value is : ",num**2)
print("Cube of the value is : ",num**3)

#Q6
print('Harry said, "Python is awesome!"\nThis is on a new line.\nThis is a tab -> \t <- here')

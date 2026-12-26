# To handel the errors in python we use try snf expect where try is in the start of an function and expect is give a error statement but our code still in work ..

# while True :
#   try:
#    a = int(input("Enter the value 1 :"))
#    b = int(input("Enter the value 2 :"))
#    print(f"the divide is {a / b}")

#   # except Exception as e:
#   #   print("something error",e)
#   except ZeroDivisionError:
#     print("hye you cant divide by 0")
#   except ValueError as e :
#     print("There is a error in typecasting",e)
  
# Raising an error in python giving an error to user with a specific note 

n1 = int(input("Enter your 1st : "))
n2 = int(input("Enter your 2nd : "))

if n2 == 0 :
  raise ValueError("dont divide with zero ;)") 

print(f"the divide is {n1/n2}")

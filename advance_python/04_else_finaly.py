# esle is used when the try block have no errors in it 
# Finally is used in an function and it doese not depend on the try block means it print the finaly statement every time ..
try:
  n1 = int(input("Enter your 1st : "))
  n2 = int(input("Enter your 2nd : "))

  print(f"the divide is {n1/n2}")
except Exception as e:
  print(e)
else: #  it only exicute when  the try block have no error 
  print("morning ") 

def divide(a,b):   
    try:
      c= a/b
      print(c)
    except Exception as e:
      print(e)
    finally:
      print("This will exicute :)")

a1 = int(input("Enter your 1st : "))
b1 = int(input("Enter your 2nd : "))
divide(a1,b1)



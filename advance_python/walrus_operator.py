# walrus operator (:=)  is nothing just the assigment operator which hold the value of the input in an functionn without calling it again an agian 

def very_slow():
  print("something,,,,")
  print("something,,,,")
  print("something,,,,")
  print("something,,,,")
  print("something,,,,")
  return 90

if ((a := very_slow()) > 40 ):
  print(a)
else:
  print("It is not grteater then 40 ")


# Another example :

while (data := input("Enter your data : ")):
  if data == "b":
     break
  else:
    print(data)
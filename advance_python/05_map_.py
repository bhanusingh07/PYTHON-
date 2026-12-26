# MAP is used to map itables(list , tuple , dictionary , set ) to an function .. 

def square(x):
  return x*x

number = [1,2,3,4,54,55,6,67,0]

# i want a new number list which have suare of the last list
# print(number)
# new = list(map(square,number))
# print(new)

#   here for the small condition we can use  lambda function ...

new_num = list(map(lambda x : x*x,number))
print(new_num)


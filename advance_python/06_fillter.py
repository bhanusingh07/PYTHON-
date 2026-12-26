# FILTER is used when we have to remove things form itrables from an give conmdition 

def number_is_greater_9(x):
  if x > 9 :
    return True
  else:
    return False

num = [324,5,65567,76,86,74,534,2,124,3,213232,3,4,5,5,6,5,34,232,4,5]

# new_num = list(filter(number_is_greater_9,num))

# print(new_num)

#   here for the small condition we can use  lambda function ...

new_num = list(filter(lambda x : x>9,num))
print(new_num)

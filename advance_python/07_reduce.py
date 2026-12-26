# REDUCE function is use to reduce the itrables it means all the element in itrables are reduce in one but we have to import it from funtools
from functools import reduce
def sum(a,b):
  return a+b

numbers = [1,2,3,4,5]
          #[3,3,4,5]
          #[6,4,5]
          #[10 ,5]
          #[15]
# just like this the reduce function reduce the element inot single

new_number =reduce(sum,numbers)

print(new_number)



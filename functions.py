#DEFEINING FUNCTIONS :
def calc_avg(a,b,c):
  calc_avg = (a + b + c)/3
  return calc_avg

bill = calc_avg(4,4,4)

print(f"our avg bill is {bill} rupees ")

# LAMBDA FUNCTION 
square = lambda x:x*x
print(square(3))
sum = lambda x,y:x+y
print(sum(3,5))



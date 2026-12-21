# Here i am creating my own module then i can use it into any program i needed for example hellow world msg 

# IN PLACE OF IT I CAN DO ANYTHING SEARCHING SORTING STORING ANYTHING DIFFERENTLY 



def hellow_world(world):
  return f"hellow ,{world}"

def cal_percentage(n,m):
  percentage = n/m 
  return f"your percentage is ,{percentage}"







def factorial(num):
  if num == 0 or num ==1 :
    return 1 
  else:
    return num * factorial(num)
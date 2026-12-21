# recursion in python is define as the function calling itself for example fabonci series and factorial of an number
'''
def fabonaci(num):
  if num == 1 or num == 0:
    return num
  else:
    return fabonaci(num-2) + fabonaci(num-1)

number = int(input("Enter number for print its  fabonaci series "))
result = fabonaci(number)
print("the fabonaci series is : ",result , sep="")
'''
'''
fib(4) + fib(5)
fib(2)+fib(3)+fib(5)
fib(0)+fib(1)+fib(3)+fib(5)
0 + 1 + fib(1)+fib(2)+fib(5)
0 + 1 + 1 + 0 + 1 + fib(3)+fib(4)
0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + fib(3)
0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + 1 + 1 
def factorial(num):
  if num == 1 or num == 0:
    return 1
  else:
    return num * factorial(num -1)
print(factorial(5))
'''


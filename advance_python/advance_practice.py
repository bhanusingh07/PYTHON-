# Write a decorator logger that prints "Function is being called" before
# the function runs. Use it to decorate a function say_hello() that prints
# "Hello!" .
def logger(n):
  def decorator(func):
    print("MA ka bharosaa")
    def wrapper():
      for i in range(n) :
       func()
      #  print("AAAAAAAAAAAAAHGGGGGGGGG")
    return wrapper
  return decorator


@logger(4)
def say_hi():
  print("AAAAAAAAAAGGGGGGGG")

say_hi()


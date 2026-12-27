# kwargs is an function which is used to store multiple argument in form of dictionary ..

def marks(**kwargs):
  for i in kwargs.keys():

    print(f"the marks of {i} is {kwargs[i]}")

num = marks(subham=34,bhanu=34,vivek =34)
print(num)

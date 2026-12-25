# set is an unorderd and unique collections
#uses { }

s = { 3,4,56,76}

print(s, type(s))

#print(s[0]) it give an error because in set the index of an element is not define 
s.add(5659)# add  anywhere 
s.remove(3)# remove by itetrasting 
s.discard(7343)#it does not show error discard means it reemove the value if it is present in the set 

s.pop()# it mean it remove random element 

# set operation : 

a = {1,2,3,34,445}
b = {1,2,324,3223}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
# set is great for eleminating duplocate value 
# the set is same as we study in 12th or highrt study

print(a.__eq__(b))
#print(a.__reduce__(b)) don't know about it and more operation are prresdsent here to perform 


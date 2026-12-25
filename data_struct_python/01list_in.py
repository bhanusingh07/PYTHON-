# LIST IN PYTHON  " [] "
#list is ordered , mutaible collectioon of data 

marks = [59,55,765,454,45,6546,]
marks2 = [59,55, "hellow",False,8.7]

print(marks[0])
print(marks[1])
print(marks[2])
print(marks2[2:4])

# list methods : append pop insert extend etc  

marks = [5,6,7,86,5,4]

marks.append(43)#change the original list 
print(marks)

marks.pop()
marks.extend(marks2)
# table stored in list 
# normal format : 
table = []
for i in range(1,11):
  table.append(5*i)
print(table)

#list comprension method :
table = [7*i for i in range(1,11)]
print(table)

friends = []
for i in range(0,4):
  add_fridend = input("Enter friend name to add : ")
  friends.append(add_fridend)
print(friends,sep=",")



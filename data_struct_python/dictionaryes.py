#disctionary store data in key-value paire  for ex :

marks ={"bhanu":54,"jatin": 99,"naveen":56}

print(marks)
print(marks.keys())
print(marks.values())

marks["bhanu"] = 3

print(marks)

marks.pop("jatin")
print(marks)

# dictionary is also comprehensions :

table_of_5 = {5*i:i for i in range(1,11)}
table_of_5 = {i:i*5 for i in range(1,11)}
print(table_of_5)

cube = {i:i**3 for i in range(0,4)}
print(cube)


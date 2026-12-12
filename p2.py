a = 10 # here same integer object but different variable have sane memory location
b = 10
a = [10]
b = [10]# here new list is created and same object is stored at different memory location

print(id(a))
print(id(b))
print(id(a))
print(id(b))
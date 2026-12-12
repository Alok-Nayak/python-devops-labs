a =[1, 100, 0.23, "abd"]
print (type(a))
print(a)

clouds = list(["AWS", "GCP", "Azure"])
print(type(clouds))
print(clouds)

a.append("hello")
clouds.append("IBM")
print(a)
print(clouds)


print("Best Cloud Provider is: ", clouds[0])
print("Best Cloud Provider is: ", clouds[-4])

print(len(clouds))
print(dir(a))

print(list(reversed(a)))

print(clouds.append.__doc__)
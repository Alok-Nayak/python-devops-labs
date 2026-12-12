from utilities import read_file  #This is known as abstraction. Because the logic of the read_file function are kept in another file(utilities.py), and we packaged that and imported here.

print(read_file("app.log"))


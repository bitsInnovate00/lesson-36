# empty tuple
my_tuple=()
print(my_tuple)

# tuple having integars
my_tuple=(1,2,3)
print(my_tuple)

# tuple with mixed datatypes
my_tuple=(1,"hello", 3.4)
print(my_tuple)

# nested tuple
my_tuple=("mouse",[8,4,6],(1,2,3))
print(my_tuple)

# accessing tuple elements using indexing
my_tuple=('p','e','r','m','i','t')
print(my_tuple[0])
print(my_tuple[5])

# slicing
print("sliced:",my_tuple[1:4])

# literating through tuple
for letter in (my_tuple):
    print("hello",letter)

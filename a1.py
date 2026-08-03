# empty dictionery
my_dict={}
print("empty dictionaly:",my_dict)

# dictionery with integar keys
my_dict = {1:'apple' , 2:'ball' }
print("Dict1:",my_dict)
# dictionery with mixed keys
my_dict = {'name':'John' , 1:[2,4,3] }
print("Dict2:",my_dict)

my_dict={'name':'jack','age': 26}
print("Dict3:",my_dict)

# output:jack
print(my_dict['name'])
print(my_dict.get('age'))

# update value
my_dict['age']=27
print("dictionery after age  update:",my_dict)

 # add item
my_dict['address']='downtown'
print("dictionery after insult:",my_dict)

# remove particular element
my_dict.pop('age')
print("dictionery after removing:",my_dict)

# access a particular element
print("Address" ,my_dict.get('address'))
print("dictionery with address:",my_dict)

# remove all the elments
my_dict.clear()
print(my_dict)

'=========================================================='
'Variables and Data Types'
'=========================================================='

my_int = 10
my_float = 20.3
my_string = 'Hello World'
my_bool = True
my_set = {3, 'car', 3.6, False}
my_dict = {'nombre': 'Andres', 'edad': 37, 'estatura': 1.80, 'ciudad': 'Medellin'}
my_tuple = (1, 5, 8, 4, 'manzana', 5.5, True)
my_list = [2, 10, 6000, 5.36, 'Ojo', False]
my_range = range(10, 50)
my_range_steps = range(1, 20, 2)
my_range2 = range(10, 1, -1)
my_none_var = None

""" print("Int: ", my_int) #integer
print("Float: ", my_float) #float
print("String: ", my_string) #string
print("Bool: ", my_bool) #boolean
print("Set: ", my_set) #set
print("Dict: ", my_dict) #dictionary
print("Tuple: ", my_tuple) #tuple
print("List: ", my_list) #list
print("Range: ", my_range) #range
print("Range with steps: ", my_range_steps) #range with steps
print("Range2: ", my_range2) #range2
print("None: ", my_none_var) #none

for i in my_range2:
    print(i) """


'=========================================================='
'Type of variables'
'=========================================================='

Developer = 'Andres'

print(type(Developer))
print(type(my_int))
print(type(my_float))
print(type(my_string))
print(type(my_bool))
print(type(my_set))
print(type(my_dict))
print(type(my_tuple))
print(type(my_list))
print(type(my_range))
print(type(my_range_steps))
print(type(my_range2))
print(type(my_none_var))

isinstance(Developer, str)
isinstance(my_int, int)
isinstance(my_float, float)
isinstance(my_string, str)
isinstance(my_bool, bool)
isinstance(my_set, set)
isinstance(my_dict, dict)
isinstance(my_tuple, tuple)
isinstance(my_list, list)
isinstance(my_range, range)
isinstance(my_range_steps, range)
print(isinstance(my_range2, range))
#isinstance(my_none_var, None)

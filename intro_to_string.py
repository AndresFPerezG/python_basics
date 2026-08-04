"""
==========================
Intro to String
==========================
"""

""" my_str = 'Hello'
my_str_2 = 'World!' """

my_str_multi_line = """This is a multiple
line variable
for test."""

msg = "It's a sunny day"
msg_2 = 'She said "Hello" to me'
msg_3 = 'It\'s a beautiful day'

print(my_str_multi_line + '\n' + msg + '\n' + msg_2 + '\n', msg_3)

"""
===========================
Concatenating Strings
===========================
"""

my_str_1 = 'Hello'
my_str_2 = 'World!'
concatenated_str = my_str_1 + ' ' + my_str_2

print(my_str_1 + ' ' + my_str_2)
print(concatenated_str)

name = 'Andres'
age = 37

#name_and_age = name + age
#print(name_and_age) # This will raise an error because you cannot concatenate 
# a string and an integer directly = TypeError: can only concatenate str (not "int") to str.

""" name_and_age = name + str(age)
name_age_beautify = name + ' is ' + str(age) + ' years old.' """

name_age = name
name_age += ' is ' + str(age) + ' years old.' #concatenation with the += operator 
#and type conversion from int to str with the str() function and agregation of the string with the += operator

print(name_age)


"""
===========================
Repeating Strings
===========================
"""

sound = 'ha'
repeated_sound = sound * 4

print(repeated_sound)

"""
===========================
Strings Interpolation
===========================
"""

name2 = 'Andres Pérez'
age2 = 25 

name_and_age2 = f'My name is {name2} and my age is {age2} years old.'
print(name_and_age2)

num1 = 45
num2 = 20
print(f'The sum of {num1} and {num2} is {num1 + num2}')

""" 
============================
 String Slicing
============================
"""

#slicing: string[start:stop] *The stop index is not inclusive, 
# meaning it will not be included in the slice. The slice will include characters 
# from the start index up to, but not including, the stop index.

str1 = 'Hello World'
print(str1[0:5]) #Hello
print(str1[6:11]) #World
print(str1[4:8]) #o Wo
print(str1[0:11:2]) #HloWrd from start to stop with a step of 2




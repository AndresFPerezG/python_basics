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

print(len(str1)) #11

print(str1[0:5]) #Hello
print(str1[6:11]) #World
print(str1[4:8]) #o Wo
print(str1[0:11]) #Hello World
print(str1[0:]) #it will print from the beginning up to the end of the string
print(str1[:7]) #Hello W
print(str1[:]) #Hello World

#string[start:stop:step]
print(str1[0:11:2]) #HloWrd from start to stop with a step of 2
print(str1[::-1]) #dlroW olleH from start to stop with a step of -1 (reverse the string)

""" 
============================
String Methods
============================
"""

str2 = 'Hello World'
str_w_spaces = '   Hello World   '
my_list = ['cat', 'dog', 'bird', 1, 2, 3]

#Upper and Lower case methods
uppercase_my_str = str2.upper() #convert the string to uppercase
lowercase_my_str = str2.lower() #convert the string to lowercase

#strip method
str_stripped = str_w_spaces.strip()

#Replace method
replaced_str = str2.replace('World', 'Universe') #replace the word 'World' with 'Universe'

#Split method
split_words = str2.split() #split the string into a list of words, if no argument is passed, it will split by whitespace

#join method
joined_str = ' '.join(split_words) #join the list of words into a string with a space in between
joined2 = '-'.join(split_words) #join the list of words into a string with a hyphen in between
#join the list of words into a string with a hyphen in between, 
#but first we need to convert the list of integers to strings using the map() function
joined_my_list = '-'.join(map(str, my_list)) 

#startswith(prefix)
start_w_hello = str2.startswith('Hello') #True

#endswith(suffix)
end_w_world = str2.endswith('rld')

#find(substring)
find_hello = str2.find('Hello') #0
find_world = str2.find('World') #6

#count(substring)
count_hello = str2.count('Hello') #1
count_l = str2.count('l') #3

#Capitalize()
lower_str = str2.lower()
cap_str = lower_str.capitalize() #capitalize the first letter of the string

print(uppercase_my_str, '=> .upper() method')
print(lowercase_my_str, '=> .lower() method')
print(str_w_spaces, ' Before .strip() method')
print(str_stripped, '=> after .strip() method') #remove the spaces from the beginning and the end of the string
print(replaced_str, '=> after .replace() method') #replace the word 'World' with 'Universe'
print(split_words, '=> after .split() method') #split the string into a list of words
print(joined_str, '=> after .join() method') #join the list of words into a string with a space in between
print(joined2, '=> after .join() method') #join the list of words into a string with a hyphen in between
print(joined_my_list, '=> after .join() method') #join the list of words into a string with a hyphen in between
print(start_w_hello, '=> after .startswith() method') #True
print(end_w_world, '=> after .endswith() method') #True
print(find_hello, '=> after .find() method') #0
print(find_world, '=> after .find() method') #6
print(count_hello, '=> after .count() the [Hello] word') #1
print(count_l, '=> after .count() the [L] letter') #3
print(lower_str, '=> before Capitalize it') #hello world
print(cap_str, '=> after .capitalize() method') #Hello world
# Demostrate how varaibles are created and how they work
# author : Chrislou Geldenhuys
# Date : 6 may 2026
# version 1.1
#TODO: 
#    Store a sting
#    Store a different of numbers 
#    Assign the value of one variable to another
#    Do calculations with variables and store the results 

# Store a string
greeting = "Hello world!"
print(greeting)
random_variable = "7" # storing a number as a text
print(random_variable)

#store diffrent types of numbers 
#storing an integer (whole number)
num_1 = 7
print(f"The variable called num_1 is a {type(num_1)}")

#stores a float number (a nr with a decimal)
num_2 = 9.5
print(f"The variable called num_2 is a {type(num_2)}")

# Assign the value of one variable to another
num_2 = greeting
print(f"num_2 has the value of {greeting}.")
print(f" num_2 has now become a {type(num_2)}")

# Do calculations with variables and store the results 
# Create a new variable
num_1 = 5
num_2 = 18

# add up numbers
sum = 5 + 18 # not good practice
print(sum)

sum=num_1 + num_2
print(sum)

# total prints as 23.

# add up strings. this is called concatenation
sum_string1="18"
sum_string2="5"

sum_string_total=sum_string1+sum_string2
print(sum_string_total)

# total prints as 185. this is not a number this is text.

# print formatting.
# f stands for 'format'.
# insert the value of this variable into the string using curly brackets.
print(f"my calculation for adding {num_1} and {num_2} together is {sum}.")
print("my calculation for concatenating {} and {} is {}". format(sum_string1,sum_string2,sum_string_total))

# greet someone
name= "Nyahsa willers"
print("Kia ora, my name is",name)
print("Kia ora, my name is {}.".format(name))
print(f"Kia ora, my name is {name}.")
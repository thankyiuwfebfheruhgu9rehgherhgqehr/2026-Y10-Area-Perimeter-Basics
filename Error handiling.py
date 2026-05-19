# Create an error handling error
# Author: Chrislou geldenhuys
# Date: 08 may 2026
# version one .

'''# Code that test that a valid number is entered (V1)
done=False# Boolean cariable set to false
# While loop that runs until a valid number is entered.
while not done: 
    num=int(input("Please enter your number: "))
    done=True

print(F"The number you entered is {num}.")'''

# Code that tests that a valid number is entered (V2)
# create a function to call everytime I ask the user for a number. A Function is a chunk of a code that does something
# I can use a function over and over . to use a fuction
# I 'call' it by writing out its name.
'''def test_int_num():# test_int_num() is the name of the function
    done=False
    while not done:
        try:# this tries for a valid input 
            num=int(input("please enter your number: "))
            done=True
        except ValueError:
            print("that is not a valid integer")
    return(num)

# Main routine
num_1=test_int_num()
print(f"you entered {num_1} as your first number.")


num_2 =test_int_num()
print(f"you entered {num_2} as your second number.")
print() # one way of creating a line break \n also creates line break
sum=num_1+num_2
print(f"\nYour two numbers added togther are {sum}")

multiply=num_1*num_2
print(f"The numbers multiplied with each other results in {multiply}")

#divison
divide=num_1/num_2
print(f"{num_1} divided by {num_2} is equal to {divide}.")'''

# Version 3. Refining my code. Making it more pythonic
# this will result in being able to change the question in the function
def test_int_num(question, low, high):# 'question'is a place holder
    done=False
    error=f"Whoops, that is not an integar between {low} and {high}"
    while not done:
        #print(question)
        try: # tries valid input
            num=int(input(question))
            if num >=low and num <= high:
                done=True
            

            else:
                print(error)
                
        except ValueError:
            print("that is not a valid integer.")

    return(num)

# main routine
num_1 = test_int_num("please enter a number between 1 and 10: ",1,10)
print(f"You entered {num_1} as your first number.\n")

num_2 = test_int_num("please enter your second number: ")
print(f"you entered {num_2} as your second number.\n")

num_3 = test_int_num("please enter your third number: ")
print(f"you entered {num_3} as your third number.\n")

sum=num_1+num_2+num_3
print(f"\nYour two numbers added togther are {sum}")

multiply=num_1*num_2*num_3
print(f"The numbers multiplied with each other results in {multiply}")

#divison
divide=num_1/num_2/num_3
print(f"{num_1} divided by {num_2} is equal to {divide}.")
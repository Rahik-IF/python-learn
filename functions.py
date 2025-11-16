""" # create a function
def print_5_times(parameter, loop_amount):
    counter = 0
    while counter<int(loop_amount):
        print(counter, parameter)
        counter += 1
    return loop_amount    

# call
print('print')
print_5_times("loop", input("Enter a number: "))


#create hypotenuse calculator function
def hypotenuse(a, b):
    return round((a**2 + b**2)**0.5, 2)

print(hypotenuse(5, 4)) """


def shouter(word, times=1):
    if times>10:
        print("You are too loud!")
    else:    
        for i in range(times):
            print(word.upper())
    return "done"


print(shouter("hello", 11))
print(shouter("hello", 1))

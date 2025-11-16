""" # f string example
name = "Rahik"
age = 21
print(f"My name is {name} and I am {age} years old.")

#single line if else statement
print("You are too loud!") if age>10 else print("You are not too loud!")

# f string with single line if else statement
user_name = "Rahik"
user_age=19
user_status= 'Adult' if user_age>=18 else 'Minor'
print(f"{user_name} is {user_status}")

#list comprehension
simple_list = [f'{j}{i}' for i in range(1,11,1) for j in ('a','b','c') if j == 'a']
print(simple_list)

#lambda function
multiply = lambda x, y: x * y
print(multiply(5, 3))

# function as arguments
simple_list = [('Anna', 21), ('John', 22), ('Bob', 23), ('Alice', 21)]
sorted_list = sorted(simple_list, key=lambda user_tuple: user_tuple[1])
print(sorted_list)
 """

 
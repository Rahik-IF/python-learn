#
list = [1,2,3,4,5]

if 4>5:
    print("5 is greater than 4")
elif 4==5:
    print("4 is equal to 5")
elif 4>5:
    print("4 is greater than 5")
elif 4<5:
    print("4 is less than 5")
    if len(list)>4 and len(list)<6:
        print("List is greater than 4 and less than 6")
    else:
        print("List is not greater than 4")
else:
    print("No one is true")


#for loop
test_list = [1,2,3,4,5]
for i in test_list:
    print(i)

test_list = {1:2, 3:4, 5:6}
for i in test_list.items():
    print("Items",i)
for i in test_list.values():
    print("Values",i)
for i in test_list.keys():
    print("Keys",i)    
for k,v in test_list.items():
    print("Keys",k,"Values",v)    

#range
for i in range(5):
    print(i)

#while loop
i = 0
while i<5: 
    print(i)
    i = i+1

# example of truthy and falsy values
if [1]:
    print("truthy")
else :
    print("falsy")
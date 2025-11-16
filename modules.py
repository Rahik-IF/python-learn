import math
import random
import csv
from string import ascii_lowercase

print(math.sqrt(16))
print(random.randint(1, 10))
print(ascii_lowercase)

#export csv
with open('data.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Name', 'Age'])
    writer.writerow(['John', 30])
    writer.writerow(['Jane', 25])

#read csv
with open('data.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

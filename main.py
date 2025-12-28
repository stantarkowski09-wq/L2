import random

symbols ="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
length= int(input('please input the length of the password.'))
output = ''
for i in range(length):
   output += random.choice(symbols)
print(output)

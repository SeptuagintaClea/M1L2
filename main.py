import random

characters =  "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
panjang_password = int(input("Masukkan panjang password:"))
password = ""

for i in range(panjang_password):
    password += random.choice(characters)

print("Password kamu adalah", password)
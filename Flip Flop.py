dp=(45,67,98,90,23,45,12,12,45,23,90,98,67,45)
print("The original tuple is: ",dp)
reverse=dp[::-1]
if dp==reverse:
    print("The tuple we got is a palindrome")
else:
    print("Its not a palindrome")

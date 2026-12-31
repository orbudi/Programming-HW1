#largest of three

A = int(input("Enter the first number : "))
B = int(input("Enter the second number : "))
C = int(input("Enter the third number : "))
print("-"*30)
if A >= B and A >= C:
   print("the largest number is ",A)
elif B >= C:
    print("the largest number is ",B)
else: 
    print("the largest number is ",C)
 
#week 1

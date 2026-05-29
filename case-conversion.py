sentence=input("Enter any string :")
print("1.Lower case")
print("2.Upper case")
print("3.Swap case")
print("4.Title")
print("5.Capitalize")
choice=input("Enter your choice :")
if choice=="1":
    print("Your result is :",sentence.lower())
if choice=="2":
    print("Your result is :",sentence.upper())        
if choice=="3":
    print("Your result is :",sentence.swapcase())    
if choice=="4":
    print("Your result is :",sentence.title())    
if choice=="5":
    print("Your result is :",sentence.capitalize())    
else:
    print("wrong choice please try again ")    
    exit()
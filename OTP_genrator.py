#should generate reuired  digited OTP
#ask how many digites
#generate otp

from random import randint

def otp():
    list=[]
    while True:
        try:
            digit=int(input('please enter No. of Digits: '))
            if digit<=0:
                print("The number of digits must be a positive integer.")
            else: 
                break
        except ValueError:
            print("Invalid input. Please enter a whole number!")
        
    for i in range(0,digit):
        list.append(randint(0,9))
    print("output:",*list,sep=" | ")    
        
while True:   
    otp()
    

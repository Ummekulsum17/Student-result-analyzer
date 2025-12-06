Math = int(input("Enter marks of Maths: "))
Science = int(input("Enter marks of Science: "))
English = int(input("Enter marks of English: "))


if Math >= 30 and Science >= 30 and English >= 30:
    print("Pass in all subjects 🎉 Congratulations! 🎉")
elif Math < 30 and Science >= 30 and English >= 30:
    print("Failed in maths")
elif Math >= 30 and Science < 30 and English >= 30:
    print("Failed in Science")
elif Math >= 30 and Science >= 30 and English < 30:
    print("Failed in English")        
else:
    print("Failed in all subjects")

    
Percentage=(Math+Science+English)/300*100
 
if Percentage >= 30:
    print("Grade-E ,percentage%:",Percentage)
elif Percentage>= 40:
    print("Grade-D ,percentage%:",Percentage)    
elif Percentage>= 50:
    print("Grade-C ,percentage%:",Percentage)  
elif Percentage>= 60:
    print("Grade-B ,percentage%:",Percentage)  
elif Percentage>= 70:
    print("Grade-B+ ,percentage%:",Percentage)              
elif Percentage>= 80:
    print("Grade-A ,percentage%:",Percentage)  
elif Percentage>= 90:
    print("Grade-A+ ,percentage%:",Percentage)  
else:
    print("Fail")            


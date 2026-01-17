import os
a=str(input("DO YOU WANT TO SHUT DOWN YOUR LAPTOP YES/NO: "))
if a=="no".lower():
    print("IF YOU ARE HAPPY AND YOU KNOW IT CLAP YOUR HANDS !!!")
else:
    os.system("shutdown /s/t0")    
#first run that and after change w for a or delete the first and run again the second
with open("main.py","w") as file:
    file.write('''print("hello word")\n'''*50000)

with open("main.py","a") as file:
    file.write('''print("hello word")\n'''*50000)
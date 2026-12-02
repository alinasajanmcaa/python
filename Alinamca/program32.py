age=int(input("enter age:"))
elg=lambda age:"eligible for votting" if age>=18 else "not eligible for voting"
print(elg(age))

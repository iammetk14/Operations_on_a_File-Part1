n=int(input("How many characters do you want to print:"))
file=open(r'D:\Web dev course\Specialization in python\Operations_on_a_File-Part1\football.txt',"r")
print(file.read(n))
file.close
print()
#Print all lines as a list
file=open(r"D:\Web dev course\Specialization in python\Operations_on_a_File-Part1\football.txt","r")
lines=file.readlines()
for i in range(len(lines)):
    print(i+1,"->",lines[i].strip())
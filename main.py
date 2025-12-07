num=int(input("Enter the number of whole numbers whose sum you want to find:"))

sum=0

for z in range(1,num+1):

    sum=sum+z 
print(f"The sum of {num} whole numbers is:{sum}")

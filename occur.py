string=input("Enter a string :")

a=input("Enter any alphabet :")
i=0
count=0

while (i < len(string)):
    if (string[i]==a):
        count = count+1
    i= i+1
print(f"The total number of times {a} has occured =  {count}")
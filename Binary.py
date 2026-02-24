dec=int(input("Enter a number :"))
bina=""

if dec ==0 :
    bina=""
else:
    while dec > 0:
        remain = dec % 2 
        bina = str(remain) + bina
        dec = dec // 2 
print(bina)
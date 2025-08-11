##HALO PYRAMID##
#n = int(input())
'''
for i in range(1,n+1):
    if i == 1 or i == n:
        str1=""
        for j in range(1,i+1):
            str1+=str(j)+" "
        print(" "*(n-i)+str1)
    else:
        str2=""
        for k in range(1,i+1):
            if k==1 or k==i:
                str2+=str(k)+" "
            else:
                str2+=" "+" "
        print(" "*(n-i)+str2)
        
##FUNCTION ARGUMENT##
def greet(name,age):
    print("Hello",name,"she is",age,"years old!")
name = input()
age = int(input())
greet(name,age)

#CHECK WHEATHER GIVEN NUMBER IS AMSTRONG NUMBER OR NOT#
n = str(input())
s = 1+8+27
power = len(n)
for i in n:
    s+= int(i)**power
if s==int(n):
    print("is amstr")
else:
    print("not amstr")
    '''
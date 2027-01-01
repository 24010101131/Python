n=int(input("enter number :"))
def fun1(n):
    sum=0
    num=n
    power=len(str(n))
    if num>0:
        d=num%10
        d=d ** power
        sum+=d
        num //=10
    if sum==num:
        print(f"{n} is an armstrong number ")
    else:
        print(f"{n} is  not an armstrong number ")
fun1(n)
        
        
    
    

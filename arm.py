def fun1(n):
    sum=0
    num=n
    power=len(str(n))
    while num > 0:
        d=num % 10
        sum+=d ** power
        num //=10
    if sum==n:
        print(f"{n} is an armstrong number ")
    else:
        print(f"{n} is  not an armstrong number ")

        
    
    

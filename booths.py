def booth(m,r,n):
    
    def check_range(num):
        if num<-2**(n-1) or num>2**(n-1)-1:
            raise ValueError(f"Error: {num} cannot be represented in {n} bits.")

    check_range(m)
    check_range(r)

    def to_binary(num):
        if num<0:
            num=(1<<n)+num  
        return format(num, '0{}b'.format(n))

    def arithmetic_right_shift(A,Q,Q_1):
        combined=A+Q+Q_1
        shifted=combined[0]+combined[:-1] 
        return shifted[:n],shifted[n:2*n],shifted[-1]

    A='0'*n
    Q=to_binary(r)
    M=to_binary(m)
    Q_1='0'
    count=n

    while count>0:
        last_two=Q[-1]+Q_1
        if last_two=='10':
            A=format((int(A,2)-int(M,2))%(1<<n),'0{}b'.format(n))
        elif last_two=='01':
            A=format((int(A,2)+int(M,2))%(1<<n),'0{}b'.format(n))

        A,Q,Q_1=arithmetic_right_shift(A,Q,Q_1)
        count-=1

    result_bin=A+Q
    result=int(result_bin,2)
    if result_bin[0]=='1':
        result-=(1<<(2*n))
    return result

m=int(input("Enter first number (Multiplicand) : "))
r=int(input("Enter second number (Multiplier) : "))
n=int(input("Enter number of bits : "))

try:
    ans=booth(m,r,n)
    print(f"\n{m} × {r} = {ans}")
    
except ValueError as e:
    print(f"\n{e}")
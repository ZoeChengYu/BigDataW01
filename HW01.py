def swich(a,b):
    sd=a
    a=b
    b=sd
    return a,b
def main():
    A=[12, 65, 99, 1, 3]
    index=0
    jndex=0
    while(index<len(A)):
        for i in range(index+1,len(A),1):
            if A[i]<A[index]:
                A[i],A[index]=swich(A[i],A[index])
        index+=1
    while(jndex<len(A)):
        print(A[jndex],end=" ")
        jndex+=1
def input():
    U=input().split()
    A=list(int(U[i]) for _ in range(len(U)))
    return A
main()
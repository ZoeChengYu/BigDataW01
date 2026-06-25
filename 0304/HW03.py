def foron(n):
    if n==1:
        return 1
    if n<1:
        return 0
    else:
        return foron(n-1)+foron(n-2)
    
def main():
    for i in range(33):
        print(foron(i))

main()
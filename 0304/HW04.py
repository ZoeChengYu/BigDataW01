memo = {}

def foron(n):
    if n in memo:
        return memo[n]
    
    if n == 1:
        return 1
    if n < 1:
        return 0
    else:
        memo[n] = foron(n-1) + foron(n-2)
        return memo[n]
    
def main():
    for i in range(33):
        print(foron(i))

main()
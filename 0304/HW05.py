def fib_fast_doubling(n):
    if n == 0:
        return (0, 1)
    else:
        a, b = fib_fast_doubling(n >> 1)
        
        c = a * ((b << 1) - a)
        d = a * a + b * b
        
        if n & 1: 
            return (d, c + d)
        else:     
            return (c, d)

def foron_fastest(n):
    if n < 1:
        return 0
    return fib_fast_doubling(n)[0]


def main():
    for i in range(33):
        print(foron_fastest(i))

main()
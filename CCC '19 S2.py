n = int(input())



primes = [2,3]

def findPrimes(n):
    prime = [True for i in range(n+1)]

    p = 2
    while(p * p <= n):
        
        if (prime[p] == True):
              
            for i in range(p * p, n + 1, p):
                prime[i] = False
        p += 1

    for p in range(3, n,2):
        if prime[p]:
            primes.append(p)
findPrimes(1000000)

for i in range(n):
    number = int(input())
    if number in primes:
        print(number,number)
        
    else:
        for i in range(len(primes)):
            if primes[i] <= number:
                r = i
                l = i

        while primes[r]+primes[l] != number*2:
            s = primes[r]+primes[l]
            g = number * 2
            if l == 2:
                temp = r
                r = l
                l = temp
            if s < g:
                r+=1
            elif s > g:
                l-=1
        print(primes[l],primes[r])
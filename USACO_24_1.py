def is_palindrome(n):
    return str(n) == str(n)[::-1]

def getWinner():
    S = int(input())
    
    dp = [False] * (S + 1)

    for stones in range(1, S + 1):
        for i in range(1, stones + 1):
            palindrome = i
            if is_palindrome(palindrome) and not dp[stones - palindrome]:
                dp[stones] = True
                break

    if dp[S]:
        print("B")
    else:
        print("E")


for i in range(int(input())):
    getWinner()
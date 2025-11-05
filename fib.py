print("Fibonacci")

num = 0

def fib_r(n):
    if n<=1:
        return n

    return fib_r(n-2)+fib_r(n-1)

def fib_nr(n):
    a,b = 0,1

    for _ in range(n):
        a,b = b, a+b

    return a

memo = {}
def fib_memo(n):
    
    if n in memo:
        return memo[n]

    if n<=1:
        memo[n] = n

    else:
        return fib_memo(n-1) + fib_memo(n-2)

    return memo[n]
    

def fib_dp(n):
    if n<=1:
        return n

    dp = [0]*(n+1)

    dp[0],dp[1] = 0,1
    for i in range(2,n+1):
        dp[i] = dp[i-1] + dp[i-2]

    return dp


n = int(input("Enter: "))



print("Recursive")
print(fib_r(n))

print("\nNon-Recursive")
print(fib_nr(n))

print("\nMemoization")
print(fib_memo(n))
print(memo)


print("\nTabulation")
print(fib_dp(n))

# dp[i] = fibo(i)를 호출 할때 각각 0과 1이 호출되는 개수
dp = [None] * 41
dp[0] = (1,0)
dp[1] = (0,1)

def fibo(n):
    if dp[n] is None:
        a = fibo(n-1)
        b = fibo(n-2)
        dp[n] = (a[0]+b[0], a[1]+b[1])
    return dp[n]

def main():
    for tc in range(int(input())):
        N = int(input())
        print(*fibo(N))
    
    

if __name__ == "__main__":
    main()
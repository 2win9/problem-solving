# dp[i][j] = 문자열 A의 앞 i개 문자를 문자열 B의 앞 j개로 변경할 수 있는 최소 편집 횟수
# 편집 거리 = edit distance

# dp[i][j] = dp[i-1][j-1]

def main():
    A = input()
    B = input()
    N, M = len(A), len(B)

    dp = [[0]*(M+1) for _ in range(N+1)]
    # 1. DP 초기값 설정
    for i in range(N+1):
        dp[i][0] = i
    for j in range(M+1):
        dp[0][j] = j
    
    # 2. 이중 반복문 및 점화식 사용
    for i in range(1,N+1):
        for j in range(1,M+1):
            if A[i-1] == B[j-1]: # dp[i][j] 구할 때, 마지막 문자 비교
                dp[i][j] = dp[i-1][j-1]
            else: # 교체, 삽입, 삭제 고려
                replace = dp[i-1][j-1] + 1
                insert = dp[i][j-1] + 1
                delete = dp[i-1][j] + 1
                dp[i][j] = min(replace, insert, delete)
    # 3. 결과 출력
    print(dp[N][M])

if __name__ == "__main__":
    main()
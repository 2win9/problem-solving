def main():
    N, M = map(int, input().split()) # 스탶 수, 풍선 개수(만들어야 할)
    A = list(map(int, input().split()))
    A.sort() # 오름차순 정렬

    left = 0
    right = M * A[-1]

    total = 0
    ans = 0
    while left <= right:
        mid = (left + right) // 2

        total = 0 # 풍선 개수
        for m in A: # m: 각 스탶이 풍선을 하나 만드는데 걸리는 시간
            total += mid//m

        if total >= M:
            right = mid-1
            ans = mid
        else:
            left = mid+1

    print(ans)
    
if __name__ == "__main__":
    main()
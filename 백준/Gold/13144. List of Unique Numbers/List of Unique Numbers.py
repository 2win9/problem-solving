import sys
input = sys.stdin.readline

def main():
    N = int(input())
    nums = list(map(int, input().split()))  # 1 2 3 4 5
    # 1, 2, 3, 4, 5, 12, 23, 34, 45, 123, 234, 345, 1234, 2345, 12345
    visited = [False] * 100001
    end = 0
    cnt = 0

    for start in range(N):
        # 1. 중복 나오기 전까지 오른쪽으로 늘리기
        while end < N and not visited[nums[end]]:
            visited[nums[end]] = True
            end += 1

        cnt += (end - start)
        visited[nums[start]] = False

    print(cnt)

if __name__ == "__main__":
    main()
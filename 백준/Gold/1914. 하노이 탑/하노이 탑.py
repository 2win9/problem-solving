# 1. 위쪽 n-1개를 먼저 tmp로 옮긴다.
# 2. 가장 큰 원판을 end로 옮긴다.
# 3. 나머지 n-1개를 end로 옮긴다.

lst = []
cnt = 0
def hanoi(n, start, tmp, end):
    # 종료 조건
    if n==1:
        lst.append((start, end))
        return
    hanoi(n-1, start, end, tmp) # 1
    lst.append((start, end)) # 2
    hanoi(n-1, tmp, start, end) # 3

def hanoi_20(n, start, tmp, end):
    global cnt
    # 종료 조건
    if n==1:
        cnt += 1
        return
    hanoi_20(n-1, start, end, tmp) # 1
    cnt += 1 # 2
    hanoi_20(n-1, tmp, start, end) # 3


def main():
    N = int(input()) # 원판 개수
    if N<=20:
        hanoi(N,'1','2','3')
        print((len(lst)))
        for i in range(len(lst)):
            print(*lst[i])
    else:
        print(2**N - 1)
if __name__ == "__main__":
    main()
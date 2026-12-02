def main():
    N, K = map(int, input().split())
    nums = list(map(int, input().split()))
    curr_sum = sum(nums[:K])
    ans = curr_sum

    left = 0
    right = K

    while right < N:
        # sum 값 갱신
        curr_sum -= nums[left]
        left += 1
        curr_sum += nums[right]
        right += 1
        
        ans = max(ans, curr_sum)
    
    print(ans)
    
if __name__ == "__main__":
    main()
def sliding_window(arr, k):
    if len(arr) < k:
        return None

    window_sum = sum(arr[:k])
    max_sum = window_sum

    print(f"Window: {arr[:k]}, Sum: {window_sum}")

    for i in range(k, len(arr)):
        left = i - k
        right = i
        window_sum = window_sum - arr[left] + arr[right]

        print(f"Window: {arr[i - k + 1:i + 1]}, Sum: {window_sum}")
        if window_sum > max_sum:
            max_sum = window_sum
    return max_sum

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
result = sliding_window(arr, 3)
if result is not None:
    print(result)
else: 
    print("Window size is larger than the array length.")
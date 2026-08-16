def remove_duplication(arr):
    if len(arr) == 0:
        return None

    left = 0
    for right in range(1, len(arr)):
        if arr[left] != arr[right]:
            left += 1
            arr[left] = arr[right]

    return arr[:left + 1]

arr = [1, 1, 2, 2, 3, 4, 4, 5]
result = remove_duplication(arr)
if result is not None:
    print(result)
else:
    print("Array is empty.")
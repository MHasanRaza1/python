# Reverse an array using two pointers approach
def reverse_array(arr):
    if len(arr) == 0:
        return None
    
    left = 0
    right = len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    
    return arr

print('result: ', reverse_array([1,2,3,4,5]))
def remove_duplicates(names):
    left = 0
    for right in range(1, len(names)):
        if names[left] != names[right]:
            left += 1
            names[left] = names[right]
    return names[:left + 1]

names = ["Alice", "Bob", "Bob", "Charlie", "Charlie", "Charlie", "David"]
result = remove_duplicates(names)
print(f"Unique names: {result}")
left = [1,5,8,9]
right = [2,4,8,12,14,15]

def merge(left, right):
    
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

merged = merge(left, right)
print(merged)
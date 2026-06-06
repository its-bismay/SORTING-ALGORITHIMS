# merge Sort
# Time: O(n log n)
# Space: O(1)

A = [-5, 3, 2, 1, -3, -3, 7, 2, 2]

def merge_sort(arr):
    n = len(arr)
    
    if n == 1:
        return arr
    
    m = n // 2
    
    L = arr[:m]
    R = arr[m:]
    
    L = merge_sort(L)
    R = merge_sort(R)
    
    sorted_arr = []
    l, r = 0, 0
    
    while l < len(L) and r < len(R):
        if L[l] < R[r]:
            sorted_arr.append(L[l])
            l += 1
        else:
            sorted_arr.append(R[r])
            r += 1
    
    while l < len(L):
        sorted_arr.append(L[l])
        l += 1
    while r < len(R):
        sorted_arr.append(R[r])
        r += 1
    
    return sorted_arr

print(f'Array A before sorting: {A}')
A = merge_sort(A)
print(f'Array A after sorting: {A}')
        
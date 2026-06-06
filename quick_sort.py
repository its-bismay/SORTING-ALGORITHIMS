# quick Sort
# Time: O(n log n) -> average time worst is n^2
# Space: O(n)

A = [-5, 3, 2, 1, -3, -3, 7, 2, 2]

def quick_sort(arr):
    n = len(arr)
    
    if n <= 1:
        return arr
    
    p = arr[-1]
    
    L = [x for x in arr[:-1] if x <= p]
    R = [x for x in arr[:-1] if x > p]
    
    L = quick_sort(L)
    R = quick_sort(R)
    
    return L + [p] + R

A = quick_sort(A)
print(A)
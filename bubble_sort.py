# Bubble Sort
# Time: O(n^2)
# Space: O(1)

A = [-5, 3, 2, 1, -3, -3, 7, 2, 2]

def BubbleSort(arr):
    n = len(arr)
    isDone = True
    while isDone:
        isDone = False
        for i in range(1,n):
            if arr[i-1] > arr[i]:
                isDone = True
                arr[i-1], arr[i] = arr[i], arr[i-1]

BubbleSort(A)
print(A)
            
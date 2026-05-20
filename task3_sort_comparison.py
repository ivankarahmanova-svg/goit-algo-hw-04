import random
import timeit
def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i-1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
    return a
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
def merge(left, right):
    result = []
    i = j = 0
    while i<len(left) and j<len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i +=1
        else:
            result.append(right[j])
            j +=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
def timsort(arr):
    return sorted(arr)
def test_sort_algorithms():
    sizes = [1000, 5000, 10000]
    for size in sizes:
        data = [random.randint(1, size) for _ in range(size)]
        
        t_ins = timeit.timeit(lambda: insertion_sort(data), number=1)
        t_merge = timeit.timeit(lambda: merge_sort(data), number=1)
        t_tim = timeit.timeit(lambda: timsort(data), number=1)
        print(f"Розмір: {size}")
        print(f"Сортування вставками: {t_ins:.4f} с")
        print(f"Сортування злиттям: {t_merge:.4f} с")
        print(f"Timsort (sorted): {t_tim:.4f} с\n")
if __name__ == "__main__":
    test_sort_algorithms()

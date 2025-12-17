def heap_sort(a):
    n = len(a)
    for i in range(n):
        for j in range(i+1, n):
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]

a = [5, 3, 8, 4, 2]
heap_sort(a)
print(a)

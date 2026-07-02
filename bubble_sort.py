def bubble_sort(arr):
    # Делаем копию, чтобы не менять исходный список
    a = arr[:]
    n = len(a)
    for i in range(n):
        # Флаг, чтобы остановиться, если обменов не было (оптимизация)
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print("Исходный:", data)
    print("Пузырьком:", bubble_sort(data))

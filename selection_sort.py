def selection_sort(arr):
    # Делаем копию, чтобы не менять исходный список
    a = arr[:]
    n = len(a)
    for i in range(n):
        # Считаем, что минимум на текущей позиции
        min_idx = i
        # Ищем реальный минимум в оставшейся части
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        # Меняем местами найденный минимум с текущей позицией
        a[i], a[min_idx] = a[min_idx], a[i]
    return a


if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print("Исходный:", data)
    print("Выбором:", selection_sort(data))

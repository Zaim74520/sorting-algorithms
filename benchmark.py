import random
import time
import matplotlib.pyplot as plt

# Импортируем твои функции из предыдущих файлов
from bubble_sort import bubble_sort
from selection_sort import selection_sort


# Сортировка вставками (нужно добавить, т.к. в задании 3 алгоритма)
def insertion_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# Функция замера времени
def measure_time(sort_func, data):
    start = time.perf_counter()
    sort_func(data)
    end = time.perf_counter()
    return end - start


# Размеры списков для теста
sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]

times_bubble = []
times_selection = []
times_insertion = []

for n in sizes:
    # Для каждого размера создаём новый случайный список
    data = [random.randint(0, 10000) for _ in range(n)]

    # Замеряем каждый алгоритм на копии списка (чтобы не сортировать уже отсортированный)
    times_bubble.append(measure_time(bubble_sort, data[:]))
    times_selection.append(measure_time(selection_sort, data[:]))
    times_insertion.append(measure_time(insertion_sort, data[:]))

# Построение графика
plt.figure(figsize=(10, 6))
plt.plot(sizes, times_bubble, marker="o", label="Пузырьком")
plt.plot(sizes, times_selection, marker="s", label="Выбором")
plt.plot(sizes, times_insertion, marker="^", label="Вставками")

plt.title("Сравнение времени сортировки (пузырьком, выбором, вставками)")
plt.xlabel("Размер списка (n)")
plt.ylabel("Время (секунды)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

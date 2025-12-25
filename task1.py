def process_array(arr):
    """
    Функція для обробки масиву згідно з завданням:
    1. Добуток елементів з парними індексами
    2. Сума між першим і останнім нулем
    3. Перетворення масиву
    """

    product = 1
    for i in range(0, len(arr), 2):
        product *= arr[i]


    zero_indices = [i for i in range(len(arr)) if arr[i] == 0]
    sum_between_zeros = 0

    if len(zero_indices) >= 2:
        start = zero_indices[0]
        end = zero_indices[-1]
        for i in range(start + 1, end):
            sum_between_zeros += arr[i]


    positives = [x for x in arr if x >= 0]
    negatives = [x for x in arr if x < 0]
    transformed_array = positives + negatives

    return product, sum_between_zeros, transformed_array


def main():
    """Основна програма"""

    print("=" * 50)
    print("Обробка одновимірного масиву")
    print("=" * 50)
    
    n = int(input("Введіть кількість елементів масиву: "))
    array = []
    
    for i in range(n):
        array.append(int(input(f"Елемент {i}: ")))
    

    prod, sum_zero, new_array = process_array(array)
    

    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТИ:")
    print("=" * 50)
    print(f"Добуток елементів з парними номерами: {prod}")
    print(f"Сума елементів між першим і останнім нулем: {sum_zero}")
    print(f"Перетворений масив: {new_array}")


if __name__ == "__main__":
    main()
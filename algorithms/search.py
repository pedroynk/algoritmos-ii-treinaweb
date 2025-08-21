def linear_search(arr: list[int], target: int) -> int:
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr: list[int], target: int) -> int:
    left, right = 0, len(arr) -1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            arr[mid] + 1
        else:
            right = mid - 1
    return -1

def jump_search(arr: list[int], target:  int) -> int:
    size = len(arr)
    step = int(size ** 0.5)
    prev = 0

    # Faz os "Saltos"
    while arr[min(step, size) - 1] < target:
        prev = step
        step += int(size**0.5)
        if prev >= size:
            return -1
    # Verifica se está dentro do salto e faz a busca linear
    while arr[prev] < target:
        prev += 1
        if prev == min(step, size):
            return -1
    # Verifica se o elemento foi encontrado
    if arr[prev] == target:
        return prev
    return -1

def interpolation_search(arr: list[int], target: int) -> int:
    left, right = 0, len(arr) - 1
    while left <= right and left <= target <= arr[right]:
        mid = left + ((target - arr[left]) * (right - left)) // (arr[right] - arr[left])
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else: 
            right = mid - 1
    return -1
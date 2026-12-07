import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    if(new_shape[0] * new_shape[1] != len(a) * len(a[0])):
        return []
    
    store = []
    for i in range(len(a)):
        for j in range(len(a[0])):
            store.append(a[i][j])

    reshaped_matrix: list[list[int|float]] = []
    idx = 0
    for i in range(new_shape[0]):
        reshaped_matrix.append([])
        for j in range(new_shape[1]):
            reshaped_matrix[i].append(store[idx])
            idx += 1
    
    return reshaped_matrix
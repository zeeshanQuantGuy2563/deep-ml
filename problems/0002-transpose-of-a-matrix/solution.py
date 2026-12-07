def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    ans: list[list[int | float]] = [];

    tra_rows = len(a[0])
    tra_colms = len(a)

    for i in range(tra_rows):
        ans.append([])
        for j in range(tra_colms):
            ans[i].append(a[j][i])
    
    return ans
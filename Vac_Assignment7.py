def  insertAtPosition(arr: List[int], X: int, P: int) -> List[int]:
    for i in range (len(arr)-1, P, -1 ):
        arr[i]=arr[i-1]
    arr[P]=X
    return arr

def leftShift(arr: List[int], K: int) -> List[int]:
    n = len(arr)
    if K>=n:
        return [0]*n
    return arr[K:]+[0]*K

def rightShift(arr: List[int], K: int) -> List[int]:
    n=len(arr)
    if K >= n:
        return[0]*n
    return [0]*K + arr[:n - K]
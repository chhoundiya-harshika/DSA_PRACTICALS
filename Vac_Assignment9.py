def duplicateZeros(arr: List[int]) -> List[int]:
    n=len(arr)
    zeros=arr.count(0)
    i = n - 1
    j= n -1 + zeros 

    while i>=0:
        if j<n:
            arr[j]=arr[i]
        j-=1
        if arr[i]==0:
            if j<n:
                arr[j]=0
            j-=1
        i-=1
    return arr


def shuffleArray(arr: List[int], n: int) -> List[int]:
    result=[]
    for i in range(n):
        result.append(arr[i])
        result.append(arr[i+n])
    return result

def rotateArray(arr: List[int], r: int) -> List[int]:
    if not arr:
        return arr
    n = len(arr)
    r = r % n
    return arr[r:] + arr[:r]


def rotateArray(arr: List[int], r: int) -> List[int]:
    if not arr:
        return arr
    n = len(arr)
    r =  r % n
    return arr[-r:]+arr[:-r]
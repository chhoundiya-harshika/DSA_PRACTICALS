def anagram(n1: int, n2: int) -> bool:
    
    return sorted(str(n1))== sorted(str(n2))

def countFreq(n: int, k: int) -> list[int]:
    freq=[0]*10
    for digit in str(n):
        freq[int(digit)]+=1
    return [i for i in range(10) if freq[i]>=k]
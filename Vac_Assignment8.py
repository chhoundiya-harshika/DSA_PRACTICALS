class Solution:
    def moveZeroes(self, nums: List[int]) -> List[int]:
        pos=0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[pos],nums[i]=nums[i], nums[pos]
                pos+=1

def deleteAllOccurrences(arr: List[int], X: int) -> List[int]:
    pos =0
    for i in range(len(arr)):
        if arr[i]!=X:
            arr[pos]=arr[i]
            pos+=1
    while pos<len(arr):
        arr[pos]=0
        pos+=1
    return arr

def deleteAtIndex(arr: List[int], P: int) -> List[int]:
    N=len(arr)
    if 0<=P<N:
        for i in range(P,N - 1):
            arr[i]=arr[i+1]
        arr[N-1] = 0
    return arr

def insertZeroAfterEveryElement(arr: List[int] ) -> List[int]:
    n = len(arr)
    for i in range((n-1)//2, -1 , -1):
        if 2*i+1<n:
            arr[2*i+1]=0
        arr[2*i]=arr[i]
    return arr
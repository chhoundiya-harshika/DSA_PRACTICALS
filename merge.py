#sort []
def merge(arr,low,mid,high):
    left=arr[low:mid+1]
    right=arr[mid+1:high+1]
    
    i=j=0
    k=low
    
    while i<len(left)and j<len(right):
        if arr[i]<right[j]:
            arr[k]=left[i]
            i+=1
        else:
            arr[k]=right[j]
            j+=1
        k+=1
    
    while i<len(left):
        arr[k]=left[i]
        i+=1
        k+=1
    while j<len(right):
        arr[k]=right[j]
        j+=1
        k+=1
def merge_sort(arr, low, high):
    # Base case: stop when the subarray has 1 or 0 elements
    if low >= high:
        return

    mid = (low + high) // 2
    merge_sort(arr, low, mid)
    merge_sort(arr, mid + 1, high)
    merge(arr, low, mid, high)

arr=[28,17,44,5,10,81,11]

merge_sort(arr,0,len(arr)-1)
print("sorted array:",arr)
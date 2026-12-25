#2.Write a program to accept array elements from user and write a quick sort function to sort the array elements
def partition(arr,low,high):
    pivot=arr[high]
    i=low-1
    for j in range(low,high):
        if arr[j]<=pivot:
            i+=1
            arr[j],arr[i]=arr[j],arr[i]
    arr[i+1], arr[high]=arr[high],arr[i+1]
    return i+1
def quick_sort(arr,low,high):
    if low<high:
        mid=partition(arr,low,high)
        quick_sort(arr,low,mid-1)
        quick_sort(arr,mid+1,high)
user_input = input("Enter the array elements separated by spaces: ")
arr = [int(x) for x in user_input.split()]

print("Original array:", arr)
quick_sort(arr,0,len(arr)-1)
print("sorted array element:",arr)


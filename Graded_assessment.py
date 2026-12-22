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
            arr[i]=right[j]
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

arr=[28, 17, 44, 5, 10, 81, 11]

merge_sort(arr,0,len(arr)-1)
print("sorted array:",arr)

# #2.Write a program to accept array elements from user and write a quick sort function to sort the array elements
# def partition(arr,low,high):
#     pivot=arr[high]
#     i=low-1
#     for j in range(low,high):
#         if arr[j]<=pivot:
#             i+=1
#             arr[j],arr[i]=arr[j],arr[i]
#     arr[i+1], arr[high]=arr[high],arr[i+1]
#     return i+1
# def quick_sort(arr,low,high):
#     if low<high:
#         mid=partition(arr,low,high)
#         quick_sort(arr,low,mid-1)
#         quick_sort(arr,mid+1,high)
# user_input = input("Enter the array elements separated by spaces: ")
# arr = [int(x) for x in user_input.split()]

# print("Original array:", arr)
# quick_sort(arr,0,len(arr)-1)
# print("sorted array element:",arr)

# 3.3. Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
# def Bubble_Sort(arr):
#     low=0
#     high=len(arr)-1
#     for i in  range(low,high):
#         for j in  range(low,high-i):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#     return arr

# user_input = input("Enter the array elements separated by spaces: ")
# arr = [int(x) for x in user_input.split()]

# print("Original array:", arr)

# Call the Bubble_Sort function
# Bubble_Sort(arr)

# print("Sorted array:", arr)

# b. Create Binary_Search  Function to search any elements in the data set
    
# def binary_search(arr,key):
#     low=0
#     high=len(arr)-1
#     while low<=high:
#         mid=(low+high)//2
#         if arr[mid]==key:
#             return mid
#         elif arr[mid]<key:
#             low=mid+1
#         else:
#             high=mid-1
#         return -1 
    
# user_input = input("Enter the array elements separated by spaces: ")
# arr = [int(x) for x in user_input.split()]

# print("Original array:", arr)
# key=44
# result=binary_search(arr,key)
# if result!=-1:
#     print("ELEMENT FOUND:", arr)
# else:
#     print("ELEMENT NOT FOUND:",arr)
        

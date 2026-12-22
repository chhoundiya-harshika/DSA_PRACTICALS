# b. Create Binary_Search  Function to search any elements in the data set
    
def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
        return -1 
    
user_input = input("Enter the array elements separated by spaces: ")
arr = [int(x) for x in user_input.split()]

print("Original array:", arr)
key=44
result=binary_search(arr,key)
if result!=-1:
    print("ELEMENT FOUND:", arr)
else:
    print("ELEMENT NOT FOUND:",arr)
        

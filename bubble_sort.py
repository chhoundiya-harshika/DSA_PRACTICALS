# 3.3. Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
def Bubble_Sort(arr):
    low=0
    high=len(arr)-1
    for i in  range(low,high):
        for j in  range(low,high-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr

user_input = input("Enter the array elements separated by spaces: ")
arr = [int(x) for x in user_input.split()]

print("Original array:", arr)

# Call the Bubble_Sort function
Bubble_Sort(arr)

print("Sorted array:", arr)
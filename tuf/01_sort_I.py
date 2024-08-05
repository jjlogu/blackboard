
def bubble_sort(arr):
    for i in range(len(arr), -1, -1):
        for j in range(0, i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def bubble_sort_r(arr, n):
    if n == 1:
        return
    '''
    The best case occurs if the given array is already sorted. We can reduce the time complexity to O(N) by just adding a small check inside the recursive function. 
    We will check in the first recursion call if any swap is taking place. If the array is already sorted no swap will occur and we will return from the recursion call. 
    Thus the number of recursions will be just 1. And our overall time complexity will be O(N).
    '''
    didSwap = False
    for j in range(0, n-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
            didSwap = True
    if not didSwap:
        return
    bubble_sort_r(arr, n-1)


def selection_sort(arr):
    for i in range(len(arr)):
        min = i
        for j in range(i+1, len(arr)):
            if arr[min] > arr[j]:
                min = j
        arr[min], arr[i] = arr[i], arr[min]
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        j=i
        while j > 0 and arr[j] < arr[j-1]:
            arr[j], arr[j-1] = arr[j-1], arr[j]
            j-=1
    
    return arr

def insertion_sort_r(arr, i):
    if i >= len(arr):
        return
    j = i 
    while j > 0 and arr[j] < arr[j-1]:
        arr[j], arr[j-1] = arr[j-1], arr[j]
        j -= 1
    insertion_sort_r(arr, i+1)


def merge_sort(arr):
    def merge_sort_alg(low, high):
        if low >= high:
            return
        mid = int((low+high)/2)
        merge_sort_alg(low, mid)
        merge_sort_alg(mid+1, high)
        merge(low, mid, high)
    def merge(low, mid, high):
        temp = []
        left = low
        right = mid+1
        while left <= mid and right <= high:
            if arr[left] < arr[right]:
                temp.append(arr[left])
                left += 1
            else:
                temp.append(arr[right])
                right += 1
        
        while(left <= mid):
            temp.append(arr[left])
            left += 1
        while(right <= high):
            temp.append(arr[right])
            right += 1

        for i in range(low, high+1):
            arr[i]=temp[i-low]
    merge_sort_alg(0, len(arr)-1)

    return arr

def quick_sort(arr):
    def quick_sort_r(arr, low, high):
        if low >= high:
            return
        p_index =  partition(arr, low, high)
        print(arr)
        quick_sort_r(arr, low, p_index-1)
        quick_sort_r(arr, p_index+1, high)

    def partition(arr, low, high) -> int:
        pivot = arr[low]
        left = low+1
        right = high
        while left < right:
            while arr[left] <= pivot and left < high:
                left+=1
            while arr[right] > pivot and right > low+1:
                right-=1
            if left < right:
                arr[left], arr[right] = arr[right], arr[left]
        arr[low], arr[right] = arr[right], arr[low]
        return right

    quick_sort_r(arr, 0, len(arr)-1)



def main():
    arr = [3,1,6,2,4,9,7,8]
    arr1 = [13,46,24,52,20,9]
    # print(selection_sort(arr[:]))
    # print(bubble_sort(arr[:]))
    t = arr[:]
    print(t)
    # bubble_sort_r(t, len(t))
    # insertion_sort_r(t, 1)
    quick_sort(t)
    print(t)
    # print(insertion_sort(arr[:]))
    # print(merge_sort(arr[:]))



if __name__ == '__main__':
    main()
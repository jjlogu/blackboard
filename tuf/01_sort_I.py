
def bubble_sort(arr):
    for i in range(len(arr), -1, -1):
        for j in range(0, i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def bubble_sort_r(arr, n):
    if n == 1:
        return
    for j in range(0, n-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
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
    for i in range(1,len(arr)):
        for j in range(i, 0, -1):
            if arr[j] < arr[j-1]:
                arr[j], arr[j-1] = arr[j-1], arr[j]
            print((i,j),arr)
    
    return arr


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


def main():
    arr = [3,1,6,2,4,9,7,8]
    arr1 = [13,46,24,52,20,9]
    # print(selection_sort(arr[:]))
    # print(bubble_sort(arr[:]))
    t = arr[:]
    print(t)
    bubble_sort_r(t, len(t))
    print(t)
    # print(insertion_sort(arr[:]))
    # print(merge_sort(arr[:]))



if __name__ == '__main__':
    main()
import unittest

def bubble_sort(arr):
    for i in range(len(arr), -1, -1):
        for j in range(0, i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def bubble_sort_r(arr):
    def bubble_sort_rec(arr, n):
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
        bubble_sort_rec(arr, n-1)
    bubble_sort_rec(arr, len(arr))
    return arr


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
        # print(arr, low, high)
        p_index =  partition(arr, low, high)
        # print(arr, low, high, p_index)
        quick_sort_r(arr, low, p_index-1)
        quick_sort_r(arr, p_index+1, high)

    def partition(arr, low, high) -> int:
        pivot = arr[low]
        left = low
        right = high
        while left < right:
            while arr[left] <= pivot and left < high:
                left+=1
            while arr[right] > pivot and right > low:
                right-=1
            if left < right:
                arr[left], arr[right] = arr[right], arr[left]
        arr[low], arr[right] = arr[right], arr[low]
        return right

    quick_sort_r(arr, 0, len(arr)-1)
    return arr


class TestSortingAlgorithms(unittest.TestCase):
    
    def setUp(self):
        self.test_cases = [
            ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
            ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
            ([3, 0, 2, 5, -1, 4, 1], [-1, 0, 1, 2, 3, 4, 5]),
            ([], []),
            ([1], [1]),
            ([2, 1], [1, 2]),
            ([3, 3, 3, 3], [3, 3, 3, 3]),
        ]
    
    def test_bubble_sort(self):
        for input_list, expected in self.test_cases:
            with self.subTest(input_list=input_list):
                self.assertEqual(bubble_sort(input_list.copy()), expected)
    
    def test_bubble_sort_r(self):
        for input_list, expected in self.test_cases:
            with self.subTest(input_list=input_list):
                self.assertEqual(bubble_sort_r(input_list.copy()), expected)
                
    def test_selection_sort(self):
        for input_list, expected in self.test_cases:
            with self.subTest(input_list=input_list):

                self.assertEqual(selection_sort(input_list.copy()), expected)
                
    def test_insertion_sort(self):
        for input_list, expected in self.test_cases:
            with self.subTest(input_list=input_list):
                self.assertEqual(insertion_sort(input_list.copy()), expected)

    def test_merge_sort(self):
            for input_list, expected in self.test_cases:
                with self.subTest(input_list=input_list):
                    self.assertEqual(merge_sort(input_list.copy()), expected)
    
    def test_quick_sort(self):
            for input_list, expected in self.test_cases:
                with self.subTest(input_list=input_list):
                    self.assertEqual(quick_sort(input_list.copy()), expected)


def main():
    unittest.main()
    # arr = [3,1,6,2,4,9,7,8]
    # arr1 = [13,46,24,52,20,9]



if __name__ == '__main__':
    main()
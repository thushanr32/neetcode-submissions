class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        flatten_matrix = [elem for row in matrix for elem in row]

        def binary_search(arr, target):
            L = 0
            R = len(arr) - 1
            while L <= R:
                mid = (L + R) // 2
                if arr[mid] == target:
                    return True
                elif arr[mid] > target:
                    R = mid - 1
                else:
                    L = mid + 1
            return False
        
        return binary_search(flatten_matrix, target)

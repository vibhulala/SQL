
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        temp = [0] * len(nums)

        def merge_sort(left, right):

            # Base case
            if left >= right:
                return

            # Divide
            mid = (left + right) // 2

            merge_sort(left, mid)
            merge_sort(mid + 1, right)

            # Merge
            i = left
            j = mid + 1
            k = left

            while i <= mid and j <= right:

                if nums[i] <= nums[j]:
                    temp[k] = nums[i]
                    i += 1
                else:
                    temp[k] = nums[j]
                    j += 1

                k += 1

            # Copy remaining left elements
            while i <= mid:
                temp[k] = nums[i]
                i += 1
                k += 1

            # Copy remaining right elements
            while j <= right:
                temp[k] = nums[j]
                j += 1
                k += 1

            # Copy merged elements back into nums
            for k in range(left, right + 1):
                nums[k] = temp[k]

        merge_sort(0, len(nums) - 1)

        return nums

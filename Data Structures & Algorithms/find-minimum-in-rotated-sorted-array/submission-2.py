class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        left, right = 0, len(nums)
        res = nums[0]

        while left < right:
            // base case - not rotated
            if nums[left] < nums[right]:
                res = min(res, nums[left])
                return res

            mid = (left + right) // 2
            min(res, nums[mid])

            Find: are we in left or right sorted portion?
            If in left sorted, search in right sorted.
            Else, in left sorted.

            // check in left sorted portion
            if nums[mid] >= nums[left]:
                left = mid + 1

            // check in right sorted portion
            else:
                right = mid - 1

            // output
            return res
        """

        left, right = 0, len(nums) - 1
        res = nums[0]

        while left <= right:
            if nums[left] < nums[right]:
                res = min(res, nums[left])
                break

            mid = (left + right) // 2
            res = min(res, nums[mid])

            if nums[mid] >= nums[left]:
                left = mid + 1

            else:
                right = mid - 1

        return res

        
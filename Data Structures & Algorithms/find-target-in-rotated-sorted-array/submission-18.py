class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        Apply binary search.

        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            // mid element is the target
            if nums[mid] == target:
                return mid

            // 1. mid is in left sorted portion
            if nums[left] <= nums[mid]:
                // 1.1. target is greater than mid. Then, skip left portion of mid.
                if target > nums[mid]:
                    left = mid + 1

                // 1.2. target is less than mid and target is greater than left most element.
                if target < nums[mid] and target >= nums[left]:
                    right = mid - 1
                
                // 1.3. target is less than mid and target is greater than left most element.
                else:
                    left = mid + 1

            // 2. mid is in right sorted portion
            else:
                // 2.1. target is less than mid
                if target < nums[mid]:
                    right = mid - 1

                // 2.2. target is greater than mid
                // it can be left or right
                // 2.2.1. target is greater than mid and less than right most element
                if target > nums[mid] and target <= nums[right]:
                    left = mid + 1

                // 2.2.2. target is greater than mid and greater than right most element
                else:
                    right = mid - 1
        """

        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # mid is in left sorted array
            if nums[left] <= nums[mid]:
                if target > nums[mid]:
                    left = mid + 1

                if target < nums[mid] and target >= nums[left]:
                    right = mid - 1

                else:
                    left = mid + 1
                


            # mid is in right sorted array
            else:
                if target < nums[mid]:
                    right = mid - 1

                if target > nums[mid] and target <= nums[right]:
                    left = mid + 1

                else:
                    right = mid - 1

        return -1


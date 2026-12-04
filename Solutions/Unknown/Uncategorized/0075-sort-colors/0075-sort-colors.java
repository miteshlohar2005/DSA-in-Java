class Solution {

    public void sortColors(int[] nums) {

        // Pointer for 0
        int left = 0;

        // Current element
        int mid = 0;

        // Pointer for 2
        int right = nums.length - 1;

        // Run until mid crosses right
        while (mid <= right) {

            // If element is 0
            if (nums[mid] == 0) {

                // Swap left and mid
                int temp = nums[left];
                nums[left] = nums[mid];
                nums[mid] = temp;

                left++;
                mid++;
            }

            // If element is 1
            else if (nums[mid] == 1) {

                // Move mid only
                mid++;
            }

            // If element is 2
            else {

                // Swap mid and right
                int temp = nums[mid];
                nums[mid] = nums[right];
                nums[right] = temp;

                right--;
            }
        }
    }
}
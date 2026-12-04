
import java.util.Arrays;

class Solution {
    public int threeSumClosest(int[] nums, int target) {

        Arrays.sort(nums);

        int closestSum = nums[0] + nums[1] + nums[2];

        for (int i = 0; i < nums.length - 2; i++) {

            int left = i + 1;
            int right = nums.length - 1;

            while (left < right) {

                int sum = nums[i] + nums[left] + nums[right];

                // Check which sum is closer to target
                if (Math.abs(target - sum) <
                    Math.abs(target - closestSum)) {

                    closestSum = sum;
                }

                // Exact target found
                if (sum == target) {
                    return sum;
                }

                // Move pointers
                else if (sum < target) {
                    left++;
                }
                else {
                    right--;
                }
            }
        }

        return closestSum;
    }
}

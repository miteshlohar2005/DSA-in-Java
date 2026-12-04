import java.util.*;

class Solution {

    public List<List<Integer>> threeSum(int[] nums) {

        int n = nums.length;

        // Final answer list
        List<List<Integer>> ans = new ArrayList<>();

        // Sort array
        Arrays.sort(nums);

        // Fix one element
        for (int i = 0; i < n - 2; i++) {

            // Skip duplicate i values
            if (i > 0 && nums[i] == nums[i - 1]) {
                continue;
            }

            int left = i + 1;
            int right = n - 1;

            // Two pointer
            while (left < right) {

                int sum = nums[i] + nums[left] + nums[right];

                // Triplet found
                if (sum == 0) {

                    ans.add(Arrays.asList(nums[i], nums[left], nums[right]));

                    // Skip duplicate left values
                    while (left < right && nums[left] == nums[left + 1]) {
                        left++;
                    }

                    // Skip duplicate right values
                    while (left < right && nums[right] == nums[right - 1]) {
                        right--;
                    }

                    left++;
                    right--;
                }

                // Sum is smaller
                else if (sum < 0) {
                    left++;
                }

                // Sum is bigger
                else {
                    right--;
                }
            }
        }

        return ans;
    }
}
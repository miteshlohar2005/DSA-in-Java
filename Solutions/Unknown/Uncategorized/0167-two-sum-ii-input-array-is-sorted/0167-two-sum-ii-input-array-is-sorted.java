class Solution {
    public int[] twoSum(int[] numbers, int target) {

        // Left pointer starts from beginning
        int left = 0;

        // Right pointer starts from end
        int right = numbers.length - 1;

        // Traverse until pointers meet
        while (left < right) {

            // Current sum
            int sum = numbers[left] + numbers[right];

            // Target found
            if (sum == target) {
                return new int[]{left + 1, right + 1}; // 1-based index
            }

            // Sum is smaller, increase it
            else if (sum < target) {
                left++;
            }

            // Sum is larger, decrease it
            else {
                right--;
            }
        }

        // This line will never execute
        // because exactly one solution exists
        return new int[]{-1, -1};
    }
}
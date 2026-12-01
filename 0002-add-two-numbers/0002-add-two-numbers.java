class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {

        // Dummy node
        ListNode dummy = new ListNode(0);

        // Current node
        ListNode current = dummy;

        // Carry
        int carry = 0;

        // Continue while lists or carry exists
        while (l1 != null || l2 != null || carry != 0) {

            int value1 = 0;
            int value2 = 0;

            // Get value from l1
            if (l1 != null) {
                value1 = l1.val;
                l1 = l1.next;
            }

            // Get value from l2
            if (l2 != null) {
                value2 = l2.val;
                l2 = l2.next;
            }

            // Add both values and carry
            int sum = value1 + value2 + carry;

            // Find digit
            int digit = sum % 10;

            // Find carry
            carry = sum / 10;

            // Create new node
            current.next = new ListNode(digit);

            // Move current
            current = current.next;
        }

        return dummy.next;
    }
}
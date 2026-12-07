# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        #We need to be able to go in ONE direction and check if its a plaidrome
        #Option 1: Make a duplicate reversed linked list, and traverse that way O(n) time & space
        #Option 2: Slow & Fast, slow creates a queue and keeps progressing and checks if the queue was valid O(N)
        #Option 3: Slow & Fast. Reverse the second half of the linked list. Then another traversal with  pointer in front and middle.

        #Get the middle
        slow_pointer = fast_pointer = ListNode()
        slow_pointer.next = head
    
        while fast_pointer and fast_pointer.next:
            fast_pointer = fast_pointer.next.next
            slow_pointer = slow_pointer.next
        
        #Reverse from the middle
        previous_node = None
        current_pointer = slow_pointer.next
        while current_pointer:
            next_pointer = current_pointer.next
            current_pointer.next = previous_node

            previous_node = current_pointer
            current_pointer = next_pointer
        

        #Connect then Read from head and slow pointer
        slow_pointer = previous_node
        current_pointer = head
        
        while slow_pointer:
            if current_pointer.val != slow_pointer.val: return False
            slow_pointer = slow_pointer.next
            current_pointer = current_pointer.next
        return True
        
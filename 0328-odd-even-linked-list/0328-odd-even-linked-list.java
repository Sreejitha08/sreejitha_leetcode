/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode oddEvenList(ListNode head) {
        ArrayList<Integer>o=new ArrayList<>();
        ArrayList<Integer>e=new ArrayList<>();
        ListNode temp=head;
        int c=1;
        while(temp!=null){
            if (c%2==0) e.add(temp.val);
            else o.add(temp.val);
            temp=temp.next;
            c+=1;
        }
        temp=head;
        for(int i=0;i<o.size();i++){
            temp.val=o.get(i);
            temp=temp.next;
        }
        for(int i=0;i<e.size();i++){
            temp.val=e.get(i);
            temp=temp.next;
        }
        return head;
    }
}
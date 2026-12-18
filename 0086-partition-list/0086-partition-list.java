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
    public ListNode partition(ListNode head, int x) {
        ArrayList<Integer> a=new ArrayList<>();
        ArrayList<Integer> b=new ArrayList<>();
        ListNode temp=head;
        while(temp!=null){
            if(temp.val<x) a.add(temp.val);
            else b.add(temp.val);
            temp=temp.next;
        }
        temp=head;
        for(int i=0;i<a.size();i++){
            temp.val=a.get(i);
            temp=temp.next;
        }
        for(int i=0;i<b.size();i++){
            temp.val=b.get(i);
            temp=temp.next;
        }
        return head;
    }
}
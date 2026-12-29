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
    public ListNode reverseEvenLengthGroups(ListNode head) {
        ArrayList<Integer> a=new ArrayList<>();
        ArrayList<Integer> res=new ArrayList<>();
        ListNode temp=head;
        while(temp!=null){
            a.add(temp.val);
            temp=temp.next;
        }
        int c=1;
        int i=0;
        int count=1;
        ArrayList<Integer> l=new ArrayList<>();
        while(i<a.size()){
            while(i<a.size() && c<=count){
                l.add(a.get(i));
                i+=1;
                c+=1;
            }
            c=1;
            count+=1;
            if(l.size()%2==0){
                for(int j=l.size()-1;j>=0;j--){
                    res.add(l.get(j));
                }
            }
            else{
                for(int j=0;j<l.size();j++){
                    res.add(l.get(j));
                }
            }
            l.clear();
        }
        temp=head;
        i=0;
        while(temp!=null){
            temp.val=res.get(i);
            i+=1;
            temp=temp.next;
        }
        return head;
    }
}
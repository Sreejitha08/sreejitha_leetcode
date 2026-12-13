class Solution {
    public String replaceDigits(String s) {
        String res="";
        int i;
        for(i=0;i<s.length();i++){
            if(i%2==0){
                res=res+s.charAt(i);
            }
            else{
                int c=s.charAt(i-1)+s.charAt(i)-48;
                char ch=(char)c;
                res=res+ch;
            }
        }
        return res;
    }
}
class Solution {
    static int closestNumber(int n, int m) {
        // code here
        boolean isNeg = (n < 0);
        
        int posN = Math.abs(n);
        int posM = Math.abs(m);
        
        int q = posN % posM;
        if(q == 0) return n;
        
        int lower = posN - q; //12
        int higher = posN + (posM-q);//16
        
        int step1 = q; //1
        int step2 = posM - q;// (4-1) 3
        
        int ans;
        if(step1 == step2) {
            ans = Math.max(lower, higher);
        }else {
            ans = (step1 < step2) ? lower : higher;
        }
        
        return (isNeg) ? -ans : ans;
    }
}
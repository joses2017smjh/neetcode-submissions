class Solution {
public:
    int countSubstrings(string s) {
        int count = 0;

        for(int x = 0; x < s.size(); x++){
            int l = x;
            int r = x;
            while (l >= 0 && s.size() > r && s[r] == s[l]){
                l--;
                r++;
                count++;
            }
            l = x;
            r = x + 1;
            while(l>= 0 && s.size()> r && s[r] == s[l]){
                l--;
                r++;
                count++;
            }
        }
        return count;
        }
        
};

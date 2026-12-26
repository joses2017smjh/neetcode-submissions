class Solution {
public:
    bool isSubsequence(string s, string t) {
        int count = 0;
        if(s.size() == 0){
            return true;
        }
        for(int x = 0; x < t.size(); x++){
            if (t[x] == s[count]){
                count ++;
                if(count == s.size()){
                    return true;
                }
            }
        }
        return false;
    }
};
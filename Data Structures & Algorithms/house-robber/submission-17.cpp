class Solution {
public:
    int rob(vector<int>& nums) {
        int rob = 0;
        int rob2 = 0;
        int cost = 0;
        for (int sh : nums){
            cost = max(sh+rob, rob2);
            rob = rob2;
            rob2 = cost;
        }
        return cost;
    }
};

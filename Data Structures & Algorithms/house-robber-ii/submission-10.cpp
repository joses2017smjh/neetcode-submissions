class Solution {
public:
    int helpw(vector<int>& nums){
        int rob = 0;
        int rob2 = 0;
        int cost = 0;
        for(int sh : nums){
            cost = max(sh + rob, rob2);
            rob = rob2;
            rob2 = cost;
        }
        return cost;
    }
    int rob(vector<int>& nums) {
        vector<int> sol2 (nums.begin()+1, nums.end());
        vector<int> sol (nums.begin(), nums.end()-1 );
        int yo = max(helpw(sol), helpw(sol2));
        return max(yo, nums[0]);
    }
};

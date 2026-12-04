class Solution {
public:
    int rob(vector<int>& nums) {
       if (nums.size() == 0){
            return 0;
       }
       if (nums.size() == 1){
            return nums[0];
       }
       vector<int> res;
        res.push_back(nums[0]);
        res.push_back(max(res[0], nums[1]));

        for(int i = 2; i < nums.size(); i++){
            res.push_back(max(res[i-1], nums[i] + res[i-2]));
        }
        return res[nums.size()-1];


    }
};

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> check;
        vector<int> res;
        for (int x = 0; x < nums.size(); x++){
            int checker = target - nums[x];
            if (check.count(nums[x])){
                res.push_back(check[nums[x]]);
                res.push_back(x);

                return res;
            }
            check[checker] = x;
        }
        return res;
    }
};
 
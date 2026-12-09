class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        int slow =0;
        int fast = 0;
        for (int x = 0; x < nums.size(); x++){
            slow = nums[slow];
            fast = nums[nums[fast]];
            if (slow == fast){
                break;
            }
        }
        int start = 0;
        for (int x = 0; x < nums.size(); x++){
            slow = nums[slow];
            start = nums[start];
            if(slow == start){
                return slow;
            }
        }
        return -1;
        
    }
};

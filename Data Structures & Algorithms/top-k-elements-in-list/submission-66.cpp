
#include<unordered_map>
#include<vector>
#include<queue>
#include<utility>
#include<functional>
#include<algorithm>

class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        std::unordered_map<int, int> plss;
        std::vector<int> res;
        std::vector<std::pair<int, int>> fthis;
        //std::priority_queue<int, int> yo;

        for(auto i : nums){
            plss[i] ++;
        }
        for (auto [num, c] : plss){
            fthis.push_back({c, num});
        }
        std::priority_queue<std::pair<int,int>> heap(fthis.begin(), fthis.end());

        for(int i = 0; i < k; i++){
            res.push_back(heap.top().second);
            heap.pop();
        }
        /*     
        for i in range(pls.size()){
            if (yo.size() < k){
                push
            }
        }
        */
        return res;
    }
};
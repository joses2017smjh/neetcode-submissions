class Solution {
public:
    int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) {
        vector<int>fl(n, INT_MAX);
        
        fl[src] = 0;
        for(int x = 0; x < k + 1; x++){
            auto temp = fl;
            for(auto dir : flights){
                if (fl[dir[0]] == INT_MAX){
                    continue;
                }
                if (fl[dir[0]] + dir[2] < temp[dir[1]] ){
                    temp[dir[1]] = fl[dir[0]] + dir[2];
            }
        }
        fl = temp;
        }

        if (fl[dst] == INT_MAX){
            return -1;
        }
        return fl[dst];
    }
};

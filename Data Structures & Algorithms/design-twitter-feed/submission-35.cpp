class Twitter {
public:
    unordered_map<int, unordered_set<int>> followmap; 
    unordered_map<int, vector<pair<int, int>>> tweetmap;   
    int count;
    Twitter() {
            count = 0;         
    }
    
    void postTweet(int userId, int tweetId) {
        tweetmap[userId].push_back({count, tweetId});
        count++;
    }
    
    vector<int> getNewsFeed(int userId) {
        vector<int> res;
        using tweet = tuple<int, int, int, int>;
        vector<tweet> current;
        //priority_queue<tweet> leng;
        followmap[userId].insert(userId);
        for( auto user : followmap[userId]){
            if(tweetmap.count(user)){
                int cursize = tweetmap[user].size() -1;
                current.push_back({tweetmap[user][cursize].first, cursize -1, tweetmap[user][cursize].second, user});
            }
        }
        priority_queue<tweet> leng(less<tweet>{}, move(current));
        while (res.size() < 10 && !leng.empty()){
            auto[pio, size, id, user]= leng.top();
            res.push_back(id);
            leng.pop();
            if(size >= 0){
                leng.push({tweetmap[user][size].first, size-1, tweetmap[user][size].second, user});
            }

        }
        return res;
        
    }
    
    void follow(int followerId, int followeeId) {
       followmap[followerId].insert(followeeId);   
    }
    
    void unfollow(int followerId, int followeeId) {
        if(followmap[followerId].count(followeeId)){
                followmap[followerId].erase(followeeId);
        }
        
    }
};

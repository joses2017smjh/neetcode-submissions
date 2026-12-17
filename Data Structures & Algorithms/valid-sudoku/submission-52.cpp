class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        vector<unordered_set<int>> rows9(9);
        vector<unordered_set<int>> cols9(9);
        vector<unordered_set<int>> board9(9);

        for(int x = 0; x < board.size(); x++){
            for(int y = 0; y < board[0].size(); y++){
                int boardnum = (x/ 3) * 3 + (y/3);
                if (board[x][y] != '.'){
                    int coun = board[x][y] - '0';
                    if(!board9[boardnum].count(coun) && !cols9[y].count(coun) && !rows9[x].count(coun) ){
                        board9[boardnum].insert(coun);
                        cols9[y].insert(coun);
                        rows9[x].insert(coun);
                    }else{
                        return false;
                }
            }
        }
    }
            return true;
    }
};

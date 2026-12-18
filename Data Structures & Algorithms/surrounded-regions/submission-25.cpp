class Solution {
public:
    void dfs(vector<vector<char>>& board, int r,  int c){
        if(r < 0 || c < 0 || board.size() <= r || board[0].size() <= c ||board[r][c] != 'O'
){
            return;
        }
        board[r][c] = 'T';
        dfs(board, r+1, c);
        dfs(board, r-1, c); 
        dfs(board, r, c+1); 
        dfs(board, r, c-1);
    }
    void solve(vector<vector<char>>& board) {
        
        for(int x = 0; x < board.size(); x++){
            for(int y = 0; y < board[0].size(); y++){
                if (board[x][y] == 'O' && ( x == 0||  y == 0 || x == board.size() -1|| y == board[0].size() -1 )){

                    dfs(board, x, y);
                }
            }
        }
        for(int x = 0; x < board.size(); x++){
            for(int y = 0; y < board[0].size(); y++){
                if (board[x][y] == 'O'){
                    board[x][y] = 'X';
                }
            }
         }


        for(int x = 0; x < board.size(); x++){
            for(int y = 0; y < board[0].size(); y++){
                if (board[x][y] == 'T'){
                    board[x][y] = 'O';
                }
            }
         }
    
    }

};

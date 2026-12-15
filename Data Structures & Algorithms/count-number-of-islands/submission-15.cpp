class Solution {
public:
    void checker(vector<vector<char>>& grid, set<pair<int, int>>& visited, int x, int y ){
        int rows = grid.size();
        int cols = grid[0].size();
        if(visited.count({x,y}) || rows <= x || y >= cols || x < 0 || y < 0 || grid[x][y] == '0'){
               return;
        }

            visited.insert({x,y});
    
            checker(grid, visited, x+1, y);
            checker(grid, visited, x-1, y);
            checker(grid, visited, x, y+1);
            checker(grid, visited, x, y-1);
    }
    
    int numIslands(vector<vector<char>>& grid) {
        int count = 0;
        set<pair<int, int>> visited;
        int rows = grid.size();
        int cols = grid[0].size();
        for( int x = 0; x < rows; x++){
            for(int y = 0; y < cols; y++){
                if (grid[x][y]== '1' && !visited.count({x, y})){
                    checker(grid, visited, x, y);
                    count++;
                }
            }
        }
        return count;
        
   
    }
};

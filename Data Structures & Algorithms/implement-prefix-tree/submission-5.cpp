class TreeNode{
    public:
        unordered_map<char, TreeNode*> mp;
        bool last = false;
        TreeNode(){

        }
};
class PrefixTree {

public:
    TreeNode* root;
    
    PrefixTree() {
        this -> root = new TreeNode();
    }
    
    void insert(string word) {
        TreeNode* current = this ->root;
        for( char c : word){
            if(!current->mp.count(c)){
                current->mp[c] = new TreeNode();
            }
            current = current ->mp[c];
        }
        current -> last = true;
    }
    
    bool search(string word) {
       TreeNode* current = this -> root;
       for (char c : word){
            if(!current->mp.count(c)){
                return false;
            }
            current = current -> mp[c] ;      
       } 
       return current->last;
    
    }
    
    bool startsWith(string prefix) {
        TreeNode * current = this-> root;
        for( char c : prefix){
            if(!current-> mp.count(c)){
                return false;
            }
            current = current->mp[c];
        }
        return true;

        
    }
};

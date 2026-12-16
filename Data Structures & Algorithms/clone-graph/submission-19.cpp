/*
// Definition for a Node.
class Node {
public:
    int val;
    vector<Node*> neighbors;
    Node() {
        val = 0;
        neighbors = vector<Node*>();
    }
    Node(int _val) {
        val = _val;
        neighbors = vector<Node*>();
    }
    Node(int _val, vector<Node*> _neighbors) {
        val = _val;
        neighbors = _neighbors;
    }
};
*/

class Solution {
public:
    Node* clonere(Node* node, unordered_map<Node*, Node*>& yo){
        if(node == nullptr){
            return nullptr;
        }
        if(yo.count(node)){
            return yo[node];
        }
        Node* cop = new Node(node->val);
        yo[node] = cop;
        for (auto it : node -> neighbors){
            cop -> neighbors.push_back(clonere(it, yo));
        }
        return cop;
    }

    Node* cloneGraph(Node* node) {
        unordered_map<Node*, Node*> yo;
        return clonere(node, yo);
    }
};

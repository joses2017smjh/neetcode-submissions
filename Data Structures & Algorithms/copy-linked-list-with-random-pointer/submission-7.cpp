/*
// Definition for a Node.
class Node {
public:
    int val;
    Node* next;
    Node* random;
    
    Node(int _val) {
        val = _val;
        next = NULL;
        random = NULL;
    }
};
*/

class Solution {
public:
    Node* copyRandomList(Node* head) {
        unordered_map<Node*, Node*>hashh;
        hashh[nullptr] = nullptr;

        Node* cur = head;
        while (cur != nullptr){
            Node* copy = new Node(cur -> val);
            hashh[cur] = copy;
            cur = cur->next;
        }
        cur = head;
        while(cur != nullptr){
            Node* ran = hashh[cur];
            ran->next = hashh[cur->next];
            ran->random = hashh[cur->random];
            cur = cur->next;
        }
        return hashh[head];
    }
};

#key value pair in the AVL Tree
class AVLNode:
    def __init__(node,key,record):
        node.key = key
        node.record = record
        node.left = None
        node.right = None
        node.height = 1

class AVLTree:
    def __init__(tree):
        tree.root = None
    #insert add a new key
    def add(tree, key, record):
        tree.root = tree.insert(tree.root, key, record)
    #deletes a node
    def remove(tree, key):
        tree.root = tree.delete(tree.root, key)
    #returns height of a node
    def height(tree, node):
        if node is None:
            return 0
        return node.height
        #updates height
    def update_height(tree, node):
        #height formula
        if node:
            node.height = max(tree.height(node.left), 
                              tree.height(node.right)) + 1
       #Balance factor: measures whether a node is balanced     
    def balance(tree, node):
        if node is None:
            return 0
        
        return tree.height(node.left) - tree.height(node.right)
    #left rotate
    def rotate_left(tree,node):
        right_child = node.right

        if right_child is None:
            return node
        left_subtree = right_child.left
        node.right = left_subtree
        right_child.left = node
        tree.update_height(node)
        tree.update_height(right_child)
        

        return right_child
        #right rotate
    def rotate_right(tree, node):

        left_child = node.left

        if left_child is None:
            return node
        right_subtree = left_child.right

        node.left = right_subtree
        left_child.right = node

        tree.update_height(node)
        tree.update_height(left_child)

        return left_child
    #finds the correct position
    def insert(tree, node, key, record):
        #Empty position found
        if node is None:
            return AVLNode(key,record)
        #if key is smaller go left of subtree
        if key < node.key:
            node.left = tree.insert(node.left, key, record)
            #if key is larger go right of subtree
        elif key > node.key:
            node.right = tree.insert(node.right, key, record)
            #if key already exists update its record
        else:
            node.record = record
            return node
        #updates height after inserting into a subtree
        tree.update_height(node)
        #calculates balance factor
        balance = tree.balance(node)
        #Rotations of subtrees
        #left child is balanced or left heavy
        if balance > 1 and key < node.left.key:
            return tree.rotate_right(node)
        #left heavy left child is right heavy
        if balance > 1 and key > node.left.key:
            node.left = tree.rotate_left(node.left)
            return tree.rotate_right(node)
        #right heavy right child is balnced or right heavy
        if balance < -1 and key > node.right.key:
            return tree.rotate_left(node)
        #right heavy right child is left heavy
        if balance < -1 and key < node.right.key:
            node.right = tree.rotate_right (node.right)
            return tree.rotate_left(node)
        return node
    # Finds a node using its key
    def search(tree, node, key):
        # key is not found
        if node is None:
            return None
        #key matches current node
        if key == node.key:
                return node
        #smaller key: searches for left subtree
        elif key < node.key:
            return tree.search(node.left , key)
        #larger key: search right subtree
        else:
            return tree.search(node.right, key)
    #removes a node and restores AVl balance
    def delete(tree, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = tree.delete(node.left, key)
        elif key > node.key:
            node.right = tree.delete(node.right, key)

        else:
            #replace it with right child
            if node.left is None:
                return node.right
            #replace it with its left child
            elif node.right is None:
                return node.left
            #Node has two children
            else:
                #find the successor
                #smallest node in the right subtree
                successor = node.right
                while successor.left is not None:
                    successor = successor.left
                node.key = successor.key
                node.record = successor.record

                node.right = tree.delete(node.right, successor.key)
        tree.update_height(node)
        balance = tree.balance(node)
        #searches for left heavy and right heavy
        if balance > 1 and tree.balance(node.left) >=0:
            return tree.rotate_right(node)
        if balance > 1 and tree.balance(node.left) < 0:
            node.left = tree.rotate_left(node.left)
            return tree.rotate_right(node)
        if balance < -1 and tree.balance(node.right) <= 0:
                return  tree.rotate_left(node)
        if balance < -1 and tree.balance(node.right) > 0:
            node.right= tree.rotate_right(node.right)
            return tree.rotate_left(node)
       
        return node
        
        
    

     
        

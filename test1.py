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
    #insert method
    def add(tree, key, record):
        tree.root = tree.insert(tree.root, key, record)

    def remove(tree, key):
        tree.root = tree.delete(tree.root, key)

    def height(tree, node):
        if node is None:
            return 0
        return node.height
        
    def update_height(tree, node):
        if node:
            node.height = max(tree.height(node.left), 
                              tree.height(node.right)) + 1
            
    def balance(tree, node):
        if node is None:
            return 0
        
        return tree.height(node.left) - tree.height(node.right)
    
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
    
    def insert(tree, node, key, record):
        if node is None:
            return AVLNode(key,record)
        if key < node.key:
            node.left = tree.insert(node.left, key, record)
        elif key > node.key:
            node.right = tree.insert(node.right, key, record)
        else:
            node.record = record
            return node
        
        tree.update_height(node)
        balance = tree.balance(node)
        if balance > 1 and key < node.left.key:
            return tree.rotate_right(node)
        if balance > 1 and key > node.left.key:
            node.left = tree.rotate_left(node.left)
            return tree.rotate_right(node)
        if balance < -1 and key > node.right.key:
            return tree.rotate_left(node)
        if balance < -1 and key < node.right.key:
            node.right = tree.rotate_right (node.right)
            return tree.rotate_left(node)
        return node

    def search(tree, node, key):
        if node is None:
            return None

        if key == node.key:
                return node
        elif key < node.key:
            return tree.search(node.left , key)
        else:
            return tree.search(node.right, key)

    def delete(tree, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = tree.delete(node.left, key)
        elif key > node.key:
            node.right = tree.delete(node.right, key)

        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                successor = node.right
                while successor.left is not None:
                    successor = successor.left
                node.key = successor.key
                node.record = successor.record

                node.right = tree.delete(node.right, successor.key)
        tree.update_height(node)
        balance = tree.balance(node)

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
        
        
    

     
        

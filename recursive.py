
class Tree_Node:
    def __init__(self, x):
        self.Data = x
        self.lchild = None
        self.rchild = None


def pre(root):
    if root is None:
        return
    print(root.Data)
    pre(root.lchild)
    pre(root.rchild)

def ino(root):
    if root is None:
        return
    ino(root.lchild)
    print(root.Data)
    ino(root.rchild)

def post(root):
    if root is None:
        return
    post(root.lchild)
    post(root.rchild)
    print(root.Data)


def count(root):
    if root is None:
        return 0
    return 1 + count(root.lchild) + count(root.rchild)

def count_leaves(root):
    if root is None:
        return 0
    if root.lchild is None and root.rchild is None:
        return 1
    return count_leaves(root.lchild) + count_leaves(root.rchild)

def count_deg1(root):
    if root is None:
        return 0
    if (root.lchild and not root.rchild) or (root.rchild and not root.lchild):
        return 1 + count_deg1(root.lchild) + count_deg1(root.rchild)
    return count_deg1(root.lchild) + count_deg1(root.rchild)

def count_deg2(root):
    if root is None:
        return 0
    if root.lchild and root.rchild:
        return 1 + count_deg2(root.lchild) + count_deg2(root.rchild)
    return count_deg2(root.lchild) + count_deg2(root.rchild)


def sum_Tree(root):
    if root is None:
        return 0
    return root.Data + sum_Tree(root.lchild) + sum_Tree(root.rchild)

def max_T(root):
    if root is None:
        return float("-inf")
    return max(max_T(root.lchild), max_T(root.rchild), root.Data)

def min_T(root):
    if root is None:
        return float("inf")
    return min(min_T(root.lchild), min_T(root.rchild), root.Data)

def search(root, t):
    if root is None:
        return False
    if root.Data == t:
        return True
    return search(root.lchild, t) or search(root.rchild, t)

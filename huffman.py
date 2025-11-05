import heapq

string = str(input("Input string to be encoded: "))

freqs ={}

for c in string:
    if c in freqs:
        freqs[c] +=1 
    else:
        freqs[c] = 1

print(freqs)

class Node:

    def __init__(self, char= None, freq=0):
        self.char = char
        self.freq = freq
        self.right = None
        self.left = None

    def __lt__(self,other):
        return self.freq < other.freq


def build_huffman_tree(freqs):
    heap = []

    #1. push the nodes in min heap
    for fr, char in freqs.items():
        heapq.heappush(heap,Node(char,fr))

    #2. Pop node while heap is not empty and create tree
    while len(heap)>1 :

        #2.1 select left and right with smalles frequencies
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        #2.2 merge them and push back into the heap
        merged = Node(freq=(left.freq+right.freq))
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    #3. return root
    return heap[0]

def generate_codes(root):
    
    codes ={}

    def dfs(node,path):

        if not node:
            return 
        
        # stop at leaf node
        if node.char is not None:
            codes[node.char] = path

        dfs(node.left, path+"0")
        dfs(node.right, path+"1")

    dfs(root, "")

    return codes

root = build_huffman_tree(freqs)
codes = generate_codes(root)

print("\nCodes generated from the constructed Huffman Tree: ")
print(codes)


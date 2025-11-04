print("N-Queen")

n = int(input("Enter matrix size: "))
mat = [[0 for _ in range(n)] for _ in range(n)]

def display_mat(matrix):
    for row in matrix:
        print(" ".join("Q" if x ==1 else "." for x in row)) 

def is_safe(mat,r,c): 
    
    # check in the same column above:
    for i in range(r):
        if (mat[i][c] == 1):
            return False
    # check left diagonal
    i,j = r,c 
    while (i>=0 and j>=0):
        if mat[i][j] == 1:
            return False

        i -=1 
        j -=1

    i,j = r,c
    while (i>=0 and j<n):
        if mat[i][j] == 1:
            return False
        i -=1
        j += 1

    return True

def n_queen(mat,r):
   
    print("---------------------")
    display_mat(mat)

    n = len(mat[0])

    if r>= n:
        return True
       
    for i in range(n):
        if is_safe(mat,r,i):
            mat[r][i] = 1
            if (n_queen(mat,r+1)):
                return True

            mat[r][i] = 0

    return False

        
            

n_queen(mat,0)
#display_mat(mat)

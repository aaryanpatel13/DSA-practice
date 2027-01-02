"""
The n-queens puzzle is the problem of placing 'n' queens on an 'n x n' chessboard such that:
-- no two queens attack each other.

Given an integer n, return all distinct solutions to the n-queens puzzle. You may return the answer in any order.
Each solution contains a distinct board configuration of the n-queens' placement, where 'Q' and '.' both indicate a queen and an empty space, respectively.

Input: n = 4
Output: [ [".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."] ]

Explanation: There exist two distinct solutions to the 4-queens puzzle as shown above

"""

#                                               Approach 1: Row- Wise queen placement



def isSafe(board,row,col,n):                # --> THis function will check if placing queen in that place is safe or not
    # Check for same column in different(previous) rows
    
    
    # Vertical check ⬆️
    for i in range(row):
        if board[i][col] == "Q":
            return False
        
    # Upper left diagonal ↖️
    row_ = row
    col_ = col
    while row_ >= 0 and col_ >= 0:
        if board[row_][col_] == "Q":
            return False
        row_ -= 1
        col_ -= 1
        
    # Upper right diagonal
    row_ = row
    col_ = col 
    while row_ >= 0 and col_ < n :
        if board[row_][col_] == "Q":
            return False
        row_ -= 1
        col_ += 1
        
    return True


def NQueens(n):
    board = ["." * n for _ in range(n)]
    ans = []
    
    def solve(row,col):
        
        if row == n:
            ans.append(board[:])
            return
        
        
        for col in range(n):
            if isSafe(board,row,col,n):
                board[row] = board[row][:col] + "Q" + board[row][col+1:]
                solve(row+1,col)    # backtracking
                board[row] = board[row][:col] + "." + board[row][col+1:]
    solve(0,0)
    return ans
            
            
# Test case

n = 6
print(NQueens(n))





#                                               Approach 2: Column- Wise queen placement

def isSafe(board,row,col,n):                # --> THis function will check if placing queen in that place is safe or not
    # Check for different(previous) column in same rows
    
    
    # Horizontal check ⬅
    for i in range(col):
        if board[row][i] == "Q":
            return False
        
    # Upper left diagonal ↖
    row_ = row
    col_ = col
    while row_ >= 0 and col_ >= 0:
        if board[row_][col_] == "Q":
            return False
        row_ -= 1
        col_ -= 1
        
    # lower left diagonal ↙
    row_ = row
    col_ = col 
    while row_ < n and col_ >= 0 :
        if board[row_][col_] == "Q":
            return False
        row_ += 1
        col_ -= 1
        
    return True


def NQueens(n):
    board = ["." * n for _ in range(n)]
    ans = []
    
    def solve(row,col):
        
        if col == n:
            ans.append(board[:])
            return
        
        
        for row in range(n):
            if isSafe(board,row,col,n):
                board[row] = board[row][:col] + "Q" + board[row][col+1:]
                solve(row,col+1)    # backtracking
                board[row] = board[row][:col] + "." + board[row][col+1:]
    solve(0,0)
    return ans
            
            
# Test case

n = 4
print(NQueens(n))
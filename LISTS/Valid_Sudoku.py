# Determine if a 9 x 9 Sudoku board is valid. Only the filled cells need to be validated according to the following rules:

# Each row must contain the digits 1-9 without repetition.
# Each column must contain the digits 1-9 without repetition.
# Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without repetition.

board = [["5", "3", ".", ".", "7", ".", ".", ".", "."], ["6", ".", ".", "1", "9", "5", ".", ".", "."], [".", "9", "8", ".", ".", ".", ".", "6", "."], ["8", ".", ".", ".", "6", ".", ".", ".", "3"], ["4", ".", ".", "8", ".", "3", ".", ".", "1"], ["7", ".", ".", ".", "2", ".", ".", ".", "6"], [".", "6", ".", ".", ".", ".", "2", "8", "."], [".", ".", ".", "4", "1", "9", ".", ".", "5"], [".", ".", ".", ".", "8", ".", ".", "7", "9"]]
rows=[set() for _ in range(9)]
cols=[set() for _ in range(9)]
box=[set() for _ in range(9)]
for row in range(9):
    for col in range(9):
        if board[row][col]==".":
            continue
        if board[row][col] in rows[row]:
            print(False)
            break
        else:
            rows[row].add(board[row][col])
for row in range(9):
    for col in range(9):
        if board[row][col] in cols[col]:
            print(False)
            break
        else:
            cols[col].add(board[row][col])
for row in range(9):
    for col in range(9):
       box_index = (row // 3) * 3 + (col // 3)
       if board[row][col] in box[box_index]:
           print(False)
           break
       else:
        box[box_index].add(board[row][col])
print(True)
    


        
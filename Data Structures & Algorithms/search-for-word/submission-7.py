class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board:
            return ""
        is_word = False
        rows = len(board)
        cols = len(board[0])

        def backtrack(row,col):
            nonlocal is_word

            cword = "".join(path)
            # if len(cword) > len(word):
            #     return
            if cword == word:
                is_word = True
                return

            for i in [-1, 1]:
                set_boxes = set(boxes)
                
                if 0 <= row + i < rows and (row+i, col) not in set_boxes and len(path) < len(word) and board[row+i][col] == word[len(path)]:  # if this index is availlable
                    path.append(board[row+i][col])
                    boxes.append((row+i, col))
                    
                    backtrack(row+i, col)
                    
                    path.pop()
                    boxes.remove((row+i, col))
                
                if 0 <= col + i < cols and (row, col+i) not in set_boxes and len(path) < len(word) and board[row][col+i] == word[len(path)]:
                    path.append(board[row][col+i])
                    boxes.append((row, col+i))

                    backtrack(row, col+i)
                    
                    path.pop()
                    boxes.remove((row, col+i))
        
        for i in range(rows):
            for j in range(cols):
                f_letter = board[i][j]
                idx_letter = (i,j)
                if f_letter == word[0]:
                    path = [f_letter]
                    boxes = [idx_letter]
                    backtrack(i,j)
                    if is_word:
                        return is_word
                    

        return is_word


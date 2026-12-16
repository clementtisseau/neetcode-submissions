class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        # On peut faire bien plus simple : 
        # remplacer path par k, on utilise path que pour sa longueur, puisqu'on appelle backtrack que si c'est un prefixe valide
        # les 2 blocs if sont identiques, remplacer par un for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        
        
        rows = len(board)
        cols = len(board[0])

        def backtrack(row,col):
           
            if len(path) == len(word):
                return True

            for i in [-1, 1]:
                set_boxes = set(boxes)
                
                if 0 <= row+i < rows and (row+i, col) not in set_boxes and board[row+i][col] == word[len(path)]:  

                    path.append(board[row+i][col])
                    boxes.append((row+i, col))
                    
                    if backtrack(row+i, col):
                        return True
                    
                    path.pop()
                    boxes.remove((row+i, col))
                
                if 0 <= col+i < cols and (row, col+i) not in set_boxes and board[row][col+i] == word[len(path)]:
                    path.append(board[row][col+i])
                    boxes.append((row, col+i))

                    if backtrack(row, col+i):
                        return True
                    
                    path.pop()
                    boxes.remove((row, col+i))
            
            return False
        
        for i in range(rows):
            for j in range(cols):
                f_letter = board[i][j]
                idx_letter = (i,j)
                if f_letter == word[0]:
                    path = [f_letter]
                    boxes = [idx_letter]
                    if backtrack(i,j):
                        return True

        return False


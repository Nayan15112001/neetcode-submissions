class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        m = len(board)
        n = len(board[0])
#rows
        for i in range(m):
            hmap = {}
            for j in range(n):
                if board[i][j] in hmap:
                    print(f'found duplicate in same row no:{i}')
                    return False
                elif board[i][j]!= '.':
                    hmap[board[i][j]] = 1
#cols        
        for i in range(m):
            hmap = {}
            for j in range(n):
                if board[j][i] in hmap:
                    print(f'found duplicate in same col no:{i}')
                    return False
                elif board[j][i]!= '.':
                    hmap[board[j][i]] = 1
#subbox
        for i in range(0,m,3):
            for j in range(0,n,3):
                hmap = {}
                # print(hmap)
                print('start new subbox')
                print(j)
                for k in range(i,i+3):
                    for l in range(j,j+3):
                        print(k,l)
                        if board[k][l] in hmap:
                            print(f'found duplicate in same subbox {i}{j}')
                            return False
                        elif board[k][l]!= '.':
                            hmap[board[k][l]] = 1
                        # print(hmap)

        return True
                        


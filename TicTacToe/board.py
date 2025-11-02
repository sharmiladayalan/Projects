from common_enum.symbol import Symbol
from position import Position
class Board:
    def __init__(self,row:int,col:int):
        self.row=row
        self.col=col
        self.grid=[[Symbol.EMPTY for j in range(col)] for i in range(row)]

    def is_move_valid(self,pos:Position) -> bool:
        if 0 <= pos.row  < self.row and 0 <= pos.col  < self.col and self.grid[pos.row][pos.col]==Symbol.EMPTY:
            return True
        return False

    def make_move(self,pos:Position,symbol:Symbol):
        self.grid[pos.row][pos.col]=symbol

    # 00 01 02
    # 10 11 12
    # 20 21 22

    def check_game_state(self,context,current_player):
        # to check row
        for row in self.grid:
            if self.check_win(row):
                context.next_move(current_player,True)
                return

        # to check column
        for j in range(len(self.grid[0])): #3
            arr = []
            for i in range(len(self.grid)):#3
                arr.append(self.grid[i][j])
            if self.check_win(arr):
                context.next_move(current_player, True)
                return
        # to check diagonal
        arr=[]
        for i in range(len(self.grid)):
            for j in range(len(self.grid[0])):
                if i==j:
                    arr.append(self.grid[i][j])

        if self.check_win(arr):
            context.next_move(current_player, True)
            return

        # to check anti diagonal
        for i in range(len(self.grid)):
            j=len(self.grid)-1-i
            arr.append(self.grid[i][j])

        if self.check_win(arr):
            context.next_move(current_player, True)
            return
        context.next_move(current_player,False)

    def check_win(self,arr):
        if arr[0]==Symbol.EMPTY:
            return False
        a=set(arr)
        if len(a)==1:
            return True
        return False

    def print_board(self):
        for i in range(self.row):
            string=""
            for j in range(self.col):
                symb=self.grid[i][j]
                if symb==Symbol.EMPTY:
                    string+=" . "
                elif symb==Symbol.X:
                    string+=" X "
                elif symb==Symbol.O:
                    string+=" O "

            print(f'{string}\n')




if __name__=="__main__":
    grid=[[2,3,4],[2,4,4],[4,6,4]]
    print(Board(3,3).print_board())




import random
from collections import deque
from django.contrib.admin import display

class MazeGame:
    def __init__(self, rows=10,cols=10):
        self.rows = rows
        self.cols = cols
        self.maze = self.generate_maze()
        self.start = (0,0)
        self.end = (rows-1,cols-1)
        self.player_pos = list(self.start)

    def generate_maze(self):
        maze = [[" " for _ in range(self.cols)] for _ in range(self.rows)]

        for i in range(self.rows):
            for j in range(self.cols):
                if random.random()<0.25:
                    maze[i][j] = "#"

        maze[0][0] = " "
        maze[self.rows-1][self.cols-1] = " "

        return maze

    def display_maze(self, show_solution=False):
        solution_path = set()
        if show_solution:
            solution_path = set(self.bfs())

        print()
        for i in range(self.rows):
            row = "|"
            for j in range(self.cols):
                if [i,j] == self.player_pos:
                    row+="P "
                elif (i,j) == self.end:
                    row+="E "
                elif self.maze[i][j] == "#":
                    row+="# "
                elif (i,j) in solution_path:
                    row+=". "
                else:
                    row+="  "
            row += "|"
            print(row)
        print()
        print("P = Player, E = End, # = Wall, . = Solution Path")

    def bfs(self):
        queue = deque([(self.start, [self.start])])
        visited = {self.start}
        direction = [(0,1),(1,0),(0,-1),(-1,0)]

        while queue:
            (row, col), path = queue.popleft()

            if(row,col) == self.end:
                return path

            for dr,dc in direction:
                new_row,new_col = row+dr, col+dc

                if (0<=new_row<self.rows and
                    0<=new_col<self.cols and
                    (new_row,new_col) not in visited and
                    self.maze[new_row][new_col] !="#"):
                    visited.add((new_row,new_col))
                    queue.append(((new_row,new_col), path+[(new_row,new_col)]))

        return []

    def move_player(self,direction):
        moves = {"w":(-1,0),"s":(1,0),"a":(0,-1),"d":(0,1)}

        if direction not in moves:
            return False

        dr,dc = moves[direction]
        new_row = self.player_pos[0]+dr
        new_col = self.player_pos[1]+dc

        if(0<=new_row<self.rows and
            0<=new_col<self.cols and
            self.maze[new_row][new_col]!="#"):
            self.player_pos = [new_row,new_col]
            return True
        return False

    def is_won(self):
        return tuple(self.player_pos)==self.end

    def play(self):
        print("\n🎮Welcome to maze game")
        print("\nControls: w-->Up, d-->Right, s-->Down, a-->Left")
        print("Commands: 'hint' for Solution, 'quit' to exit the game.")

        path = self.bfs()
        if not path:
            print("No solution...")
            return

        moves = 0

        while not self.is_won():
            self.display_maze()
            print(f"\nMoves: {moves} | Optimal: {len(path)-1}")

            action = input(f"\nYour move: ").lower().strip()

            if action == "quit":
                print("\nThanks for playing the game.")
                break
            elif action == "hint":
                self.display_maze(show_solution=True)
                input("\nPress Enter to continue...")
            elif action in ["w","s","d","a"]:
                if self.move_player(action):
                    moves+=1
                else:
                    print("\nCan't move there...")
            else:
                print("Invalid input!")

        if self.is_won():
            self.display_maze()
            print(f"\n🎉Congratulation, you've won the maze game in {moves}.")
            print(f"\nOptimal moves:{len(path)-1}\n")


if __name__=="__main__":
    while True:
        game = MazeGame(rows=8,cols=8)
        game.play()

        choice = input("Want to play the game again?(y/n): ").lower()
        if choice != "y":
            print("\nThanks for playing the game.")
            break
file_path = 'input.txt'

class RollGrid():
    COL_COUNT = 139
    ROW_COUNT = 139
    ROLL_ITEM = '@'
    EMPTY_ITEM = '.'

    grid = []

    def __init__(self, lines):
        self.grid = lines
    
    def is_valid(self, row, column):
        return 0 <= row < self.ROW_COUNT and 0 <= column < self.COL_COUNT
    
    def get_surrounding_cells(self, row, column, radius):
        cells = []
        surrounding = range(-radius , radius + 1)
        for i in surrounding:
            for j in surrounding:
                if self.is_valid(row + i, column + j) and (i != 0 or j != 0):
                    cells.append((row + i, column + j))
        return [self.grid[r][c] for (r, c) in cells]

    def is_roll(self, row, column):
        return self.is_valid(row, column) and self.grid[row][column] == self.ROLL_ITEM

    def is_accessible(self, row, column, radius = 1, max_count = 4):
        if not self.is_roll(row, column):
            return False
        cells = self.get_surrounding_cells(row, column, radius)
        return cells.count(self.ROLL_ITEM) < max_count

    def rolls_accessible(self):
        rolls_accessibles = []

        for row in range(0, self.ROW_COUNT):
            for col in range(0, self.COL_COUNT):
                if self.is_accessible(row, col):
                    rolls_accessibles.append((row, col))
        return rolls_accessibles

    def remove_accessible(self):
        count = 0
        loop_again = True
        while loop_again:
            rolls = self.rolls_accessible()
            news = len(rolls)
            print(news)
            count += news
            for (r, c) in rolls:
                self.grid[r][c] = self.EMPTY_ITEM
            loop_again = news > 0
        return count


with open(file_path, 'r') as file:
    lines = [list(line.strip()) for line in file]
    grid = RollGrid(lines)
    print(grid.remove_accessible())

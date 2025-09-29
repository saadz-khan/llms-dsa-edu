class Spreadsheet(object):


    def __init__(self, rows):
        self.grid = [[0] * 26 for _ in range(rows)]
        


    def setCell(self, cell, value):
        row_idx, col_idx = self.parse_cell(cell)
        self.grid[row_idx][col_idx] = value
        


    def resetCell(self, cell):
        row_idx, col_idx = self.parse_cell(cell)
        self.grid[row_idx][col_idx] = 0
        


    def getValue(self, formula):
        expr = formula[1:]
        x_part, y_part = expr.split('+')
        x_val = self.evaluate_part(x_part)
        y_val = self.evaluate_part(y_part)
        return x_val + y_val
    
    def parse_cell(self, cell):
        col_letter = cell[0]
        row_str = cell[1:]
        row_num = int(row_str)
        row_idx = row_num - 1
        col_idx = ord(col_letter) - ord('A')
        return row_idx, col_idx
    
    def evaluate_part(self, part):
        if part[0].isalpha():
            row_idx, col_idx = self.parse_cell(part)
            return self.grid[row_idx][col_idx]
        else:
            return int(part)

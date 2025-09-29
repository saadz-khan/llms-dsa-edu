class Spreadsheet(object):
    def __init__(self, rows):
        """
        :type rows: int
        """
        self.rows = rows
        self.cols = 26
        self.cells = {}


    def setCell(self, cell, value):
        """
        :type cell: str
        :type value: int
        :rtype: None
        """
        col = ord(cell[0]) - ord('A')
        row = int(cell[1:]) - 1
        self.cells[(col, row)] = value


    def resetCell(self, cell):
        """
        :type cell: str
        :rtype: None
        """
        col = ord(cell[0]) - ord('A')
        row = int(cell[1:]) - 1
        if (col, row) in self.cells:
            del self.cells[(col, row)]


    def getValue(self, formula):
        """
        :type formula: str
        :rtype: int
        """
        formula = formula[1:]  # Remove '='
        x, y = formula.split('+')
        x = x.strip()
        y = y.strip()


        def parse_value(val):
            if val.isdigit():
                return int(val)
            else:
                col = ord(val[0]) - ord('A')
                row = int(val[1:]) - 1
                return self.cells.get((col, row), 0)


        return parse_value(x) + parse_value(y)
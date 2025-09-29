class Spreadsheet(object):
    def __init__(self, rows):
        """
        Initializes the spreadsheet with the given number of rows and 26 columns ('A' to 'Z').
        """
        self.rows = rows
        self.cols = 26  # 'A' to 'Z'
        # Dictionary to store non-zero cell values only
        self.data = {}

    def setCell(self, cell, value):
        """
        Sets the given cell to the specified value.
        """
        self.data[cell] = value

    def resetCell(self, cell):
        """
        Resets the given cell to 0 by removing it from the dictionary.
        """
        if cell in self.data:
            del self.data[cell]

    def getValue(self, formula):
        """
        Evaluates a formula of the form "=X+Y", where X and Y are either integers or cell references.
        """
        if not formula.startswith("="):
            return 0

        # Strip '=' and split the expression into two operands
        expr = formula[1:]  # Remove '='
        left, right = expr.split('+')

        return self._parseValue(left) + self._parseValue(right)

    def _parseValue(self, token):
        """
        Parses a token that is either a cell reference (e.g., A1) or an integer.
        """
        if token[0].isalpha():
            # It's a cell reference like 'A1', 'B10', etc.
            return self.data.get(token, 0)
        else:
            # It's a plain integer
            return int(token)

class Spreadsheet:
    def __init__(self, rows):
        """
        Initialize a spreadsheet with 26 columns (A to Z) and the specified number of rows.
        :type rows: int
        """
        self.rows = rows
        self.cells = {}  # Using a dictionary to store non-zero cell values
    
    def setCell(self, cell, value):
        """
        Sets the value of the specified cell.
        :type cell: str
        :type value: int
        :rtype: None
        """
        self.cells[cell] = value
    
    def resetCell(self, cell):
        """
        Resets the specified cell to 0.
        :type cell: str
        :rtype: None
        """
        if cell in self.cells:
            del self.cells[cell]  # Remove the cell from dictionary to save space
    
    def getValue(self, formula):
        """
        Evaluates a formula of the form "=X+Y" and returns the computed sum.
        :type formula: str
        :rtype: int
        """
        # Check if it's a formula (starts with =)
        if formula.startswith('='):
            # Extract the operands from the formula (format: "=X+Y")
            expression = formula[1:]  # Remove the = sign
            operands = expression.split('+')
            
            total = 0
            for operand in operands:
                # Check if the operand is a cell reference or a number
                if operand.isdigit():
                    total += int(operand)
                else:
                    # It's a cell reference, get its value (default is 0)
                    total += self.cells.get(operand, 0)
            
            return total
        
        return 0  # Default return if not a formula
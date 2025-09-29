class Solution(object):
    def beautifulNumbers(self, l, r):
        """
        :type l: int
        :type r: int
        :rtype: int
        """
        # Function to check if a number is beautiful
        def is_beautiful(num):
            # All single digits are beautiful
            if num < 10:
                return True
                
            # Convert to string for easier digit manipulation
            num_str = str(num)
            
            # Check if the number contains any zeros
            if '0' in num_str:
                return True  # Numbers with zeros are beautiful (0%anything=0)
            
            # Calculate sum and product of digits
            digit_sum = 0
            digit_product = 1
            
            for digit in num_str:
                d = int(digit)
                digit_sum += d
                digit_product *= d
            
            # A number is beautiful if product is divisible by sum
            return digit_product % digit_sum == 0
        
        # Process the range in small chunks to avoid memory issues
        chunk_size = 10000
        beautiful_count = 0
        
        # Process in chunks
        for chunk_start in range(l, r + 1, chunk_size):
            chunk_end = min(chunk_start + chunk_size - 1, r)
            
            for num in range(chunk_start, chunk_end + 1):
                if is_beautiful(num):
                    beautiful_count += 1
        
        return beautiful_count
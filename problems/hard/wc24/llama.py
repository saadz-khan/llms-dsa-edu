class Solution(object):
    def permute(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[int]
        """
        import math

        # Calculate the total number of alternating permutations
        total_permutations = math.factorial(n) // (2 ** (n // 2))

        # If k is out of range, return an empty list
        if k > total_permutations:
            return []

        # Initialize the result list
        result = []

        # Initialize the available numbers
        available_numbers = list(range(1, n + 1))

        # Recursive function to generate alternating permutations
        def generate_permutations(current_permutation, remaining_numbers):
            # If the current permutation is complete
            if not remaining_numbers:
                result.append(current_permutation[:])
                return

            # Get the next available number (either odd or even)
            next_number = remaining_numbers[0] if len(current_permutation) % 2 == 0 else remaining_numbers[-1]

            # Recursively generate permutations with the next number
            new_remaining_numbers = remaining_numbers[1:] if len(current_permutation) % 2 == 0 else remaining_numbers[:-1]
            generate_permutations(current_permutation + [next_number], new_remaining_numbers)

        # Start generating permutations
        generate_permutations([], available_numbers)

        # Sort the permutations lexicographically
        result.sort()

        # Return the k-th permutation, or an empty list if it doesn't exist
        return result[k - 1] if k <= len(result) else []

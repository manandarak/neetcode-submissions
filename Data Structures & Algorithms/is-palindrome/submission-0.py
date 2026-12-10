class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Convert string to lowercase and filter only alphanumeric characters
        filtered_string = [char.lower() for char in s if char.isalnum()]
        
        # Compare the filtered string with its reverse
        return filtered_string == filtered_string[::-1]


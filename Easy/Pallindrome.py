class Solution:
    def isPalindrome(self, x: int) -> bool:
      if x < 0:
        return False
      else: 
        rev = 0
        a= x
        while x > 0:
            b = x%10
            rev = rev * 10 + b
            x = x // 10
        
        if rev < -(2**31) or rev > 2**31 - 1:
            return False
        
        if a == rev:
            return True
        else:
            return False   

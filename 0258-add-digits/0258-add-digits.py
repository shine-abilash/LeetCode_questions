class Solution:
    def addDigits(self, num: int) -> int:
        while num>9:
            s=num%10
            num=num//10
            num+=s
        return num
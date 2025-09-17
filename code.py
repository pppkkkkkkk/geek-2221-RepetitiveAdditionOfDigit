class Solution:
    def singleDigit(self, n):
    	#code here 
    	
    	strN = str(n)
    	sum = n
    	while len(strN)> 1:
    	    sum = 0
            for num in strN:
    	        sum += int(num)
    	    strN = str(sum)
    	return sum
    	   
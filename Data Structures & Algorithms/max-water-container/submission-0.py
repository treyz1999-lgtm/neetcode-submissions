class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = float('-inf') 

        #start on opposite ends
        left, right = 0, len(heights)-1

        #while left < right run the loop
        while left < right: 
            area = min(heights[left], heights[right])*(right-left)
            res = max(res, area)

            #move left by default, move right when heights[left] > heights[right]
            if heights[left] > heights[right]:
                right -= 1
            else:
                left +=1
        
        return res



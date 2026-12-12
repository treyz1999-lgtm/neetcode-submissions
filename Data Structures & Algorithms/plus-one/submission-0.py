class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        #we will start at the end and work backwards
        for i in range(len(digits) -1, -1, -1):
            #if the Ith digit is not 9, then we can add 1 and return because there is no carry over
            if digits[i] < 9:
                digits[i] += 1
                return digits
            #otherwise we set it to 0 and we carry the one via the above conidtional
            digits[i] = 0

        #if we make to the index 0 with a carry then we know to add a digit
        return[1] + digits
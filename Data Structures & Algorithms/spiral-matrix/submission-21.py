class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        xo, yo = 0, 0
        xu, yu = len(matrix)-1, len(matrix[0])-1
        res = []
        while xo <= xu and yo <= yu:

            for x in range(yo, yu + 1):
                res.append(matrix[xo][x])
            xo += 1

            for y in range(xo, xu + 1):
                 res.append(matrix[y][yu])
            yu -=1

            if xo > xu or yo > yu:
                break

            for x in range(yu, yo -1, -1):
                 res.append(matrix[xu][x])
            xu -=1

            for y in range(xu, xo-1, -1):   
                res.append(matrix[y][yo])
            yo +=1
            
            

        
        return res
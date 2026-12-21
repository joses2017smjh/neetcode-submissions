class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        check = set()
        for ci in triplets:
            if ci[0] > target[0] or ci[1] > target[1] or ci[2] > target[2]:
                continue
            for i in range(len(ci)):
                if ci[i] == target[i]:
                    check.add(i)
            if len(check) == 3:
                return True
        return False
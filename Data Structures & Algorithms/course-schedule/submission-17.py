class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        hashp = {i:[] for i in range(numCourses)}
        for cor, pre in prerequisites:
            hashp[cor].append(pre)
        
        visited = set()
        def dfs(course):
            if course in visited:
                return False
            if hashp[course] == []:
                return True
            visited.add(course)
            for pre in hashp[course]:
                if not dfs(pre):
                    return False
            visited.remove(course)
            hashp[course] = []
            return True


        for i, pre in hashp.items():
            if not dfs(i):
                return False
        return True
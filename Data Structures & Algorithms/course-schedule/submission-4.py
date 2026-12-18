class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prerequisites_list = defaultdict(list)
        courses = []
        visited = set()
        
        for course, prerequisite in prerequisites:
            prerequisites_list[course].append(prerequisite)
        
        def dfs(course):
                if len(prerequisites_list[course]) == 0:
                    return True
                
                if course in visited:
                    return False
                
                visited.add(course)
                for next_course in prerequisites_list[course]:
                    valid = dfs(next_course)
                    if valid == False:
                        break
                visited.remove(course)
                
                prerequisites_list[course] = []
                
                return valid  
        
        for i in range(numCourses):
            if dfs(i) == False:
                return False

        return True

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #make adj lsit, prereq to course
        adj = defaultdict(list)
        for course, prereq in prerequisites:
            adj[prereq].append(course)
        
        #run a post order dfs to build top order
        schedule = []
        visited = set()
        def dfs(course, pathSet):
            #cyclic dependancies, return erro
            if course in pathSet:
               return False
            #already added it to the schedule
            if course in visited:
               return True

            #add course to path, visit all of the course's dependacis
            pathSet.add(course)
            for postReq in adj[course]:
                if not dfs(postReq, pathSet): 
                   return False

            #add course to schedule, remvoe from path set, mark as visted
            schedule.append(course)
            pathSet.remove(course)
            visited.add(course)
            return True

        #dfs every single course as starting point
        for course in range(numCourses):
            if not dfs(course, set()):
               return []
        
        schedule.reverse()
        return schedule
         
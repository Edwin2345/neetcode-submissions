class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #make adj lsit, course to prereq
        adj = defaultdict(list)
        for course, prereq in prerequisites:
            adj[course].append(prereq)
        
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

            #add course to path, visit all of the course's prereqs
            pathSet.add(course)
            for preReq in adj[course]:
                if not dfs(preReq, pathSet): 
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
        
        return schedule
         
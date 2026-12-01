class Solution:
    # topological sort as we want to find a valid order in graph
    # basically a post order dfs with a visited and cycle set
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # build adjacency list, course: prereq
        adj = defaultdict(list)
        for course, prereq in prerequisites:
            adj[course].append(prereq)

        # post order dfs
        visitSet = set()
        schedule = []
        def dfs(course, pathSet):
            # cyclic dependancy
            if course in pathSet:
                return False
            # already visited course and resovled its prereqs
            if course in visitSet:
                return True

            # add to path and visit all the preres of this course
            pathSet.add(course)
            for preReq in adj[course]:
                if not dfs(preReq, pathSet):
                    return False

            # add course to shedule and mark course as visited
            pathSet.remove(course)
            schedule.append(course)
            visitSet.add(course)
            return True

        # dfs every course to build schedule
        for i in range(numCourses):
            if not dfs(i, set()):
                return []

        return schedule

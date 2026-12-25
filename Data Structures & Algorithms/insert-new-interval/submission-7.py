class Solution:
    #intial intervals is sorte in ascendign order
    #insert new interval: append to end and buble down until in right spot by comparing start time
    #hen run merge algorithm
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        #insert new interval, bubble down until in right spot --> O(N)
        intervals.append(newInterval)
        for i in range(len(intervals)-2, -1, -1):
            #swap new interval with current interval if its start time is before current
            if intervals[i+1][0] < intervals[i][0]:
               intervals[i], intervals[i+1] = intervals[i+1], intervals[i] 
            #otherwise, inteval is in correct spot
            else:
               break
         
        #merge overlaping itnervals
        # [1,3] [3,6] [4,5] [9,10]
        mergedIntervals = []
        i = 0
        while i < len(intervals):
            #merge overlappign itnervalss by taking the largest endtime
            startTime, endTime = intervals[i][0], intervals[i][1]
            j = i + 1
            while j < len(intervals) and endTime >= intervals[j][0]:
                endTime = max(endTime, intervals[j][1])
                j += 1

            #add merged itnerval and update i poitner
            mergedIntervals.append([startTime, endTime])
            i = j

        return mergedIntervals 
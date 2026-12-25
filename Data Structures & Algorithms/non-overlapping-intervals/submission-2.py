class Solution:
    #only considered overlaping if afterti sorting by start time, prev_end > cur_start
    #idea: sort by start tiems first, if we detect overlap, we remove the later ending interval (greedy)
    #so basically update end time to be min(endTime1, endTiem2) and icnrment numIntervalRemoved
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        #sort by start times
        intervals.sort(key=lambda x:x[0])

        i = 0
        numIntervalsRemoved = 0
        #compare pairs of consecutive chronologic intervals
        while i < len(intervals):
            _, end1 = intervals[i]
            j = i+1
            while j < len(intervals):
                start2, end2 = intervals[j]
                #if interval overlapping, delte the later ending one 
                #effictvely takign the min of the end times
                if end1 > start2:
                   end1 = min(end1, end2) 
                   numIntervalsRemoved += 1
                   j += 1
                else:
                   break

            #update i to compare next set of intervals
            i = j 

        return numIntervalsRemoved
        
from collections import deque, defaultdict
import bisect

class Router(object):
    def __init__(self, memoryLimit):
        self.memoryLimit = memoryLimit
        self.queue = deque()  # To maintain FIFO order
        self.packet_set = set()  # To detect duplicates
        self.dest_to_timestamps = defaultdict(list)  # For getCount queries

    def addPacket(self, source, destination, timestamp):
        key = (source, destination, timestamp)
        if key in self.packet_set:
            return False

        if len(self.queue) == self.memoryLimit:
            old_source, old_dest, old_time = self.queue.popleft()
            self.packet_set.remove((old_source, old_dest, old_time))
            # Remove old_time from the corresponding destination list
            timestamps = self.dest_to_timestamps[old_dest]
            idx = bisect.bisect_left(timestamps, old_time)
            if idx < len(timestamps) and timestamps[idx] == old_time:
                timestamps.pop(idx)
                if not timestamps:
                    del self.dest_to_timestamps[old_dest]

        self.queue.append((source, destination, timestamp))
        self.packet_set.add(key)
        bisect.insort(self.dest_to_timestamps[destination], timestamp)
        return True

    def forwardPacket(self):
        if not self.queue:
            return []

        source, destination, timestamp = self.queue.popleft()
        self.packet_set.remove((source, destination, timestamp))
        timestamps = self.dest_to_timestamps[destination]
        idx = bisect.bisect_left(timestamps, timestamp)
        if idx < len(timestamps) and timestamps[idx] == timestamp:
            timestamps.pop(idx)
            if not timestamps:
                del self.dest_to_timestamps[destination]
        return [source, destination, timestamp]

    def getCount(self, destination, startTime, endTime):
        if destination not in self.dest_to_timestamps:
            return 0
        timestamps = self.dest_to_timestamps[destination]
        left = bisect.bisect_left(timestamps, startTime)
        right = bisect.bisect_right(timestamps, endTime)
        return right - left

from collections import deque
import bisect

class Router(object):

    def __init__(self, memoryLimit):
        """
        :type memoryLimit: int
        """
        self.memory_limit = memoryLimit
        self.fifo_queue = deque()
        self.packet_set = set()
        self.dest_timestamps = {}
        
    def addPacket(self, source, destination, timestamp):
        """
        :type source: int
        :type destination: int
        :type timestamp: int
        :rtype: bool
        """
        packet_key = (source, destination, timestamp)
        if packet_key in self.packet_set:
            return False
            
        if len(self.fifo_queue) == self.memory_limit:
            old_packet = self.fifo_queue.popleft()
            s_old, d_old, t_old = old_packet
            self.packet_set.remove(old_packet)
            if d_old in self.dest_timestamps:
                lst = self.dest_timestamps[d_old]
                lst.remove(t_old)
                if len(lst) == 0:
                    del self.dest_timestamps[d_old]
        
        self.fifo_queue.append((source, destination, timestamp))
        self.packet_set.add(packet_key)
        if destination in self.dest_timestamps:
            bisect.insort(self.dest_timestamps[destination], timestamp)
        else:
            self.dest_timestamps[destination] = [timestamp]
        return True

    def forwardPacket(self):
        """
        :rtype: List[int]
        """
        if not self.fifo_queue:
            return []
        packet = self.fifo_queue.popleft()
        s, d, t = packet
        self.packet_set.remove(packet)
        if d in self.dest_timestamps:
            lst = self.dest_timestamps[d]
            lst.remove(t)
            if len(lst) == 0:
                del self.dest_timestamps[d]
        return [s, d, t]
        
    def getCount(self, destination, startTime, endTime):
        """
        :type destination: int
        :type startTime: int
        :type endTime: int
        :rtype: int
        """
        if destination not in self.dest_timestamps:
            return 0
        lst = self.dest_timestamps[destination]
        left_index = bisect.bisect_left(lst, startTime)
        right_index = bisect.bisect_right(lst, endTime)
        return right_index - left_index

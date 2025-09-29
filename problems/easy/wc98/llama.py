from collections import deque, defaultdict, OrderedDict

class Router(object):
    def __init__(self, memoryLimit):
        self.memoryLimit = memoryLimit
        self.packet_queue = OrderedDict()
        self.packet_set = set()

    def addPacket(self, source, destination, timestamp):
        if (source, destination, timestamp) in self.packet_set:
            return False
        if len(self.packet_queue) == self.memoryLimit:
            self.remove_oldest_packet()
        self.packet_queue[timestamp] = (source, destination)
        self.packet_set.add((source, destination, timestamp))
        return True

    def forwardPacket(self):
        if not self.packet_queue:
            return []
        timestamp = next(iter(self.packet_queue))
        source, destination = self.packet_queue.pop(timestamp)
        self.packet_set.remove((source, destination, timestamp))
        return [source, destination, timestamp]

    def getCount(self, destination, startTime, endTime):
        count = 0
        for timestamp, (source, dest) in self.packet_queue.items():
            if dest == destination and startTime <= timestamp <= endTime:
                count += 1
        return count

    def remove_oldest_packet(self):
        timestamp = next(iter(self.packet_queue))
        source, destination = self.packet_queue.pop(timestamp)
        self.packet_set.remove((source, destination, timestamp))

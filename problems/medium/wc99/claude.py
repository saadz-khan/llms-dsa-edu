from collections import deque

class Router:
    def __init__(self, memoryLimit):
        """
        Initialize the Router with a fixed memory limit.
        :type memoryLimit: int
        """
        self.memory_limit = memoryLimit
        self.packets = deque()  # Store packets in FIFO order
        self.packet_set = set()  # For duplicate checking
        self.dest_timestamps = {}  # Map destination -> list of timestamps (sorted)
        self.dest_packets = {}  # Map destination -> timestamp -> list of packets
        
    def addPacket(self, source, destination, timestamp):
        """
        Add a packet to the router if it's not a duplicate.
        :type source: int
        :type destination: int
        :type timestamp: int
        :rtype: bool
        """
        packet = (source, destination, timestamp)
        
        # Check for duplicates
        if packet in self.packet_set:
            return False
        
        # If memory limit is reached, remove the oldest packet
        if len(self.packets) >= self.memory_limit:
            oldest = self.packets.popleft()
            self.packet_set.remove(oldest)
            
            # Remove from dest tracking
            old_dest = oldest[1]
            old_time = oldest[2]
            
            # Remove from dest_packets
            self.dest_packets[old_dest][old_time].remove(oldest)
            
            # If no packets left for this timestamp, remove the timestamp
            if not self.dest_packets[old_dest][old_time]:
                del self.dest_packets[old_dest][old_time]
                self.dest_timestamps[old_dest].remove(old_time)
                
                # If no more timestamps for this destination, clean up
                if not self.dest_timestamps[old_dest]:
                    del self.dest_timestamps[old_dest]
                    del self.dest_packets[old_dest]
        
        # Add the new packet
        self.packets.append(packet)
        self.packet_set.add(packet)
        
        # Initialize destination tracking if needed
        if destination not in self.dest_timestamps:
            self.dest_timestamps[destination] = []
            self.dest_packets[destination] = {}
        
        # Initialize timestamp tracking if needed
        if timestamp not in self.dest_packets[destination]:
            # Insert timestamp in sorted order
            import bisect
            bisect.insort(self.dest_timestamps[destination], timestamp)
            self.dest_packets[destination][timestamp] = []
        
        # Add packet to destination-timestamp tracking
        self.dest_packets[destination][timestamp].append(packet)
        
        return True
        
    def forwardPacket(self):
        """
        Forward the next packet in FIFO order.
        :rtype: List[int]
        """
        if not self.packets:
            return []
        
        packet = self.packets.popleft()
        self.packet_set.remove(packet)
        
        # Update destination tracking
        dest = packet[1]
        time = packet[2]
        
        # Remove from dest_packets
        self.dest_packets[dest][time].remove(packet)
        
        # If no packets left for this timestamp, remove the timestamp
        if not self.dest_packets[dest][time]:
            del self.dest_packets[dest][time]
            self.dest_timestamps[dest].remove(time)
            
            # If no more timestamps for this destination, clean up
            if not self.dest_timestamps[dest]:
                del self.dest_timestamps[dest]
                del self.dest_packets[dest]
        
        return list(packet)
        
    def getCount(self, destination, startTime, endTime):
        """
        Count packets with the specified destination and within the timestamp range.
        Using binary search for efficient range queries.
        :type destination: int
        :type startTime: int
        :type endTime: int
        :rtype: int
        """
        if destination not in self.dest_timestamps:
            return 0
        
        timestamps = self.dest_timestamps[destination]
        
        # Binary search to find the left boundary
        import bisect
        left = bisect.bisect_left(timestamps, startTime)
        
        # Binary search to find the right boundary
        right = bisect.bisect_right(timestamps, endTime)
        
        # Count packets in the range
        count = 0
        for i in range(left, right):
            time = timestamps[i]
            count += len(self.dest_packets[destination][time])
        
        return count
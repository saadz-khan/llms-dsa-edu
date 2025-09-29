def maxContainers(self, n, w, maxWeight):
    total_cells = n * n
    count = 0
    current_weight = 0
    
    for _ in range(total_cells):
        if current_weight + w <= maxWeight:
            count += 1
            current_weight += w
        else:
            break
    
    return count
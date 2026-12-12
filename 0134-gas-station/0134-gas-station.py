class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        # Global check: total gas must cover total cost
        if sum(gas) < sum(cost):
            return -1
        
        tank = 0
        start = 0
        
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            
            # Cannot reach i + 1 from current `start` or any station in [start..i]
            if tank < 0:
                tank = 0
                start = i + 1
                
        return start
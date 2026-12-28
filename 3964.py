class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)
        
        # Mark the illumination range [left, right] for each working bulb
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
                
        # Greedily cover unlit positions while computing prefix sums on the fly
        added_bulbs = 0
        active_lights = 0
        i = 0
        
        while i < n:
            active_lights += diff[i]
            if active_lights == 0:
                # Position i is dark: place a bulb at i + 1 (covers i, i + 1, i + 2)
                added_bulbs += 1
                
                # Advance prefix sum across i + 1 and i + 2 before jumping to i + 3
                if i + 1 < n:
                    active_lights += diff[i + 1]
                if i + 2 < n:
                    active_lights += diff[i + 2]
                i += 3
            else:
                i += 1
                
        return added_bulbs
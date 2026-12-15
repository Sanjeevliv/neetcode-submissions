class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Brute Force

        n = len(position)
        cars = sorted(zip(position, speed))
        time= []

        for pos, spd in cars:
            time.append((target - pos) / spd)

        count = 1
        slowtime = time[-1]
        for i in range(n-1, 0, -1): #using 0 coz of time[i-1] below otherwise -1
            if slowtime >= time[i-1]:
                continue
            else:
                count+=1
                slowtime = time[i-1]

        return count

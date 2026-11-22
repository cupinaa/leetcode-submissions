class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        stack = [self.time(target, cars[0][0], cars[0][1])]
        for i in range(1, len(cars)):
            t = self.time(target, cars[i][0], cars[i][1])
            if stack[-1] >= t:
                continue
            else:
                stack.append(t)
        return len(stack)

    def time(self, target: int, position: int, speed: int) -> float:
        return (target - position) / speed


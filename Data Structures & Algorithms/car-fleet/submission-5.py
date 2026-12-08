class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # if len(position) == 1: return 1
        zipped_cars = sorted(zip(position,speed),reverse=True)
        stack = []
        for pos,sp in zipped_cars:
            if not stack: stack.append((target-pos)/sp)
            else:
                time = (target-pos)/sp
                if time > stack[-1]: stack.append(time)
        return len(stack)
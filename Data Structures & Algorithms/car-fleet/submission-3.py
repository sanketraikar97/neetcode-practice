class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        new_pos=[]
        new_sp=[]
        a_tup=[]
        stack=[]
        
        for i in range(len(position)):
            a_tup.append((position[i],speed[i]))
        
        a_tup.sort(reverse=True)
        
        for i in range(len(a_tup)):
            new_pos.append(a_tup[i][0])
            new_sp.append(a_tup[i][1])
        
        for i in range(len(new_pos)):
            steps = (target-new_pos[i])/new_sp[i]
            if stack and stack[-1] >= steps:
                continue
            else:
                stack.append(steps)
        
        return len(stack)
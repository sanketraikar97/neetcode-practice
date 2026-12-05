class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_dict = {}
        for word in strs:
            count = [0]*26
            for char in word:
                count[ord(char)-ord('a')] += 1
            # values = [value for key,value in ana_dict.items() if key == tuple(count)]            
            if tuple(count) not in ana_dict.keys():
                ana_dict[tuple(count)] = [word]
            else:
                ana_dict[tuple(count)].append(word)
        
        return list(ana_dict.values())
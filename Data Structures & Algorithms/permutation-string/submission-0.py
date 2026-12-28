from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = Counter(s1) 
        print('count1 ', count1)
        count2 = Counter(s2[:len(s1)])
        len1 = len(s1)
        len2 = len(s2)
        if count1 == count2:
            return True
        print(count2)
        for i in range(len1, len2):
            count2[s2[i - len1]] -= 1
            count2[s2[i]] += 1
            if count1 == count2:
                return True
            print(count2)
        
     
        return False
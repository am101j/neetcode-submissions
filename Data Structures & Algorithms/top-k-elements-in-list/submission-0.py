class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        for i in range(len(nums)):
            hashMap[nums[i]] = hashMap.get(nums[i], 0) + 1

        vals = list(hashMap.values())
        vals.sort(reverse = True)
        vals = vals[0:k]

        final = []
        for element in hashMap:
            print("e", element)
            if hashMap[element] in vals:
                final.append(element)

        return final 
        
            
        
        
        
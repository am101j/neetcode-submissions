class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def createAnagram(s:str):
            hashMap = {}
            for letter in s:
                hashMap[letter] = hashMap.get(letter, 0) + 1
            return hashMap

        sHash = createAnagram(s)
        tHash = createAnagram(t)

        return sHash == tHash
        
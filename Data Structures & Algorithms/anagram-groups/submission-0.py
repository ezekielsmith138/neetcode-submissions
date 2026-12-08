class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groupAna = {}

        for i in strs:
            key = "".join(sorted(i))
            if key in groupAna: 
                groupAna[key].append(i)
            else: 
                groupAna[key] = [i]

        return list(groupAna.values())
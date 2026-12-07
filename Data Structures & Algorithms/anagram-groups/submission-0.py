class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = defaultdict(list)

        for str in strs:
            letter = [0] * 26

            for c in str:
                aV = ord(c) - ord('a')

                letter[aV] += 1

            words[tuple(letter)].append(str)

        return list(words.values())
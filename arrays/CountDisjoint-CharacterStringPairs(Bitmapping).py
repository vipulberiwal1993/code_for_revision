'''
Given a list of strings words, count the number of unique unordered pairs of indices (i, j) with i < j such that words[i] and words[j] share no common characters.
Two strings share no common characters if there is no character that appears in both strings. Repeated letters inside the same word do not matter; only the set of
distinct characters in each word matters.
'''

def convertToBitMap(words):
    bitMap = {}
    for w in words:
        if w not in bitMap:
            bit = 0
            for l in w:
                bit |= 1 << ord(l) - ord('a')
            bitMap[w] = bit 
    return bitMap    

def solution(words):
    bitMap = convertToBitMap(words)
    count = 0
    for i in range(len(words)):
        for j in range(i+1, len(words)):
            if bitMap[words[i]] & bitMap[words[j]] == 0:
                count += 1
    return count



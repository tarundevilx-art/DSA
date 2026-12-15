class Solution(object):
    def longestCommonPrefix(self, strs):
        if not strs :
            return ""

        prefix = strs[0]

        for words in strs[1:] :
            while not words.startswith(prefix) :
                prefix = prefix[:-1]

                if prefix == "" :
                    return ""
        
        return prefix


        
        
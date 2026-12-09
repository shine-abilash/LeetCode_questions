from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        q=deque([(beginWord,0)])
        vis={beginWord}
        wordList=set(wordList)
        if endWord not in wordList:
            return 0
        while q:
            u,s=q.popleft()
            print(u)
            if u==endWord:
                return s+1
            for i in range(len(u)):
                w=u[i]
                for word in 'abcdefghijklmnopqrstuvwxyz':
                    new_word=u[:i]+word+u[i+1:]
                    if new_word in wordList and new_word not in vis:
                        vis.add(new_word)
                        q.append((new_word,s+1))
        return 0
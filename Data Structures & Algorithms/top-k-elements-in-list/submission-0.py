class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        result=sorted(d.items(),key=lambda x:x[1] ,reverse=True)
        r=[]
        for i in range(k):
            r.append(result[i][0])
        return r
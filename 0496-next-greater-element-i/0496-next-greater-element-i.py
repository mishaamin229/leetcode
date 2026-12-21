class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        '''result=[]
        for num in nums1:
            index=nums2.index(num)
            answer=-1
            for j in range(index+1,len(nums2)):
                if nums2[j]>num:
                    answer=nums2[j]
                    break
            result.append(answer)
        return result'''
        stack=[]
        next_greater={}
        for num in reversed(nums2):
            while stack and stack[-1]<=num:
                stack.pop()
            if stack:
                next_greater[num]=stack[-1]
            else:
                next_greater[num]=-1
            stack.append(num)
        return [next_greater[num] for num in nums1]
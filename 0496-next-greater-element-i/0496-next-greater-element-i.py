class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result=[]
        for num in nums1:
            index=nums2.index(num)
            answer=-1
            for j in range(index+1,len(nums2)):
                if nums2[j]>num:
                    answer=nums2[j]
                    break
            result.append(answer)
        return result
class Solution(object):
    def twoSum(self, nums, target):
        ans=[]
        cont={}
        for i in range(len(nums)):
            cont[nums[i]]=i


        for j in range(len(nums)):
            key=target-nums[j]

            if key in cont and cont[key] != j:
                
                ans.append(j)
                ans.append(cont[key])
                return ans
        return []

            
        

       
        

"""
Given an integer array nums of unique elements, return all possible subsets (the power set).
The solution set must not contain duplicate subsets. Return the solution in any order.

Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

"""


def subsets(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    ans = []
    def solve(nums,indx,arr):
        if indx == n:                   # base case: when checked all the elements of the array
            ans.append(arr[:])      # use copy to avoid further modification
            return
        
        arr.append(nums[indx])      # pick
        solve(nums,indx+1,arr)

        arr.pop()           # backtrack
        solve(nums,indx+1,arr)      # function call without picking the current element
    solve(nums,0,[])
    return ans
    
#TEST    
nums = [1,2,3]
print(subsets(nums))
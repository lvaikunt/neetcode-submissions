class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # option 1 sorting and then two pointer should work - O(nlogn + n)
        # option 2 no sort, use a hashmap to see if the target exists, if yes
        # return index, assumes no repetition, i think there is no other requirement
        # but think a bit more.
        # Both cases, solution is said to exist
        # One thing with sum checking, we need to ensure that 
        # the a number cannot be the other half like 2 and the sum is 4
                # Get the index. This will work for duplicates as well
                # ALways, the second of the pair will 
                # be the one to hit return, hence
                # Switch the order of the indices.
                # THis would never be a problem if 
                # we had prefilled the array
        numsTargets = {}
        # for i,n in enumerate(nums):
        #    numsTargets[n] = i
        #print(numsTargets)
        # Instead of prefilling everything,
        # fill as you grow. 
        for index,val in enumerate(nums):
            other = target - val
            if (other in numsTargets):
                # Nicely handles the case where another of the  pair is the same number, the second number will just be encountered and not yet part of the map, so a valid entry in the map actually means we have encountered the first one already and it is not self referential.
                return [numsTargets[other], index]
            numsTargets[val] = index
        return []
        #    if (((target - n) in numsTargets) and (i != numsTargets[target - n])):
        #        return [i, numsTargets[target - n]]
        #return []




        
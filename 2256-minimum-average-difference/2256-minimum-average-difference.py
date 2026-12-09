class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        left=0
        left_arr=[]
        right=sum(nums)
        right_arr=[]
        for i in range(len(nums)):
            left+=nums[i]
            ld=i+1
            left_arr.append(left//ld)
        print(left_arr)
        print()
        for i in range(len(nums)):
            right -= nums[i]
            rd = len(nums) - i - 1
            if rd==0:
                right_arr.append(0)
            else:
                right_arr.append(right//rd)
            print(right,rd)
        print(right_arr)
        r=[]
        for i in range(len(right_arr)):
            r.append(abs(left_arr[i]-right_arr[i]))
        r.append(left_arr[-1]-right_arr[-1])
        m=min(r)
        for i in range(len(r)):
            if r[i]==m:
                return i
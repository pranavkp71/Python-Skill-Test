# Given a list: nums = [10, 15, 20, 25, 30], print numbers greater than 18.

class Find:
    def find_it(self, nums):
        for num in nums:
            if num > 18:
                print(num)
              

nums = [10, 15, 20, 25, 30]

obj = Find()
obj.find_it(nums)
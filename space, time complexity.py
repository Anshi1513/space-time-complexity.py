'''# constant time O(1) time complexity

def fun1(n):
    return n*(n+1)/2
print(fun1(4))

# constant time O(n)
# loop runs n time

def display_result(cgpa):
    for j in range(cgpa):
        print(j)

# Two separate loops - O(n)
# n+n=2n , ignore the constant value, so your time complexity is 0(n)

def exampe(n):
     for j in range(n):
        print(j)
     for i in range(n):
        print(i)

#nested loop - 0(n^2)
#n*n=n^2
def matix(n):
    for i in range(n):
     for j in range(n):
        print(i,j)
'''

'''Given a list of numbers and a target, return indices of two numbers that add up to the target.
Example:

nums = [2, 7, 11, 15]
target = 9
Output → [0, 1] 
'''

def twosum(nums,target):
   position1 = {}
   for i in range(len(nums)):
      diff=target-nums[i]
      if diff in position1:
         return[position1[diff],i]
      position1[nums[i]]=i

nums = [2, 7, 11, 15]
target = 9
result=twosum(nums,target)
print(result)
    
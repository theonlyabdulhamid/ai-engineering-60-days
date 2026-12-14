numbers = [3, 4, 6, 8]
target = 10

# time complexity O(n^2)
def solution1(numbers,target):
    for i in range (len(numbers)):
        for j in range(i+1,len(numbers)):
            if numbers[i]+numbers[j]==target:
                return (numbers[i],numbers[j])
    return None

# time complexity O(n)
def solution2(numbers,target):
    for i in range(len(numbers)):
        complement = target - numbers[i]
        if complement in numbers:
            return (numbers[i],complement)

number,complement = solution2(numbers,target)

print(f"Numbers that add up to {target} are: {number} and {complement}")
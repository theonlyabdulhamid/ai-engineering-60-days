# Problem : Given two strings s and t, determine whether t is an anagram of s.
s = "listen"
t = "silent"
# Output: True
char_count = {}


def is_anagram(s, t):
    if len(s) != len(t):
        return False

    char_count = {}
    for char in s:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    for char in t:
        if char in char_count:
            char_count[char] -= 1
            if char_count[char] < 0:
                return False
        else:
            return False

    return True


# problem:


# Given a string containing (), {}, and [], determine whether the brackets are valid.
def is_valid_brackets(s):
    stack = []
    pairs = {"]": "[", "}": "{", ")": "("}

    for char in s:
        if char in "({[":
            stack.append(char)
        else:
            if len(stack) == 0:
                return False

            elif stack[-1] == pairs[char]:
                stack.pop()
            else:
                return False
    return len(stack) == 0


print(is_valid_brackets("(){}[]"))  # Output: True
print(is_valid_brackets("([)]"))  # Output: False
print(is_valid_brackets("{[]}"))  # Output: Truedef is_valid_brackets(s:str) -> bool:

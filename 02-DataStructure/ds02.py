def check_brackets(expression):         # 괄호 검사
    stack = []
    match_table = {')': '(', '}': '{', ']': '['}
    
    for char in expression:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack or stack[-1] != match_table[char]:
                return "오류"
            stack.pop()
    if stack:
        return "오류"
    return "성공"
user_input = input("검사할 수식을 입력하세요: ")
result = check_brackets(user_input)
print(f"결과: {result}")

import copy

class MyClass:
    def __init__(self, value):
        self.value = value

o = MyClass([1, 2, 3])
s = copy.copy(o)
d = copy.deepcopy(o)
o.value.append(100)
print(o.value)
print(s.value)
print(d.value)

#             copy예제들
import copy

a= [[1, 2], [3, 4]]
b= a[:]
a[1].append(5)
print('a: ', a)
print('b: ', b)

a= [[1, 2], [3, 4]]
b= copy.deepcopy(a)
a[1].append(5)
print('a: ', a)
print('b: ', b)
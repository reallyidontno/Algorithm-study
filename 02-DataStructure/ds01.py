"""               #리스트 : 순서 정보를 갖는 데이터의 모임
구현방법 1: 배열, 2: 연결 리스트
연결리스트의 종류: 단일 연결리스트, 이중 연결리스트, 원형 연결리스트

노드의 구조: 데이터필드 + 링크필드(포인터)
헤드포인터: 첫 번째 노드를 가리키는 포인터 / 마지막 노드의 링크 필드는 Null설정
필요할 떄마다 동적으로 노드 생성

파이썬의 List는: 동적 배열
메모리 공간에 값이 아닌 객체에 대한 참조가 저장됨
"""

a= [1,2,3]
b= a
b.append(5)
print('a: ', a)
print('b: ', b)

a= [[1, 2], [3, 4]]
b= a[:]
a[1].append(5)
print('a: ', a)
print('b: ', b)

"""
                #이중 연결 리스트
하나의 노드가 두 개의 링크 필드를 갖는 연결 리스트
헤드노드: 데이터를 갖지 않고 단지 삽입, 삭제를 간단하게 하기 위함, 헤드 포인터와는 다름, 공백상테에서는 헤드노드만 존재
ex)
"""

class DListNode:
    #초기 헤드노드 생성
    def __init__(self, data=None):
        self.data = data
        self.llink = None
        self.rlink = None
    
class DoublyLinkedList:
    def __init__(self):
        self.head = DListNode()
        self.head.llink = self.head
        self.head.rlink = self.head

    def insert(self, before, data):
        newnode = DListNode(data)
        newnode.llink = before
        newnode.rlink = before.rlink
        before.rlink.llink = newnode
        before.rlink = newnode
        
        return newnode
    
    def delete(self, removed):
        if removed == self.head:
            return
        removed.llink.rlink = removed.rlink
        removed.rlink.llink = removed.llink

    def print_list(self):
        p = self.head.rlink

        while p != self.head:
            print(p.data, end=" ")
            p = p.rlink

        print()

L = DoublyLinkedList()
n1 = L.insert(L.head, 10)
n2 = L.insert(n1, 20)
n3 = L.insert(n2, 30)
L.print_list()
L.delete(n2)

"""
#파이썬 Stack   LIFO
push-> apend(), pop-> pop(), top-> stack[-1], isEmpty-> len(stack)==0 or not stack
pop()은 리스트의 마지막 요소를 보여주고 제거
"""
# Stack 생성
stack = []
# Push
stack.append(10)
stack.append(20)
stack.append(30)
print(stack) # [10, 20, 30]
# Top / Peek
print(stack[-1]) # 30
# Pop
data = stack.pop()
print(data) # 30
print(stack) # [10, 20]
# Empty 확인
if not stack:
    print("Stack is empty")
else:
    print("Stack is not empty")

#괄호 검사
def check_brackets(expression):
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

# Infix to Postfix 변환
import token

def precedence(self, op):
    if op in ('+', '-'):
        return 1
    elif op in ('*', '/'):
        return 2
    elif op == '^':
        return 3
    return 0

def infix_to_postfix(self, expression):
    self.stack = [] # Reset stack
    self.output = [] # Reset output

    expression = self.tokenization(expression)
    for token in expression:
        if self.is_operand(token):
            self.output.append(token)
        elif token == '(':
            self.stack.append(token)
        elif token == ')':
            while self.stack and self.stack[-1] != '(':
                self.output.append(self.stack.pop())
                self.stack.pop() # pop '('
        else: # Operator
            while self.stack and self.precedence(self.stack[-1]) >= self.precedence(token):
                self.output.append(self.stack.pop())
            self.stack.append(token)

    while self.stack:
        self.output.append(self.stack.pop())

    return ' '.join(self.output)

# 사용 예시

if __name__ == "__main__":
    expression = "3.5+5*(2^3-40.11)^(2+1*2.0)-8.5"
    postfix = infix_to_postfix(expression)
    print((postfix))

"""
                #       큐 FIFO
파이썬으로 큐 구현: collections.deque 사용
append() -> enqueue, popleft() -> dequeue, front -> queue[0], isEmpty -> len(queue)==0 or not queue

원형 큐 : 공백/포화상태 구분을 위해 한칸은 비워둠
링크드 큐 : 연결리스트로 구현, 포화상태 없음, 동적할당 가능
우선순위 큐 : 우선순위에 따라 처리, 힙으로 구현 가능
"""
from collections import deque
# Queue 생성
queue = deque()
# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)
print(queue)
# deque([10, 20, 30])
# Peek (Front 확인)
print(queue[0])
# 10
# Dequeue
data = queue.popleft()
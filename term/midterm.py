#   copy & deepcopy 차이예제
import copy

list1 = [1, 2, [3, 4]]
list2 = list1[:]            # 얕은 복사  [시작:끝:간격]   [::-1] 하면 뒤집기 가능
o = [1, [2, 3], 4]
s = copy.copy(o)                #copy는 내부 객체까지 새로 생성하지 않고 공유
d = copy.deepcopy(o)            #deepcopy는 내부 객체까지 새로 생성
o[1][0] = 200
print(o)    # [1, [200, 3], 4]
print(s)    # [1, [200, 3], 4]  
print(d)    # [1, [2, 3], 4]

o = {'a': 1, 'b': [2, 3]}
s = copy.copy(o)
d = copy.deepcopy(o)
o['b'].append(100)
print(o)    # {'a': 1, 'b': [2, 3 ,100]}
print(s)    # {'a': 1, 'b': [2, 3, 100]}
print(d)    # {'a': 1, 'b': [2, 3]} 

class MyClass:
    def __init__(self, value):
        self.value = value
o = MyClass([1, 2, 3])
s = copy.copy(o)
d = copy.deepcopy(o)
o.value.append(100)
print(o.value)  # [1, 2, 3, 100]
print(s.value)  # [1, 2, 3, 100]
print(d.value)  # [1, 2, 3]

a= [1,2,3]
b= a
b.append(5)
print('a: ', a)     # [1, 2, 3, 5]
print('b: ', b)     # [1, 2, 3, 5]
b= a[:]
b.append(5)
print('a: ', a)     # [1, 2, 3]
print('b: ', b)     # [1, 2, 3, 5]

a= [[1,2],[3,4]]
b= a[:]
b.append(5)
print('a: ', a)     # [[1, 2], [3, 4]]
print('b: ', b)     # [[1, 2], [3, 4], 5]
b= a[:]
a[1].append(5)
print('a: ', a)     # [[1, 2], [3, 4, 5]]
print('b: ', b)     # [[1, 2], [3, 4, 5]]  # array[n]을 직접 건들경우 값이 바뀜

a= [[1, 2], [3, 4]]
b= copy.deepcopy(a)
a[1].append(5)
print('a: ', a)     # [[1, 2], [3, 4, 5]]
print('b: ', b)     # [[1, 2], [3, 4]]  # 깊은 복사라서 내부 리스트까지 새로 생성됨

#################################################################################################

#   split() string 나누기, ()안에 구분자, 공백이면 space, \n, \t 등으로 나눔
a  = "Hello, World! Welcome to Python."
words = a.split()  # 공백 기준으로 나누기
print(words)  # ['Hello,', 'World!', 'Welcome', 'to', 'Python.']
b = '123.4\t34.65\t43\t-34.11'
nums = b.split('\t')  # 탭 기준으로 나누기
print(nums)  # ['123.4', '34.65', '43', '-34.11']

#   join() string 합치기, ()안에 문자열, .좌측에 합칠 이음자
words = ['Hello', 'World', 'Python']
line = " ".join(words)  # 공백 기준으로 합치기
print(line)  # 'Hello World Python'
line = "~".join(words) 
print(line)  # 'Hello~World~Python'


#################################################################################################

#  sort()  list 정렬, reverse=True 내림차순, key=함수명 정렬 기준

mylist=                                                [["co", 1, "Q"], ["bar", 0, "Z"], ["after", 3, "X"], ["data", 2, "Y"]]
print(mylist)                                        # [['co', 1, 'Q'], ['bar', 0, 'Z'], ['after', 3, 'X'], ['data', 2, 'Y']]
sortlist= sorted(mylist)  # = mylist.sort()            [['after', 3, 'X'], ['bar', 0, 'Z'], ['co', 1, 'Q'], ['data', 2, 'Y']]
print(sortlist)                                      # [['after', 3, 'X'], ['bar', 0, 'Z'], ['co', 1, 'Q'], ['data', 2, 'Y']]
print(sorted(mylist, reverse=True))                  # [['data', 2, 'Y'], ['co', 1, 'Q'], ['bar', 0, 'Z'], ['after', 3, 'X']]
print(sorted(mylist, key=lambda  x:x[1]))            # [['bar', 0, 'Z'], ['co', 1, 'Q'], ['data', 2, 'Y'], ['after', 3, 'X']]
print(sorted(mylist, key=lambda  x:len(x[0])))       # [['co', 1, 'Q'], ['bar', 0, 'Z'], ['data', 2, 'Y'], ['after', 3, 'X']]
print(sorted(mylist, key=lambda  x:(x[1], x[0])))    # [['bar', 0, 'Z'], ['co', 1, 'Q'], ['data', 2, 'Y'], ['after', 3, 'X']]


#################################################################################################

#   class __??__
if __name__ == '__main__':      #main() 함수 느낌
    pass

class Myclass:
    def __init__(self, x=0, y=0):           #생성자
        self.x =x
        self.y =y

    def __str__(self):
        return f"({self.x}, {self.y})"      #x, y 좌표를 문자열로 반환
    
    def __add__(self, other):

        x = self.x + other.x
        y = self.y + other.y
        return Myclass(x, y)                # x, y 좌표를 더한 새로운 Myclass 객체 반환
    
    def __truediv__(self, other):
        x = self.x / other.x                                # 나누기 연산자 / 를 오버로딩, self.x / other.x, self.y / other.y를 계산
        y = self.y / other.y                                # 실제 정수 반환 2.4 ,2.7 등
        return MyClass(x, y)                                # floordiv이 었다면 내림해서 반환

p1 = Myclass(1, 2)
p2 = Myclass(3, 4)
print(p1 + p2)       # (4, 6)  __add__() 메서드 호출, 새로운 Myclass 객체 반환          print(p1.__add__(p2)) 같은거
p3 = p1.__add__(p2)  # p1 + p2와 동일   

#################################################################################################

#   doubly linked list
class DListNode:
    def __init__(self, data=None):
        self.data = data
        self.llink = None
        self.rlink = None

class DoublyLinkedList:
    def __init__(self):
        self.head = DListNode()
        self.head.llink = self.head
        self.head.rlink = self.head

    def insert(self, before, data):     # 중간고사에 코드 나올듯
        newnode = DListNode(data)
        newnode.llink = before          #   새노드의 좌측 포인터를 before 노드에 연결
        newnode.rlink = before.rlink    #   새노드의 우측 포인터를 다음 노드에 연결
        before.rlink.llink = newnode    #   다음 노드의 좌측 포인터를 새노드에 연결
        before.rlink = newnode          #   before 노드의 우측 포인터를 새노드에 연결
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
L.print_list()      # 10 20 30
L.delete(n2)


########################################################################

#   infix to postfix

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
            while self.stack and self.precedence(self.stack[-1]) >= self.precedence(token) and token != '^':    
                #스택이 차있고,    스택 연산자의 우선도가 앞의 연산자의 우선도 이상이고, 방금들어온token이 ^이 아니면
                self.output.append(self.stack.pop())
            self.stack.append(token)
    while self.stack:
        self.output.append(self.stack.pop())

    return ' '.join(self.output)


'''##############################################################################################################

  tree 용어
노드의 차수 : 노드의 자식 수
트리의 차수 : 트리에서 노드의 최대 차수
레벨 : 트리의 각층 번호
높이 : 트리의 최대 레벨
path : 루트 노드에서 특정 노드까지의 경로(B-D-F)
노드의 깊이 : 루트 노드에서 해당 노드까지의 경로 길


'''##############################################################################################################

#  완전 이진 트리
def tree_to_array(root):
    if root is None:        # 트리가 비었으면 빈 배열 리턴
        return []

    array = []              #결과 배열
    queue = [(root, 0)]     # 탐색을 위한 큐, (노드, 인덱스) 튜플로 저장
    while queue:            # 큐가 빌때까지 반복
        node, index = queue.pop(0)  # 큐에서 노드와 인덱스 꺼내기
        
        if index >= len(array): # 현재 인덱스의 크기가 배열의 길이 이상이면 
            array.extend([None] * (index - len(array) + 1))     # None으로 배열 확장

        array[index] = node.key     # 현재 노드의 키를 배열에 저장

        if node.left:
            queue.append((node.left, 2*index + 1)) #왼쪽 자식은 2k+1
        if node.right:
            queue.append((node.right, 2*index + 2)) #오른쪽 자식은 2k+2
    return array


###############################################################################################################

'''     Time Complexity 정리 
O(1) : 상수 시간, 입력 크기에 관계없이 일정한 시간
O(log n) : 로그 시간, 입력 크기가 증가할수록 수행 시간이 느리게 증가                        Binary Search
O(n) : 선형 시간, 입력 크기에 비례하여 수행 시간이 증가                                    Linear Search
O(n log n) : 선형 로그 시간, 입력 크기에 비례하며 로그 시간만큼 추가적인 작업이 필요한 경우  Quick Sort, Merge Sort, Heap Sort
O(n^2) : 이차 시간, 입력 크기가 증가할수록 수행 시간이 제곱비례로 증가                      Selection Sort, Bubble Sort, Insertion Sort

        Sort 정리
Selection Sort : 가장 큰거 찾아서 맨뒤로 보내기, O(n^2)

Bubble Sort : 앞뒤 2개씩 비교 하면서 큰거 뒤로 보냄 n-1 n-2 ... 1 => n(n-1)/2)  O(n^2)
역순이면 최악의 경우O(n^2), 이미 정렬 되었으면 비교횟수 O(n)

Insertion Sort : 정렬된 부분과 비교해서 삽입, O(n^2)
첫번째 원소는 정렬되었다 가정, 두번째원소는 key값, 이동이 많은 정렬 => 레코드가 클 경우 불리
최선의 경우 O(n), 최악의 경우 O(n^2)

Quick sort : pivot 기준으로 작은거 왼쪽, 큰거 오른쪽, 재귀적으로 반복, O(nlogn) 평균, O(n^2) 최악
각 배열이 1칸 될때까지 반복후 그걸 계속 리턴함
균등하게 분배된경우(최선) nlogn, 이미 정렬된경우 n^2

Merge sort : 반으로 나누고 정렬후 합치기, O(nlogn)
추가적인 배열 필요, 크기 n인 배열을 균등 분배 해야함으로 logn, 모든 레코드 n 개 비교 => nlogn
레코드가 크면 불리, 연결리스트로 구현했다면 매우 효율적

Heap sort : 힙 구조를 이용한 정렬, O(nlogn)
추가하는데 n , 삭제하는데 logn의 시간이 걸리므로 총 nlogn
'''
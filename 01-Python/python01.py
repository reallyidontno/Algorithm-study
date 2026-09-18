# // 내림나누기 **power %나머지

"""
if <condition>:
    <statement block>
elif <condition>:    
    <statement block>
else:
    <statement block>
"""

# a=input('정수를 입력하세요: ')  입력값들 다 string으로 처리 -> int로 하려면 a = int(a)

"""
for <variable> in <iterable>:
    <body>

for i in range(0,10,2):  # 0~9까지 2씩 증가 0,2,4,6,8
    print(i)
"""

#리스트 생성                리스트는 int string 다 안가리고 들어감, 다차원 배열 가능
#lst = list() or lst=[]
#인덱스 0부터 시작, 음수는 뒤에서부터

#리스트 슬라이싱
#lst[시작:끝:간격]  끝은 포함하지 않음,


#튜플 생성                  튜플의 인덱싱, 슬라이싱은 리스트와 동일, 튜플은 값 변경 불가
#tup = tuple() or tup=()

#immutable(변경 불가) 자료형: string, tuple, int, float, bool

'''
l = [1,2,3,4]
for elem in l:
    print(elem)                 => 1, 2, 3, 4
for i, elem in enumerate(l):
    print(i, elem)              => (0, 1), (1, 2), (2, 3), (3, 4)
'''

#String             Case sensitive, immutable, indexing, slicing

"""
s = "\t\nItneeds to be stripped. \n\n\t"
print(s)
s.strip()  # 'It needs to be stripped.'
s.rstrip()  # '\t \nItneeds to be stripped.'
s.lstrip()  # 'It needs to be stripped.   \n \n \t'
"""

#print(f'~~~{변수}~~~')  f-string
#   .split() 으로 문자열 나누기 가능, 괄호 안에 구분자 넣으면 됨
#   .join() 으로 문자열 합치기 가능, 괄호 안에 문자열, .좌측에 합칠 이음자

"""     set은 중복 허용X, 순서 유지X 
set1 = set()
print(type(set1))
set1 = {1, 2, 3}
set2 = {2, 4, 5}
set1 | set2  # Union: {1, 2, 3, 4, 5}
set1.union(set2)
set1 & set2  # Intersection: {2}
set1.intersection(set2)
set1 - set2  # Difference: {1, 3}
set2 - set1  # Difference: {4, 5}
set1.difference(set2)
set1.add(4)  # set1 = {1, 2, 3, 4}
set1.update(set2) # set1 = {1, 2, 3, 4, 5}
set1.pop() # Pop an arbitrary set element 
set1.discard(3) # set1 = {2, 4, 5}
set1.discard(3) # set1 = {2, 4, 5}
set1.remove(3) # KeyError
set1.remove(2) # set1 = {4, 5}
set2 = set1.copy() # set2 = {4, 5}
set1.clear() # set1 = {}
"""
"""
def myFun(arg1, **kwargs):
    print(arg1)
    for k, v in kwargs.items():
        print(f"{k} == {v}")
myFun("Hi", first='Python', mid='is', last='Fun')
"""
"""
def myFun(arg, *args, **kwargs):
    print(arg)
    for x in args:
        print(x)
    for k, v in kwargs.items():
        print(f"{k} == {v}")

myFun(100, 1, 2, 3, 4, 5, key1='best', key2='good', key3= 'bad')
myFun(100, 1, 2, 3, 4, 5)
myFun(100, key1='best', key2='good', key3='bad')
"""
"""
def myFun(arg, *args, **kwargs):
    print('SIMPLE', arg)
    for x in args:
        print('ARGS', x)
    for k, v in kwargs.items():
        print(f"KWARGS{k} == {v}")

args= ("Geeks", "for", "Geeks")
myFun(*args)
kwargs= {"arg1": "Geeks", "arg2": "for", "arg3": "Geeks"}
myFun(100, **kwargs)
"""

#Arguments 순서 Positional, *args, Keyword, **kwargs

#Shallow copy: 얕은 복사, Deep copy: 깊은 복사
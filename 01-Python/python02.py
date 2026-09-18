#sort 
"""
mylist= [["co", 1, "Q"], ["bar", 0, "Z"], ["after", 3, "X"], ["data", 2, "Y"]]
sortlist= sorted(mylist)  -> 젤 첫번째 요소 기준으로 정렬, 두번째 요소 기준으로 정렬하고 싶으면 key=lambda x: x[1] 넣으면 됨
print(sortlist)
print(mylist)
mylist.sort()
print(mylist)

print(sorted(mylist, reverse=True))             순서 반대
print(sorted(mylist, key=lambda x:x[1]))        두번 째 요소 기준으로 정렬
print(sorted(mylist, key=lambda  x:x[1], x[0])) 두번 째 요소 기준으로 정렬하고, 두번째 요소가 같으면 첫번째 요소 기준으로 정렬
print(sorted(mylist, key=lambda x:len(x[0])))   첫번 째 요소의 길이 기준으로 정렬
"""

#class 객체를 찍어내는 틀, 설계도
"""
classCalculator: 
    
    def__init__(self): 
        self.result = 0 
    
    defadder(self, num): 
        self.result += num
        return self.result

cal1= Calculator()      cal1은 객체
print(cal1.adder(3)) 
print(cal1.adder(4)) 

생산자 Constructor: __init__()  객체 생성시 자동으로 호출되는 메서드, 객체 초기화
Member func의 첫 번째 인자는 self로 고정(self는 따로 넘기지 않음)
인스턴스(객체)가 class의 변수를 수정할 수 없다
classCal():
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        return self.num1 + self.num2

    def sub(self):
        return self.num1 - self.num2

    def mul(self):
        return self.num1 * self.num2

    def div(self):
        return self.num1 / self.num2

if __name__ == '__main__':
    a = Cal(10, 4)
    print(a.add(), a.sub(), a.mul(), a.div())


                #__call__() 메서드: 객체를 함수처럼 호출할 수 있게 해주는 메서드
class Test:
    def __init__(self, value=0):
        self.value = value

    def __call__(self, x):
        self.value += x
        return self.value
T1 = Test(5)
print(T1(10))
print(T1(100))

class A:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __gt__(self, other):
        if self.a > other.a:
            return "참"
        elif self.a == other.a and self.b > other.b:
            return "참"
        else:
            return "거짓"
ob1 = A(3, 5)
ob2 = A(50, 33)
print(ob1 > ob2)

                    #inheritance 상속       자식method에 init__()이 없으면 부모의 init()을 상속받음
Class BaseClass: 
    {Body} 
Class DerivedClass(BaseClass): 
    {Body}

    #예제
classParent:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}.")

classChild(Parent):
    pass

child_instance = Child("Alice")
child_instance.greet()

                    #List Comprehension
list = [i for i in range(11) if i % 2 == 0] 
    print(list)

matrix = [[j for j in range(3)] for i in range(3)] 
    print(matrix)


List = [] 
# Traditional approach of iterating 
for character in 'Python is beautiful!': 
    List.append(character)
print(List) 
# Using list comprehension to iterate through loop 
List = [character for character in 'Python is beautiful!']
print(List) 

matrix = [[j for j in range(5)] for i in range(3)]      #다차원 배열 
print(matrix) 

            #Dictionary Comprehension
keys = ['a','b','c','d','e']
values = [1,2,3,4,5] 

#dict comprehension 
myDict= { k:v for(k,v) inzip(keys, values)} 

#normal way to create dictionary
myDict= dict(zip(keys, values)) 
print (myDict)



"""

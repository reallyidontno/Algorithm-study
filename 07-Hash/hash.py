"""
Hash table 평균 O(1)
원소가 저장 될 자리가 원소의 값에 의해 결정되는 자료구조, 매우 빠른 응답을 요하는 응용에 유용, Min/Max등은 지원X
Hash Function: 입력 원소가 hash table에 골고루 저장되어야 함, 계산이 간단해야 함.

Division Method: h(X) = x mod m, m = table 사이즈, 주로 prime number
Multiplication Method: h(x) = [m(xA mod 1)], A: 0<A<1인 상수, m은 주로 2^p로 잡음
Digits Folding: 글자들을 ASCII val로 바꿔서 더하고 테이블 사이즈로 나눔
 ㄴ문제점: hash table의 최대 길이보다 DF로 얻을 수 있는 hash값 크기가 작은경우 표현 할 수 있는 것들이 많이 적음

Collision: hash table의 한 주소를 주고 두 개 이상의 원소가 자리를 다투는 것. -> Chaining / Open Addressing
Chaining -> linked list사용(추가적인 요소 필요)
Open Addressing -> 주어진 hash table에서 해결(추가 공간 필요X) 빈자리가 생길 때 까지 hash값을 계속 만들어냄
    Linear probing, Quadratic probing, double hashing
linear probing-> 바로 다음칸에 생성-> 데이터들이 특정 영역에 몰림 -> linear search time 증가
quadratic probing -> i^2칸 뒤에 생성 -> 데이터들이 규칙적으로 이동해서 몰림
double hashing -> 두 다른 hash function을 동시에 사용

Delete시 값을 아예 지우면 안되고 deleted마커 사용해야함

hash table의 공간 사용률이 70~80%에 이르면 성능 저하가 일어나므로 rehashing 필요

파이썬의 Dictionary는 hash table사용, key의 자료형에 따라 hash function 다르게 사용, Collision시 open addressing으로 해결



"""
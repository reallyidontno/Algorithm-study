"""     Divide and Conquer(분할 정복)
핵심: 문제를 작은 독립적인 subproblem으로 분할, 각각 해결한 후, 결과를 결합
구현 특징: 주로 Recursion
대표 예: Merge Sort, Quick Sort, 거듭제곱 계산, 피보나치 수열

Recursive Function을 이용하여 구현 가능

Merge Sort: 정렬할 데이터를 반으로 나눔, 크기가 1이 될때까지 반으로 나눔, 크기가 1인 데이터 집합들을 정렬하며 하나로 병합 O(nlogn)

거듭제곱 계산: Cn =   Cn/2   x    Cn/2       if  n 짝수 
              Cn = C(n-1)/2 x C(n-1)/2xC    if  n 홀수
O(n - logn) (Iterative version)

기존의 피보나치 수:
def Fibonacci(n):
    if n == 0: return 0
    if n == 1 or n == 2: return1
    return Fibonacci(n-1) + Fibonacci(n-2)  --> timecomplexity O(2^n)

(F_2 F_1) = (1 1)  ->  (F_n+1 F_N) = (1 1)^n = (1 1)^n-1 (1 1)          F_n{0 if n=0; 1 if n=1; F_n-1 + F_n-2 if n>1}
(F_1 F_0)   (1 0)      (F_N F_n-1)   (1 0)     (1 0)     (1 0)
(F_n+1 F_N) = (1 1)^n/2 (1 1)^n/2
(F_N F_n-1)   (1 0)     (1 0)       --> O(log_2 n)

투에-모스 문자열 - 0과 1로 이루어진 길이가 무한한 문자열 X가 있다. 이 문자열은 다음과 같은 과정으로 만들어진다.
1. X는 맨 처음에"0"으로시작한다.
2. X에서 0을1로, 1을 0으로 뒤바꾼 문자열X'을만든다.
3. X의 뒤에X'를 붙인문자열을X로다시정의한다.
4. 2~3의 과정을 무한히반복한다.
0 -> 01 -> 0110 -> 01101001 -> 0110100110010110
T(0) = 0 | T(1) = 1 | T(n) = T(n/2) if n = even| T(n) = 1 - T(n-1 / 2) if n = odd

code  -> O(log_2 n)
def ThueMorse(idx):
    if idx == 0: return 0
    if idx == 1: return 1
    if idx % 2 == 0:
        return ThueMorse(idx//2)
    else:
        return 1 - ThueMorse(idx//2)

"""
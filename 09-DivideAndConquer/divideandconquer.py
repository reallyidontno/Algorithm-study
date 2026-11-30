"""     Divide and Conquer(분할 정복)
핵심: 문제를 작은 독립적인 subproblem으로 분할, 각각 해결한 후, 결과를 결합
구현: 주로 Recursion
예: Merge Sort, Quick Sort, 거듭제곱 계산, 피보나치 수열 ...
안나뉠 때까지 문제를 나누고(divide) 나뉜 문제를 풀고(conquer) 전체 답을 얻음(combine)
Recursive Function을 이용하여 구현 가능

Merge Sort: 정렬할 데이터를 반으로 나눔, 크기가 1이 될때까지 반으로 나눔, 크기가 1인 데이터 집합들을 정렬하며 하나로 병합 O(nlogn)
    병합할 때 정렬하면서 병합

기존 거듭제곱:  O(n)
개선된 거듭제곱 계산:  Cn =   Cn/2   x    Cn/2       if  n 짝수         O(log n)
                    Cn = C(n-1)/2 x C(n-1)/2xC    if  n 홀수

기존의 피보나치 수:     O(2^n)
def Fibonacci(n):
    if n == 0: return 0
    if n == 1 or n == 2: return1
    return Fibonacci(n-1) + Fibonacci(n-2)
    ↑ 중복 호출이 너무 많음 -> matrix형태로 바꿔서 ↓
(F_2 F_1) = (1 1)  ->  (F_n+1 F_N) = (1 1)^n = (1 1)^n-1 (1 1)          F_n = {0 if n=0; 1 if n=1; F_n-1 + F_n-2 if n>1}
(F_1 F_0)   (1 0)      (F_N F_n-1)   (1 0)     (1 0)     (1 0)

(F_n+1 F_n) = (1 1)^n/2 (1 1)^n/2
(F_n F_n-1)   (1 0)     (1 0)       --> O(log n)

투에-모스 문자열 - 0과 1로 이루어진 길이가 무한한 문자열 X.
Rule.
  1. X는 맨 처음에 0으로 시작한다.
  2. X에서 0을1로, 1을 0으로 뒤바꾼 문자열 X'를 만든다.
  3. X의 뒤에 X'를 붙인 문자열을 X로 다시 정의한다. (X = X + X')
  4. 2~3의 과정을 무한히 반복한다.

0 -> 01 -> 0110 -> 01101001 -> 0110100110010110
T(0) = 0 | T(1) = 1 | T(n) = T(n/2) if n = even| T(n) = 1 - T(n-1 / 2) if n = odd

code  -> O(log n)
def ThueMorse(idx):
    if idx == 0: return 0
    if idx == 1: return 1

    if idx % 2 == 0: // 짝
        return ThueMorse(idx//2)
    else:            // 홀
        return 1 - ThueMorse(idx//2)

"""
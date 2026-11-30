''' Dynamic Programming
핵심: 중복되는 Subproblem으로 나누어 해결, 이미 계산된 결과를 저장하여 재사용
특징: Memoization / Tabulation, 중간 결과를 저장하기 위한 메모리 필요
예:   피보나치, Knapsack, LCS

Dynamic Programming
 Bottom-up 방식 (Tabulation) -> 표를 채워 나가는것
 중복되는 부분 문제의 답을 활용(저장하여 재사용)
Divide and Conquer
 Top-down 방식 -> 위에서 아래로 진행하는 하향식 방식
 각 부분 문제는 독립적인 문제

 DP(동적 계획)
문제를 부분 문제로 나누고 가장 작은 문제부터 해를 구한 후, 테이블에 저장

적용 요건
 Optimal Substructure - 전체 문제의 최적해가 부분 문제의 최적해로부터 만들어짐
 Overlapping recursive calls - 재귀적으로 문제를 풀면 중복호출이 심함 -> 문제 해결은 재귀적으로 생각한 후, 아래단계에 결과를 저장

def Fibonacci(n):   Bottom-up 방식 O(2^n -> n)
    if n <= 1: 
        return n
    FT = [0] * (n+1)
    FT[1] = 1
    
    for i in range(2, n+1):
        FT[i] = FT[i-1] + FT[i-2] // FT[2]부터 FT[n]까지 순서대로 채워나감
    return FT[n]

def fibonacci(n, memo):   Top-down (memoization)
    if n<= 1:
        return n
    if memo[n] != -1:
        return memo[n]
    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]
memo = [0, 1] + [-1] * 100
print(fibonacci(6, memo))

경로찾기 0이 아닌 원소들로 구성된 nxn 행렬 좌상단->우하단으로 이동 (조건: → or ↓ 으로만 이동 가능)
 중복되는 계산이 많기 때문에 DP ver(Bottom-up)으로 바꿈  -> Table에 저장
nxn 행렬에서 1행, 1열은 좌상단으로 부터의 합으로, 다른것들은 좌측, 상단의 칸을 보고 작은것을 더하면서 칸을 채워감. -> O(n^2)

LCS(Longest Common Subsequence) 최장 공통 부분순서 찾기, 두 데이터 비교시 / UNIX의 diff 명령어에서 사용
 LCS_length(X_i, Y_j) : LCS의 최대 길이
  두 문자열중 하나라도 0이면 -> 0
  두 문자열의 마지막 글자가 동일하다면 -> LCS_length(X_i-1, Y_j-1) + 1
  둘 다 아니면 -> MAX (LCS_length(X_i, Y_j-1), LCS_length(X_i-1, Y_j) )

recursive ver (O(2^n+m))
 위의 공식 그대로
 if (m= 0 or n= 0) then return 0; 
 else if(X_m= Y_n) then return LCS(m-1, n-1) + 1; 
 else return max(LCS(m-1, n), LCS(m, n-1)); 

DP ver (O(mn))
 m+1 x n+1 행렬을 만든 후, 각 행과 열에 글자를 넣음, 첫행, 첫열은 0기입
 행의 첫 글자와 열의 모든 글자를 비교하며 일치하면 +1 하고 해당칸 부터 우측으로 +1된 숫자로 복사, 마지막 칸까지 진행
 테이블을 다 만들었으니 이젠 우측하단부터 시작해서 좌상단으로 이동
 1) 현 값이 좌,상 보다 크면 좌상대각으로 이동 2) 좌,상 중 큰 쪽으로 이동 3) 좌로 이동 (위로 해도되는데 값은 다르게 나옴, 문자열을 어떤 걸 기준으로 비교는지의 차이)

Matrix-Chain Multiplication
매트릭스 A1,A2...An을 곱하는 최적의 순서 n-1가지의 가능성 중 최소 비용 구하기
m[i, j]: A_i, A_i+1, ..., A_j를 곱하는 최소 비용 저장
A_k의 차원: p_k-1 p_k
 m[i, j] = 0 (if i=j) min {m[i,k] + m[k+1,j] + p_i-1 p_k p_j} (if i < j) {i=<k=<j-1}

 (Ai Ai+1 ... Ak)(Ak+1 … Aj) => i-1 * k * j

DP ver O(n^3)
{
    for i ← 1 to n : m[i, i] ← 0;           O(n)
    for r ← 1 to n-1      // 크기           O(n)
        for i ← 1 to n-r {                  O(n/2)
            j ← i+r;
            m[i, j] ← min {m[i, k] + m[k+1, j] + pi-1pkpj}; O(n/2)  --> n * n/2 * n/2 --> O(n^3)
        } 
    return m[1, n];
}

구간 합 
 2차원 구간 합 구하기
 N x N 개의 수가 N x N 크기의 표에 채워짐, (x1,y1) 부터 (x2, y2) 까지 합을 구하는 프로그램
  구간합((x1,y1), (x2,y2)) = Msum(x2,y2)-Msum(x2,y1-1)-Msum(x1-1,y2)+ Msum(x1-1, y1-1)
  누적합
   각 위치마다 누적합을 계산
    Msum(x, y) = Msum(x,y-1)+ Msum(x-1,y)-Msum(x-1,y-1)+ data[x,y] 

'''
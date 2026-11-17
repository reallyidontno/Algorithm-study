"""
대량의 문서에서 특정 string 빠르게 search -> string matching
A[1~n] : text 문자열, P[1~m] : pattern 문자열 m << n

bruteforce search: 글자 하나하나 틀릴 때 마다 비교, O(mn)

KMP O(n)
pattern 문자열에 반복되는 substring이 존재한다면 뒤에서부터 matching하다가 실패시 동일한 substring으로 이동 후, 다시 비교
 ㄴ 패턴내에 일치하는 substring을 미리 계산해서 table을 만들어야 함
비교이동거리 = 일치하는 string 길이 - 일치 prefix 최대 길이
text의 같은 부분을 다시 비교하는 일은 없음 

Boyer-Moore Alg
문자열 비교를 오른쪽에서 왼쪽으로 비교, 불일치시 해당 문자가 패턴 내에 없으면 -> 패턴 길이만큼 이동(BCS or GSS)
BCS: 각 글자별로 패턴의 가장 오른쪽 위치를 저장 후, 패턴에서 불일치 시 해당 문자만큼 이동
GSS: 패턴에서 일치하는 접미부 / 접미부의 접미부 / 암것도 없는 경우에 따라 다르게 이동
 암것도 없는 경우: 패턴 길이 만큼 이동
 else: suffix table을 구해야함. 앞에서 뒤로 1개부터 전체까지 비교하며 일치하는 문자의 개수를 구헤서 suffix table을 만듦.
(시작부터 불일치 시, 1칸만 앞으로 이동)

BCS와 GSS중 더 많이 이동하는 것을 택하여 비교 후 그만큼 이동.
 
"""
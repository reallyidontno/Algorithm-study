# kmp에서 쓰는 table 만드는 코드
def make_kmp_table(pattern):
    m = len(pattern)                                    #pattern의 길이
    border = [-1] * (m+1)                               #결과로 반환 할 리스트를 -1로 m+1개 채움
    i = 0                                               #pattern의 포인터 위치
    j = -1                                              #border의 값 가르키는 변수
    while i< m:                                         
        while j >= 0 and pattern[i] != pattern[j]:
            j = border[j]                               #j값을 이전값으로 되돌림
        i += 1                                          #문자가 일치하거나 j가 -1까지 가면 포인터 +1
        j += 1
        border[i] = j                                   #현 포인터 위치 i의 값에 맞는 길이j를 저장
    return border

# bst 코드
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    # INSERT
    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        # 빈 위치에 새로운 노드 삽입
        if node is None:
            return TreeNode(key)            # 실제 삽입은 여기서 이루어짐

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)  # 재귀적으로 왼쪽 subtree 탐색

        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)    # 재귀적으로 오른쪽 subtree 탐색

        return node        # 중복 key는 삽입하지 않음

    # DELETE
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        # 삭제할 노드가 없는 경우
        if node is None:
            return None

        # 삭제할 key 탐색
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        # 삭제할 노드를 찾은 경우
        else:
            # Case 1: 왼쪽 자식이 없음
            if node.left is None:
                return node.right
            # Case 2: 오른쪽 자식이 없음
            if node.right is None:
                return node.left
            # Case 3: 자식이 두 개인 경우
            successor = self._find_min(node.right)       # 오른쪽 subtree에서 가장 작은 값(successor)을 찾음
            node.key = successor.key                     # successor의 값을 현재 노드로 복사
            node.right = self._delete_recursive(node.right, successor.key)  # successor 노드 삭제
        return node
    
    # Minimum node
    def _find_min(self, node):

        while node.left is not None:
            node = node.left
        return node

    # Inorder Traversal
    def inorder(self):
        self._inorder_recursive(self.root)
        print()

    def _inorder_recursive(self, node):

        if node is not None:
            self._inorder_recursive(node.left)
            print(node.key, end=" ")
            self._inorder_recursive(node.right)

if __name__ == "__main__":
    tree = BST()

    for key in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(key)

    tree.inorder()      # 20 30 40 50 60 70 80

    tree.delete(20)     # 자식 없음
    tree.inorder()      # 30 40 50 60 70 80

    tree.delete(30)     # 자식 하나
    tree.inorder()      # 40 50 60 70 80
   
    tree.delete(50)     # 자식 둘
    tree.inorder()      # 40 60 70 80              

'''
    bst     O(logh) h = height of tree
검색 작업을 효율적으로 하기 위한 자료구조
중위순회하면 오름차순으로 정렬
모든 원소는 유일한 키 값을 가짐
key.left < key < key.right
insert는 leaf에서만
delete는 case1: leaf, case2: child 1개, case3: child 2개
case1: 그냥 삭제, case2: child를 부모와 연결, case3: successor(우측 하위 서브트리 중 가장 작은 값)를 찾아서 삭제

    AVLtree   O(logn)
bf(balance factor) = height(left subtree) - height(right subtree)가 -1, 0, 1이면 균형잡힌 상태
bf가 커지면 왼쪽으로 회전, 작아지면 오른쪽으로 회전

    Red-black tree   O(logn)
모든 노드는 red 또는 black, 루트&리프 노드는 블랙, Red 노드의 자식은 블랙, 모든 리프 노드까지의 경로에 있는 블랙 노드 수는 동일(임의의 path가 다른 어떠한것의 2배 이상이 될 수 없음) 
insert시 red로 삽입(case1: 부모가 red, s도 red, case2-1: 부모가 red, s가 black, 이면서 내가 부모의 오른쪽 자식일경우 case2-2: 부모가 red s가 black, 내가 부모의 왼쪽 자식일 경우)
case1: 부모가 red, s도 red면 부모와 s를 black으로 바꾸고 조부모를 red로 바꿈
case2-1: 부모가 red, s가 black이면 이고 나, 부모, 조부모가 꺾여있으면, 나를 부모 위로 회전, 후에 case2-2로 처리
case2-2: 부모가 red, s가 black이면 이고 나, 부모, 조부모가 일직선이면, 부모, 조부모의 색을 바꾸고 부모를 조부모위로 회전

delete는 red삭제시 문제 X, leaf인 블랙 삭제시 문제 ex) child가 red 1개인 black삭제시 black지우고 red를 블랙으로
leaf인 블랙노드 삭제시 블랙마커(블랙이 부족하단 뜻)로 일단 대체. 마커를 계속 위로 올림(root까지: black노드가 부족시, red까지 red->black)
case A: sibling red, case B: sibling black, both child black, case C: sibling black, nearchild red, farchild black, case D: sibling black, farchild red
Case B: sibling->red, black마커를 계속위로(red만날때까지, red만나면 블랙으로)
Case D: sibling->red, parent, redchild -> black, sibling를 parent위로 회전, 블랙 마커를 조부모부터 시작해서 다시 올림

    B-tree   O(logdn)  d=노드의 자식수      DB 정보 저장에 사용
Searchtree속성 유지, depth 최소화, 최악의 경우 디스크접근횟수 줄임
key = k, branch = k+1
Btree = 균형잡힌 다진검색트리, 루트를 제외한 노드는 k/2~k개의 key를 가짐, 모든 leaf노드는 같은 depth를 가짐
insert는 leaf에서만, delete도 leaf에서만
insert overflow발생시 1. 형제의 도움, 2. 부모의 도움, 3. split
delete x시 x가 leaf가 아니라면 x의 바로 다음 값을 leaf에서 찾아서 x와 바꾸고 leaf에서 삭제, leaf라면 그냥 삭제
delete underflow발생시 1. 형제의 도움, 2. 부모의 도움, 3. 형제와 merge 

    Hash Table   O(1) average
원소가 저장될 자리가 원소에 의해 결정되는 자료구조, 매우빠른 응답, findmin,findmax 지원 X
hash function h(x) / 입력원소가 hash table에 골고루 저장되도록 함, 계산이 간단해야함 -> division method, multiplication method, digits folding
division method: h(x) = x mod m, m은 prime number
multiplication method: h(x) = (m * (xA mod 1), 0< A < 1, m은 주로 2^p
digits folding: string을 ascii code로 바꾸고 값을 다 더함 , 단점: 문자열 길이가 길어지면 충돌 발생 가능성 높음, 해시값이 특정 작은 범위에 몰려 Collision 발생 가능성 높음

collison: hashtable의 한 주소를 두고 2개 이상의 원소가 저장될 때 발생, 해결방법: open addressing, chaining
chaining: linked list를 이용하여 충돌 해결, 장점: delete 용이, 단점: linked list의 공간낭비, linear search 발생
open addressing: 충돌이 발생하면 다른 주소를 찾아서 저장, 장점: 공간낭비 없음, 단점: delete 어려움, clustering 발생
open addressing의 종류: linear probing, quadratic probing, double hashing

linear probing: 충돌이 발생하면 바로 다음 주소를 확인, 단점: primary clustering 발생, linear search time 증가
quadratic probing: 충돌이 발생하면 제곱수만큼 떨어진 주소를 확인, 단점: secondary clustering 발생(이동폭이 규칙적이기 때문에)
double hashing: 두 번째 해시 함수를 사용하여 충돌 해결 hi(x) = (h(x)  + i*f(x))mod m, f(x) = 1 + (x mod n)
자리를 찾은 후 반드시 원하는 값인지 검사 해야 함, 삭제시 deleted marker을 사용해서 표시
hash table의 공간사용률이 70~80%에 이르면 성능저하, -> rehashing
dict는 hashtable 사용, key의 자료형에 따라 hash function다름, collision은 openaddressing

    String Matching Algotithm
text = A[1..n], pattern = P[1..m], m << n

Brute Force: O(nm) pattern의 길이만큼 text를 계속 비교, text의 길이만큼 반복

KMP: 패턴 내에 일치하는 substring미리 계산, table만들어서 jump시 사용, 한번 비교한 text는 다시 비교하지 않음, O(n)
비교이동거리 = 일치하는substring의 길이 - 일치prefix의 길이

Boyer-Moore Alg: 문자열 비교를 뒤에서부터 비교, 불일치시 BadCharacterShift or GoodSuffixShift 중 더 큰값으로 이동
BCS: 불일치 문자가 패턴에 존재하지 않으면 패턴의 길이만큼 이동, 존재하면 불일치 문자가 패턴에서 마지막으로 나타나는 위치까지 이동
GSS: 불일치한 위치의 오른쪽에 있는 suffix가 패턴에 존재하면 그 위치까지 이동, 존재하지 않으면 패턴의 길이만큼 이동, 처음부터 불일치시 1칸만 이동
average < O(n), worst case O(nm)

'''
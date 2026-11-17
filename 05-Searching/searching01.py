"""
BST(Binary Search Tree): 검색 작업을 효율적으로 하기 위한 자료구조, 중위 순회하면 오름차순으로 정렬
모든 원소는 유일한 키값을 갖으며, key.left<key<key.right 이며, 좌우 서브트리도 이진 검색트리이다.
Timecomplexity: o(h) h-> height of tree, balanced tree = O(logn), skewed tree = O(n)   <<= BST의 문제점

Search: 비교한 결과가 같으면 검색 성공, 작으면 왼쪽으로 이동, 크면 오른쪽으로 이동 후 다시 검색.

Insert: 항상 leaf에서 이뤄짐. 

Remove: case1: leaf, case2: child 1개, case3: child 2개
   case1이나 case2인 경우 그냥 삭제/ 삭제후 child와 parent연결
   case3는 삭제될 노드의 우측 하위 서브트리에서 가장작은 값을 가진 노드랑 교환 후, 해당 노드를 삭제

AVL tree: height balanced BST, tree T의 모든 internal node v에 대하여 v의 자식 노드들의 높이 차이가 최대 1 => O(logn)
   bf: 노드의 왼쪽 서브트리에서 오른쪽 서브트리 높이를 뺀 값. -1, 0, 1이면 균형 상태, 보다 커지거나 작아지면 회전을 통해 균형을 맞춰야함.
 left rotation, right rotaition
"""
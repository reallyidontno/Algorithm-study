"""
Red Black Tree 삭제
child가 2개인 경우 -> 오른쪽 subtree의 가장 작은 노드를 옮겨온 후 삭제
삭제노드를 m이라 할 때, m의 자식이 없거나 1개인 경우만 생각 해도 됨. m이 red면 문제X / black이라도 유일한 자식이 black이면 상관X
--> 문제인 경우는 자식이 없는 black을 삭제 할 때.
 ㄴ 해당 경우 black 노드 삭제 후, 블랙 마커(부족한 black 노드 의미)로 대체, 다음 조건 전까지 블랙 마커를 위로 올림
 [1. root 노드까지 2. red 노드까지]

 삭제 형제가 red인 경우(A), 형제가 Black이면서, 두 자식 모두 Black인경우(B), 형제의 far자식이 black인경우(C), 형제의 far자식이 red인경우(D)
case(B): sibling->red, parent <- black 마커, black 마커가 red를 만나면 해당 노드를 black으로
case(D): sibling->red, parent->black, child of sibling->black, left rotate(sibling을 parent위로)

search = insert = delete = min/max = O(logn)


"""
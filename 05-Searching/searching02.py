"""
Red-Black tree : BST with Red/Black nodes
1. 모든 노드는 Red/Black
2. 루트 노드는 Black
3. leaf 노드는 BLack
4. Red노드의 자식은 Black이어야 함
5. Root 부터 leaf 사이에 있는 black노드의 수는 동일 해야함   => 임의의 path가 다른 어떠한 path보다 두 배 이상 길어지지 않는다.

insert: leaf에 red노드로 insert, 부모가 black이면 문제X, 부모가 red면 문제 --> 부모의 색상이랑, 삼촌에 색상에 따라 다름.
p = s = red이면 p, s는 black으로, p^2은 red로
case 2-1, case 2-2 (p는 red, s는 black) -> 잘 돌려가면서 변환하기 

"""
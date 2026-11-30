'''
Graph G = (V, E) V: 정점, E: 간선
Directed G: 방향 O, Undirected G: 방향 X
path: 정점 사이의 길의 수
 simple path: 경로 상의 모든 정점이 서로 다른 경로(간대 또 안가는거)      /       cycle: 처음과 마지막 정점이 같은 단순 경로(a-b-a)
 adjacent: 간선으로 연결된 두 정점         /        completed graph: 간선 수가 최대인 그래프 n개 정점 directed: n(n-1) / undirected: n(n-1)/2

Graph 구현
 Adjacency Matrix (Undirected graph의 AM은 Symmetric)
 Adjacency List (링크드 리스트)

Graph Traversal : Depth First Search, Breadth First Search
 DFS: 시작부터 연결된 작은 노드 순으로 방문(1칸씩 전진하며)
 BFS: 큐 필요, : 전진 할 때마다 크기순으로 큐에 넣고 전진

Minimum Spanning Tree
 Graph 내의 모든 정점을 최소의 비용으로 연결하는 tree  
Kruskal's Alg                                       O(ElogE) or O(ElogV), E:간선의 수 E최대 V^2
a). Graph 내의 모든 간선을 weight에 따라 오름차순으로 sort
b). a)의 차례대로 MST에 추가
c). cycle이 형성되면 안됨
 ㄴ 이를 위해 disjoint set사용 -> 교집합 없게, tree를 이용하여 표현

MST-Kruskal (G, w):         O(E log E)
    MST = {}
    SortedE = Edge E를 weight w 값으로 sort
    for each E(u, v) in SortedE:        // O(|E|)
        if  FindSet(u) != FindSet(v):  // O(log|V|)
            MST.append(E)
            union(u, v)
return MST

Prim's Alg
1) Graph와 MST = { } (빈칸으로 초기화)
2) Graph에서 임의의 정점을 MST의 root node로 설정
3) 각 정점마다 MST로 연결되는 최소비용, 연결정보 유지 (d[v] = 최소비용, tree[v] = 최소비용의 연결정보)
4) 3)의 d값중 최소값 정점을 MST에 추가
5) 새로추가된 정점의 인접 정점의 d, tree값 update
6) 모두 연결될 때까지 4,5 반복

Prim (G(V, E), r) :         O(E log V)
    MST <- { }
    for each u ∈ V :  d[u] <- ∞
    d[r] <- 0      // r : 시작 node
    while (MST != V) :
        u <- (V-MST) 집합 중, d 값이 가장작은node
        MST <- MST U { u }
        for each v ∈ L(u) :  // L(u)는 u의 adjacent한 node 집합
            if v ∈ V- MST and weight(u, v) < d[v] :
                d[v] <- weight(u, v)
                tree[v] <- u
return MST

Dijkstra Alg        (조건: negative cycle이 없는경우 directed graph만 가능)
 ㄴ시작 vertex에서 다른 vertex로 가는 가장 짧은 경로 구하기
1. 각 정점까지의 경로를 무한대로 초기화
2. 시작 정점의 경로 길이를 0으로 초기화
3. 안포함된 정점 중 최소를 선택해서 최단경로에 추가
4. 최단경로에 추가된 정점의 인접 정점들에 대해 update
5. graph내의 모든 정점이 최단경로에 소속될 때까지 3,4 반복 

Dijkstra (G(V, E), r) :         기본 배열사용 O(V^2)    /   우선순위 큐 사용 O(E log V)
    S ← { }
    for each u ∈ V :  d[u] ← ∞
    d[r] ← 0      // r : 시작 node
    while (S != V) :
        u ← (V-S) 집합 중, d 값이 가장작은node
        S ← S U { u }
        for each v ∈ L(u) :  // L(u)는 u의 adjacent한 node 집합
            if v ∈ V- S and d[u]+weight(u, v) < d[v]:
                d[v] ← d[u] + weight(u, v)
                prev[v] ← u
return S
'''
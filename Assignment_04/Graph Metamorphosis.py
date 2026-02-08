class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.adj_list = [[] for _ in range(vertices)]
    def add_edge(self, u, v):
        self.adj_list[u].append(v)
class GraphMatrix:
    def __init__(self, vertices):
        self.V = vertices
        self.adj_matrix = [[0] * vertices for _ in range(vertices)]
    def add_edge(self, u, v):
        self.adj_matrix[u][v] = 1
    def display(self):
        for row in self.adj_matrix:
            print(*row)
# Convert adjacency list to adjacency matrix
def list_to_matrix(graph):
    matrix_graph = GraphMatrix(graph.V)
    for u in range(graph.V):
        for v in graph.adj_list[u]:
            matrix_graph.add_edge(u, v)
    return matrix_graph

V= int(input())
g = Graph(V)
for i in range(V):
    data = list(map(int, input().split()))
    k = data[0]
    for v in data[1:]:
        g.add_edge(i, v)

matrix_g = list_to_matrix(g)
matrix_g.display() 
    
from collections import deque, defaultdict


class MaxFlow:
    def __init__(self, graph, capacity):
        self.graph = graph
        self.capacity = capacity
        self.flow = defaultdict(lambda: defaultdict(int))

    def bfs(self, s, t, parent):
        visited = set()
        queue = deque([s])
        visited.add(s)
        while queue:
            u = queue.popleft()
            for v in self.graph[u]:
                if v not in visited and self.capacity[u][v] - self.flow[u][v] > 0:
                    visited.add(v)
                    parent[v] = u
                    if v == t:
                        return True
                    queue.append(v)
        return False

    def edmonds_karp(self, source, sink):
        parent = {}
        max_flow = 0
        while self.bfs(source, sink, parent):
            path_flow = float('inf')
            s = sink
            while s != source:
                path_flow = min(path_flow, self.capacity[parent[s]][s] - self.flow[parent[s]][s])
                s = parent[s]
            max_flow += path_flow
            v = sink
            while v != source:
                u = parent[v]
                self.flow[u][v] += path_flow
                self.flow[v][u] -= path_flow
                v = parent[v]
        return max_flow, self.flow


nodes = ['Source', 'T1', 'T2', 'S1', 'S2', 'S3', 'S4'] + [f'M{i}' for i in range(1, 15)] + ['Sink']
graph = defaultdict(list)
capacity = defaultdict(lambda: defaultdict(int))


def add_edge(u, v, cap):
    graph[u].append(v)
    graph[v].append(u)
    capacity[u][v] = cap


# Джерело до терміналів
add_edge('Source', 'T1', 999)
add_edge('Source', 'T2', 999)

# Термінали до складів
add_edge('T1', 'S1', 25)
add_edge('T1', 'S2', 20)
add_edge('T1', 'S3', 15)
add_edge('T1', 'S4', 10)
add_edge('T2', 'S1', 30)
add_edge('T2', 'S2', 25)
add_edge('T2', 'S3', 20)
add_edge('T2', 'S4', 15)

# Склади до магазинів
add_edge('S1', 'M1', 10)
add_edge('S1', 'M2', 5)
add_edge('S1', 'M3', 10)
add_edge('S2', 'M4', 10)
add_edge('S2', 'M5', 5)
add_edge('S2', 'M6', 10)
add_edge('S3', 'M7', 10)
add_edge('S3', 'M8', 5)
add_edge('S3', 'M9', 10)
add_edge('S4', 'M10', 10)
add_edge('S4', 'M11', 5)
add_edge('S4', 'M12', 10)
add_edge('S4', 'M13', 10)
add_edge('S4', 'M14', 5)

# Магазини до стоку
for i in range(1, 15):
    add_edge(f'M{i}', 'Sink', 999)

# Запуск алгоритму
mf = MaxFlow(graph, capacity)
max_flow_value, flow_result = mf.edmonds_karp('Source', 'Sink')

# Таблиця
print("{:<10} {:<10} {:<20}".format("Термінал", "Магазин", "Фактичний Потік (од.)"))
for terminal in ['T1', 'T2']:
    for warehouse in graph[terminal]:
        for store in graph[warehouse]:
            if store.startswith('M'):
                flow_value = flow_result[warehouse][store]
                if flow_value > 0:
                    print("{:<10} {:<10} {:<20}".format(terminal, store, flow_value))

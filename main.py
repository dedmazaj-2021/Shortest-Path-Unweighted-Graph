from collections import deque

def find_shortest_path(N, matrix, start, end):
    # Если начальная и конечная вершины совпадают
    if start == end:
        return 0, []
    
    # Массив для отслеживания посещенных вершин и восстановления пути
    visited = [False] * (N + 1)
    parent = [-1] * (N + 1)
    
    # Очередь для BFS
    queue = deque([start])
    visited[start] = True
    
    while queue:
        current = queue.popleft()
        
        # Проверяем всех соседей
        for neighbor in range(1, N + 1):
            # Если есть ребро и вершина не посещена
            if matrix[current-1][neighbor-1] == 1 and not visited[neighbor]:
                visited[neighbor] = True
                parent[neighbor] = current
                
                # Если нашли целевую вершину
                if neighbor == end:
                    # Восстанавливаем путь
                    path = []
                    node = end
                    while node != -1:
                        path.append(node)
                        node = parent[node]
                    path.reverse()
                    return len(path) - 1, path
                
                queue.append(neighbor)
    
    # Путь не найден
    return -1, []

def main():
    # Читаем количество вершин
    N = int(input())
    
    # Читаем матрицу смежности
    matrix = []
    for _ in range(N):
        row = list(map(int, input().split()))
        matrix.append(row)
    
    # Читаем начальную и конечную вершины
    s, e = map(int, input().split())
    
    # Находим кратчайший путь
    length, path = find_shortest_path(N, matrix, s, e)
    
    # Выводим результат
    if length == -1:
        print(-1)
    else:
        print(length)
        if length > 0:
            print(' '.join(map(str, path)))

if __name__ == "__main__":
    main()

from collections import deque

pambujan_graph = {
    "Pambujan Municipal Hall": ["San Juan Bautista Church", "Pambujan Rural Health Unit", "Del Rosario Street Intersection"],
    "San Juan Bautista Church": ["Pambujan Municipal Hall", "Poblacion Plaza", "Pambujan Public Market"],
    "Pambujan I Central Elementary School": ["Del Rosario Street Intersection", "Pambujan National High School"],
    "Pambujan National High School": ["Pambujan I Central Elementary School", "Pambujan Sports Arena"],
    "Pambujan Rural Health Unit": ["Pambujan Municipal Hall", "Municipal Circuit Trial Court Building"],
    "Pambujan Public Market": ["San Juan Bautista Church", "Municipal Auditorium"],
    "Municipal Auditorium": ["Pambujan Public Market", "Pambujan Heritage Museum"],
    "Pambujan Heritage Museum": ["Municipal Auditorium", "Pambujan Sports Arena"],
    "Welcome Rotunda": ["Del Rosario Street Intersection", "Paninirongan Beach"],
    "Paninirongan Beach": ["Welcome Rotunda", "Caohagan Island Port"],
    "Caohagan Island Port": ["Paninirongan Beach"],
    "Poblacion Plaza": ["San Juan Bautista Church", "Pambujan Sports Arena"],
    "Municipal Circuit Trial Court Building": ["Pambujan Rural Health Unit"],
    "Pambujan Sports Arena": ["Pambujan National High School", "Pambujan Heritage Museum", "Poblacion Plaza"],
    "Del Rosario Street Intersection": ["Pambujan Municipal Hall", "Pambujan I Central Elementary School", "Welcome Rotunda"]
}

def bfs_route(graph, start, destination):
    queue = deque([[start]])
    visited = set([start])
    
    while queue:
        current_path = queue.popleft()
        current_node = current_path[-1]
        
        if current_node == destination:
            return current_path
        
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = list(current_path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None

def dfs_route(graph, start, destination, visited=None, path=None):
    if visited is None:
        visited = set()
    if path is None:
        path = []
    
    visited.add(start)
    path.append(start)
    
    if start == destination:
        return path
    
    for neighbor in graph[start]:
        if neighbor not in visited:
            result = dfs_route(graph, neighbor, destination, visited, path)
            if result is not None:
                return result
    
    path.pop()
    return None

def main():
    print("===== PAMBUJAN, NORTHERN SAMAR ROUTE FINDER =====")
    print("\nAvailable Pambujan Locations:")
    for location in sorted(pambujan_graph.keys()):
        print(f"- {location}")
    
    start_point = input("\nEnter Starting Point: ").strip()
    destination = input("Enter Destination: ").strip()
    
    if start_point not in pambujan_graph:
        print(f"\nERROR: '{start_point}' is not a known location in Pambujan!")
        return
    if destination not in pambujan_graph:
        print(f"\nERROR: '{destination}' is not a known location in Pambujan!")
        return
    
    print("\nChoose an Algorithm:")
    print("1. BFS (Shortest Route / Fewest Roads)")
    print("2. DFS (Any Valid Route)")
    choice = input("> ").strip()
    
    route = None
    if choice == "1":
        route = bfs_route(pambujan_graph, start_point, destination)
    elif choice == "2":
        route = dfs_route(pambujan_graph, start_point, destination)
    else:
        print("\nERROR: Invalid algorithm selection!")
        return
    
    if route is not None:
        print("\nROUTE FOUND:")
        print(" -> ".join(route))
    else:
        print("\nNO ROUTE EXISTS between these two locations!")

if __name__ == "__main__":
    main()

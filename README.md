# Pambujan, Northern Samar Municipality Route Finder
## Group Project Submission

## Team Members
- Navaroza, Ryan Stanly A.
- Arpon, Jamaica B.
- Turla, Chris Diane
- Notarte, Menard

## Project Description
This is a Python console application that models the Poblacion of Pambujan, Northern Samar as an undirected graph. Users can select a starting location and a destination, then choose either BFS or DFS to find a valid travel route.

## Graph Model
The graph contains **15 real landmarks of Pambujan** as nodes, and simplified road connections as edges.

> **Assumption:** The graph is unweighted. Every direct road connection is treated equally. This is only a simplified model and does not represent exact real‑world distances.

## Algorithms Implemented
1. **BFS (Breadth‑First Search)**
    - Explores all neighboring nodes level by level.
    - Guarantees the route with the **fewest edges (shortest path)** for unweighted graphs.
2. **DFS (Depth‑First Search)**
    - Follows one path all the way forward before backtracking.
    - Finds any valid discovered route, but **does NOT guarantee the shortest route**.

## How to Run
1. Open the file `pambujan_route_finder.py` in any Python IDE or text editor.
2. Run the Python script.
3. Follow the console prompts to select your starting point, destination, and algorithm.

## Test Cases
1. **Valid BFS shortest route:** Pambujan Municipal Hall → Paninirongan Beach
2. **Valid DFS alternative route:** Pambujan Municipal Hall → Pambujan Public Market → Pambujan Sports Arena
3. **Invalid location input:** User enters a place that is not on the list
4. **No possible route scenario:** Disconnected locations

## 📋 Team Contribution Record

**Navaroza, Ryan Stanly A.**
- Researched real landmarks and places located in Pambujan, Northern Samar
- Selected and listed the 15 official locations (nodes) for the graph
- Planned and created all the road connections (edges / adjacency list)
- Wrote the project’s map description, model explanation, and simplification assumptions for the documentation
- Verified that there were enough connections so BFS and DFS could explore different possible routes

**Arpon, Jamaica B.**
- Coded the complete BFS (Breadth‑First Search) pathfinding algorithm from scratch
- Coded the complete DFS (Depth‑First Search) pathfinding algorithm from scratch
- Studied and confirmed that BFS finds the shortest route (fewest edges)
- Studied and confirmed that DFS finds any valid route and is NOT guaranteed to be the shortest
- Tested the algorithm logic separately before connecting it to the user interface

**Turla, Chris Diane**
- Designed and built the entire console user interface
- Programmed the display that lists all available locations
- Coded the user input prompts for the starting point, destination, and algorithm selection
- Created all input validation and error messages for unknown locations and invalid algorithm choices
- Formatted the final clean route output that the program displays to the user

**Notarte, Menard**
- Created the team’s GitHub repository and added all team members as collaborators
- Organized the project files inside the repository
- Performed all the test cases: valid BFS routes, valid DFS routes, invalid locations, and checking for disconnected places
- Compiled, wrote, and finished the complete README.md file
- Prepared all the final materials for the course submission

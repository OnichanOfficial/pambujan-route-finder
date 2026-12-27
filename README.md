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

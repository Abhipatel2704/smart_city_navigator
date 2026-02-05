import heapq
import math
import networkx as nx
import time

def heuristic(graph, node1, node2):
    """Euclidean distance heuristic for A* algorithm"""
    x1, y1 = graph.nodes[node1]['x'], graph.nodes[node1]['y']
    x2, y2 = graph.nodes[node2]['x'], graph.nodes[node2]['y']
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

def calculate_path_length(graph, path):
    """Calculates total distance in Kilometers with enhanced precision"""
    if not path or len(path) < 2:
        return 0.0
    
    total_length = 0.0
    for i in range(len(path) - 1):
        u, v = path[i], path[i+1]
        edge_data = graph.get_edge_data(u, v)
        if edge_data:
            # Handle multiple edges between nodes
            if isinstance(edge_data, dict):
                if 0 in edge_data:  # Single edge case
                    length = edge_data[0].get('length', 0)
                else:  # Multiple edges case
                    length = min([data.get('length', 0) for data in edge_data.values()])
            else:
                length = edge_data.get('length', 0)
            total_length += length
            
    return round(total_length / 1000, 3)  # Convert to KM with higher precision

def run_algorithm(graph, start_node, end_node, algo_type):
    """Enhanced algorithm runner with better error handling and performance tracking"""
    path = []
    start_time = time.time()
    
    try:
        if algo_type == 'dijkstra':
            path = nx.shortest_path(graph, start_node, end_node, weight='length')
            
        elif algo_type == 'astar':
            path = nx.astar_path(
                graph, start_node, end_node, 
                heuristic=lambda u, v: heuristic(graph, u, v), 
                weight='length'
            )

        elif algo_type == 'bfs':
            # BFS finds path with fewest nodes (unweighted)
            path = nx.shortest_path(graph, start_node, end_node)
            
        elif algo_type == 'dfs':
            # DFS implementation with path tracking
            try:
                # Use simple path for DFS as it's more reliable
                all_paths = list(nx.all_simple_paths(graph, start_node, end_node, cutoff=50))
                if all_paths:
                    path = all_paths[0]  # Take first found path
                else:
                    path = []
            except (nx.NetworkXNoPath, nx.NetworkXError):
                path = []
                
        else:
            raise ValueError(f"Unknown algorithm: {algo_type}")
            
    except nx.NetworkXNoPath:
        print(f"⚠️ No path found between nodes {start_node} and {end_node}")
        path = []
    except Exception as e:
        print(f"❌ Algorithm error ({algo_type}): {e}")
        path = []
    
    # Calculate metrics
    distance = calculate_path_length(graph, path)
    execution_time = time.time() - start_time
    
    print(f"🔍 {algo_type.upper()}: {len(path)} nodes, {distance}km, {execution_time*1000:.1f}ms")
    
    return path, distance
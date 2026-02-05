from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import osmnx as ox
import time
from .graph_loader import get_graph, clear_cache as clear_graph_cache
from .algorithms import run_algorithm

def map_view(request):
    return render(request, 'map.html')

@csrf_exempt
def get_shortest_path(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            start_coords = (data['start_lat'], data['start_lon'])
            end_coords = (data['end_lat'], data['end_lon'])
            algo_choice = data.get('algorithm', 'dijkstra')
            city_name = data.get('city', 'Ahmedabad, India')

            print(f"🔹 Request: {algo_choice} from {start_coords} to {end_coords}")
            start_time = time.time()

            # 1. Load Graph
            G = get_graph(city_name)
            graph_load_time = time.time() - start_time
            
            # 2. Find Nearest Intersections
            node_search_start = time.time()
            start_node = ox.distance.nearest_nodes(G, start_coords[1], start_coords[0])
            end_node = ox.distance.nearest_nodes(G, end_coords[1], end_coords[0])
            node_search_time = time.time() - node_search_start
            
            # 3. Run Selected Algorithm
            algo_start = time.time()
            path_nodes, total_km = run_algorithm(G, start_node, end_node, algo_choice)
            algo_time = time.time() - algo_start
            
            # 4. Prepare Response
            path_coords = []
            for node in path_nodes:
                point = G.nodes[node]
                path_coords.append([point['y'], point['x']])
            
            total_time = time.time() - start_time
            
            # Enhanced response with performance metrics
            response_data = {
                'path': path_coords, 
                'distance': total_km,
                'nodes_count': len(path_nodes),
                'success': True,
                'performance': {
                    'total_time': round(total_time * 1000, 2),  # ms
                    'graph_load_time': round(graph_load_time * 1000, 2),
                    'node_search_time': round(node_search_time * 1000, 2),
                    'algorithm_time': round(algo_time * 1000, 2),
                    'graph_nodes': G.number_of_nodes(),
                    'graph_edges': G.number_of_edges()
                },
                'algorithm_info': {
                    'name': algo_choice,
                    'optimal': algo_choice in ['dijkstra', 'astar'],
                    'heuristic': algo_choice == 'astar'
                }
            }
            
            print(f"✅ Path found: {total_km}km, {len(path_nodes)} nodes, {total_time*1000:.1f}ms")
            return JsonResponse(response_data)
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return JsonResponse({
                'success': False, 
                'error': str(e),
                'error_type': type(e).__name__
            })
            
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@csrf_exempt
def compare_algorithms(request):
    """Compare all algorithms for the same route"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            start_coords = (data['start_lat'], data['start_lon'])
            end_coords = (data['end_lat'], data['end_lon'])
            city_name = data.get('city', 'Ahmedabad, India')
            
            algorithms = ['dijkstra', 'astar', 'bfs', 'dfs']
            results = {}
            
            # Load graph once
            G = get_graph(city_name)
            start_node = ox.distance.nearest_nodes(G, start_coords[1], start_coords[0])
            end_node = ox.distance.nearest_nodes(G, end_coords[1], end_coords[0])
            
            # Run each algorithm
            for algo in algorithms:
                start_time = time.time()
                path_nodes, distance = run_algorithm(G, start_node, end_node, algo)
                execution_time = time.time() - start_time
                
                results[algo] = {
                    'distance': distance,
                    'nodes_count': len(path_nodes),
                    'execution_time': round(execution_time * 1000, 2),
                    'path_found': len(path_nodes) > 0
                }
            
            return JsonResponse({
                'success': True,
                'results': results,
                'graph_info': {
                    'nodes': G.number_of_nodes(),
                    'edges': G.number_of_edges()
                }
            })
            
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@csrf_exempt
def clear_cache(request):
    """Clear all cached graph data"""
    try:
        clear_graph_cache()
        return JsonResponse({'success': True, 'message': 'Cache cleared successfully'})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})
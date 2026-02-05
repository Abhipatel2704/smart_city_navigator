import osmnx as ox
import os
import pickle
import hashlib
from pathlib import Path

# Global cache for loaded graphs
city_graphs = {}
CACHE_DIR = Path('cache')

def get_cache_filename(city_name):
    """Generate a cache filename based on city name"""
    city_hash = hashlib.md5(city_name.encode()).hexdigest()
    return CACHE_DIR / f"{city_hash}.pkl"

def save_graph_to_cache(graph, city_name):
    """Save graph to disk cache"""
    try:
        CACHE_DIR.mkdir(exist_ok=True)
        cache_file = get_cache_filename(city_name)
        with open(cache_file, 'wb') as f:
            pickle.dump(graph, f)
        print(f"💾 Graph cached to {cache_file}")
    except Exception as e:
        print(f"⚠️ Failed to cache graph: {e}")

def load_graph_from_cache(city_name):
    """Load graph from disk cache"""
    try:
        cache_file = get_cache_filename(city_name)
        if cache_file.exists():
            with open(cache_file, 'rb') as f:
                graph = pickle.load(f)
            print(f"💼 Loaded graph from cache: {cache_file}")
            return graph
    except Exception as e:
        print(f"⚠️ Failed to load cached graph: {e}")
    return None

def get_graph(city_name="Ahmedabad, India"):
    """Enhanced graph loader with multi-level caching"""
    # Level 1: Memory cache
    if city_name in city_graphs:
        print(f"⚡ Using cached graph for {city_name}")
        return city_graphs[city_name]
    
    # Level 2: Disk cache
    cached_graph = load_graph_from_cache(city_name)
    if cached_graph is not None:
        city_graphs[city_name] = cached_graph
        return cached_graph
    
    # Level 3: Download from OSM
    print(f"📥 Downloading map data for {city_name} (This may take a moment...)")
    
    try:
        # Download road network
        city_graph = ox.graph_from_place(
            city_name, 
            network_type='drive',
            simplify=True
        )
        
        # Enhance graph with additional data
        print("🔧 Processing graph data...")
        city_graph = ox.add_edge_speeds(city_graph)
        city_graph = ox.add_edge_travel_times(city_graph)
        
        # Cache the processed graph
        city_graphs[city_name] = city_graph
        save_graph_to_cache(city_graph, city_name)
        
        # Print graph statistics
        nodes = city_graph.number_of_nodes()
        edges = city_graph.number_of_edges()
        print(f"✅ Graph loaded: {nodes:,} nodes, {edges:,} edges")
        
        return city_graph
        
    except Exception as e:
        print(f"❌ Failed to load graph for {city_name}: {e}")
        raise Exception(f"Could not load map data for {city_name}. Please check the city name and try again.")

def clear_cache():
    """Clear all cached graphs"""
    global city_graphs
    city_graphs.clear()
    
    # Clear disk cache
    if CACHE_DIR.exists():
        for cache_file in CACHE_DIR.glob("*.pkl"):
            try:
                cache_file.unlink()
                print(f"🗑️ Removed {cache_file}")
            except Exception as e:
                print(f"⚠️ Failed to remove {cache_file}: {e}")
    
    print("🧹 Cache cleared successfully")
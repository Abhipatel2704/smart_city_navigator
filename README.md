# 🗺️ Smart City Navigator

An advanced pathfinding application that demonstrates various graph algorithms for route optimization in real-world city networks using OpenStreetMap data.

## ✨ Features

### 🎯 Core Functionality
- **Real-time Route Planning**: Find optimal paths between any two points in a city
- **Multiple Algorithms**: Compare Dijkstra's, A*, BFS, and DFS algorithms
- **Interactive Map**: Click-to-select locations with drag-and-drop markers
- **Performance Analytics**: Detailed metrics for algorithm comparison

### 🎨 Enhanced UI/UX
- **Modern Material Design**: Clean, responsive interface with smooth animations
- **Algorithm Comparison**: Visual cards showing algorithm characteristics
- **Real-time Feedback**: Loading states, notifications, and progress indicators
- **Multiple Map Layers**: OpenStreetMap, Satellite, and Dark themes
- **Mobile Responsive**: Works seamlessly on desktop and mobile devices

### ⚡ Performance Features
- **Multi-level Caching**: Memory + disk caching for faster subsequent requests
- **Optimized Graph Processing**: Enhanced OSMnx integration with performance tracking
- **Background Processing**: Non-blocking route calculations
- **Error Handling**: Robust error management with user-friendly messages

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   cd SmartCityNavigator
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

4. **Start the development server**
   ```bash
   python manage.py runserver
   ```

5. **Open your browser**
   Navigate to `http://localhost:8000`

## 🎮 How to Use

### Basic Navigation
1. **Select City**: Enter your desired city in the location settings
2. **Set Start Point**: Click the green pin button and click on the map, or type an address
3. **Set Destination**: Click the red flag button and select your destination
4. **Choose Algorithm**: Select from the available pathfinding algorithms
5. **Find Route**: Click "Find Optimal Route" to calculate the path

### Algorithm Options

| Algorithm | Best For | Characteristics |
|-----------|----------|----------------|
| **Dijkstra's** | Most accurate shortest path | Guaranteed optimal, explores uniformly |
| **A* Search** | Fastest pathfinding | Heuristic-guided, optimal with good performance |
| **Breadth-First** | Fewest intersections | Unweighted, finds path with minimum nodes |
| **Depth-First** | Exploration | May find longer paths, good for analysis |

### Advanced Features
- **Drag Markers**: Adjust start/end points by dragging markers
- **Map Controls**: Toggle fullscreen, center map, change layers
- **Performance Metrics**: View detailed timing and graph statistics
- **Route History**: Track and compare multiple route calculations

## 🏗️ Architecture

### Backend (Django)
- **Views**: Handle API requests and serve the main interface
- **Algorithms**: Implement pathfinding algorithms with performance tracking
- **Graph Loader**: Manage OSM data loading and caching
- **Caching System**: Multi-level caching for optimal performance

### Frontend (Vanilla JS + Leaflet)
- **Interactive Map**: Leaflet.js for map rendering and interaction
- **Modern UI**: CSS3 with animations and responsive design
- **Real-time Updates**: Async/await for smooth user experience
- **Error Handling**: User-friendly error messages and notifications

### Data Flow
1. User selects locations on the interactive map
2. Frontend sends coordinates and algorithm choice to Django backend
3. Backend loads/caches city graph data from OpenStreetMap
4. Selected algorithm calculates optimal path
5. Results returned with performance metrics
6. Frontend renders path on map with animations

## 📊 Performance Optimizations

- **Graph Caching**: Persistent storage of processed city graphs
- **Memory Management**: Efficient handling of large graph datasets
- **Async Processing**: Non-blocking route calculations
- **Optimized Algorithms**: Enhanced implementations with early termination
- **Compressed Responses**: Minimal data transfer for better performance

## 🛠️ Development

### Project Structure
```
SmartCityNavigator/
├── backend/                 # Django project settings
├── pathfinder/             # Main application
│   ├── templates/          # HTML templates
│   ├── algorithms.py       # Pathfinding implementations
│   ├── graph_loader.py     # OSM data management
│   ├── views.py           # API endpoints
│   └── urls.py            # URL routing
├── cache/                  # Graph cache directory
├── requirements.txt        # Python dependencies
└── manage.py              # Django management script
```

### API Endpoints
- `GET /` - Main application interface
- `POST /api/get_path/` - Calculate route with selected algorithm
- `POST /api/compare_algorithms/` - Compare all algorithms for same route
- `POST /api/clear_cache/` - Clear cached graph data

## 🔧 Configuration

### City Selection
The application supports any city available in OpenStreetMap. Popular options:
- Ahmedabad, India (default)
- New York, USA
- London, UK
- Tokyo, Japan
- Any city with good OSM coverage

### Performance Tuning
- Adjust cache directory in `graph_loader.py`
- Modify algorithm timeouts for large cities
- Configure OSMnx settings for specific regions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **OpenStreetMap**: For providing free, open geographic data
- **OSMnx**: For excellent Python tools for street network analysis
- **NetworkX**: For graph algorithms and data structures
- **Leaflet.js**: For interactive map functionality
- **Django**: For the robust web framework

## 📞 Support

If you encounter any issues or have questions:
1. Check the existing issues on GitHub
2. Create a new issue with detailed description
3. Include error messages and steps to reproduce

---

**Made with ❤️ for learning and exploring graph algorithms in real-world applications**
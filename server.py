from fastapi import FastAPI, File, UploadFile, HTTPException
from typing_extensions import Annotated
import uvicorn
import json
import numpy as np
from utils import *
from dijkstra import dijkstra

# create FastAPI app
app = FastAPI()

# global variable for active graph
active_graph = None

@app.get("/")
async def root():
    return {"message": "Welcome to the Shortest Path Solver!"}


@app.post("/upload_graph_json/")
async def create_upload_file(file: UploadFile):
    global active_graph
    
    # Check if file is a JSON file
    if file.filename is None or not file.filename.endswith('.json'):
        return {"Upload Error": "Invalid file type"}
    
    try:
        # Create graph from JSON file
        active_graph = create_graph_from_json(file)
        return {"Upload Success": file.filename}
    except Exception as e:
        return {"Upload Error": f"Failed to process file: {str(e)}"}


@app.get("/solve_shortest_path/start_node_id={start_node_id}&end_node_id={end_node_id}")
async def get_shortest_path(start_node_id: str, end_node_id: str):
    global active_graph
    
    # Check if graph has been uploaded
    if active_graph is None:
        return {"Solver Error": "No active graph, please upload a graph first."}
    
    # Check if start and end node IDs exist
    if start_node_id not in active_graph.nodes:
        return {"Solver Error": "Invalid start or end node ID."}
    if end_node_id not in active_graph.nodes:
        return {"Solver Error": "Invalid start or end node ID."}
    
    # Get the start node
    start_node = active_graph.nodes[start_node_id]
    
    # Run Dijkstra's algorithm
    dijkstra(active_graph, start_node)
    
    # Get the end node
    end_node = active_graph.nodes[end_node_id]
    
    # Reconstruct the path from end to start
    path = []
    current_node = end_node
    
    # Trace back using prev pointers
    while current_node is not None:
        path.append(current_node.id)
        current_node = current_node.prev
    
    # Reverse to get path from start to end
    path.reverse()
    
    # Check if path exists (if end_node.dist is still infinity, no path exists)
    # Also verify that the path actually starts from start_node_id
    if end_node.dist == np.inf or (len(path) > 0 and path[0] != start_node_id):
        return {
            "shortest_path": None,
            "total_distance": None
        }
    
    return {
        "shortest_path": path,
        "total_distance": float(end_node.dist)
    }

if __name__ == "__main__":
    print("Server is running at http://localhost:8080")
    uvicorn.run(app, host="0.0.0.0", port=8080)
    
# Git Commit Procedure & Testing Guide

## Step 1: Commit Your Changes

### 1. Stage your changes
```bash
git add server.py
```

### 2. Commit with a descriptive message
```bash
git commit -m "Implement upload_graph_json and solve_shortest_path endpoints"
```

### 3. Push to remote (if needed)
```bash
git push origin main
```

## Step 2: Test the API and Take Screenshots

### Start the Server
```bash
python server.py
```
The server will run at `http://localhost:8080`

### Testing upload_graph_json API

#### Screenshot 1: Success Case
1. Open your browser or use a tool like Postman/curl
2. Go to `http://localhost:8080/docs` (FastAPI auto-generated docs)
3. Or use curl:
   ```bash
   curl -X POST "http://localhost:8080/upload_graph_json/" \
        -H "accept: application/json" \
        -H "Content-Type: multipart/form-data" \
        -F "file=@graph0.json"
   ```
4. Expected response: `{"Upload Success": "graph0.json"}`
5. **Take a screenshot** of the successful response

#### Screenshot 2: Failure Case (Non-JSON file)
1. Create a test file (e.g., `test.txt` with content "hello")
2. Upload it using:
   ```bash
   curl -X POST "http://localhost:8080/upload_graph_json/" \
        -H "accept: application/json" \
        -H "Content-Type: multipart/form-data" \
        -F "file=@test.txt"
   ```
3. Expected response: `{"Upload Error": "Invalid file type"}`
4. **Take a screenshot** of the error response

### Testing solve_shortest_path API

#### Screenshot 3: Error Case 1 - No graph uploaded
1. Restart the server (to clear active_graph)
2. Call the endpoint without uploading a graph first:
   ```bash
   curl "http://localhost:8080/solve_shortest_path/start_node_id=0&end_node_id=4"
   ```
3. Expected response: `{"Solver Error": "No active graph, please upload a graph first."}`
4. **Take a screenshot**

#### Screenshot 4: Error Case 2 - Invalid node ID
1. First upload a graph (use graph0.json)
2. Then call with invalid node ID:
   ```bash
   curl "http://localhost:8080/solve_shortest_path/start_node_id=999&end_node_id=4"
   ```
3. Expected response: `{"Solver Error": "Invalid start or end node ID."}`
4. **Take a screenshot**

#### Screenshot 5: Success Case - Valid path
1. Upload graph0.json first
2. Call with valid node IDs:
   ```bash
   curl "http://localhost:8080/solve_shortest_path/start_node_id=0&end_node_id=4"
   ```
3. Expected response: 
   ```json
   {
       "shortest_path": ["0", "1", "3", "4"],
       "total_distance": 3.0
   }
   ```
4. **Take a screenshot**

## Using FastAPI Interactive Docs (Recommended)

1. Start the server: `python server.py`
2. Open browser: `http://localhost:8080/docs`
3. You can test all endpoints interactively and take screenshots directly from the browser

## Alternative: Using Postman

1. Import the API endpoints
2. Test each case
3. Take screenshots of the responses


"""
A2A HTTP/JSON-RPC Server

This module implements an HTTP server using http.server.BaseHTTPRequestHandler
that provides A2A protocol endpoints via JSON-RPC 2.0.

Endpoints:
- GET /.well-known/agent.json: Agent Card (§2)
- POST /: JSON-RPC methods for task management (§3.1.1-3.1.4)
"""

import json
import http.server
import socketserver
from urllib.parse import urlparse
from .task_manager import TaskManager

# Create a single shared TaskManager instance
task_manager = TaskManager()


class A2ARequestHandler(http.server.BaseHTTPRequestHandler):
    """
    HTTP request handler for A2A protocol endpoints.
    
    Handles both the Agent Card endpoint and JSON-RPC task management methods.
    """
    
    def do_GET(self):
        """Handle GET requests for Agent Card endpoint."""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == "/.well-known/agent.json":
            self._handle_agent_card()
        else:
            self._send_404()
    
    def do_POST(self):
        """Handle POST requests for JSON-RPC endpoints."""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == "/":
            self._handle_jsonrpc()
        else:
            self._send_404()
    
    def _handle_agent_card(self):
        """Return the Agent Card JSON as specified in A2A §2."""
        agent_card = {
            "name": "A2A Greeting-Calculation Demo",
            "description": "An agent that greets the user and performs addition via a 3-agent pipeline.",
            "url": "http://localhost:8000/",
            "version": "1.0.0",
            "capabilities": {
                "streaming": False,
                "pushNotifications": False,
                "stateTransitionHistory": False
            },
            "skills": [
                {
                    "id": "greeting_calculation",
                    "name": "Greeting and Calculation",
                    "description": "Accepts two numbers, greets the user, adds them, and returns a summary.",
                    "inputModes": ["text"],
                    "outputModes": ["text"],
                    "examples": ["3 5", "10 20"]
                }
            ]
        }
        
        response_data = json.dumps(agent_card, indent=2)
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(response_data)))
        self.end_headers()
        self.wfile.write(response_data.encode('utf-8'))
    
    def _handle_jsonrpc(self):
        """Handle JSON-RPC 2.0 requests for task management."""
        try:
            # Read request body
            content_length = int(self.headers.get('Content-Length', 0))
            request_data = self.rfile.read(content_length).decode('utf-8')
            
            # Parse JSON-RPC request
            try:
                request = json.loads(request_data)
            except json.JSONDecodeError:
                self._send_jsonrpc_error(None, -32700, "Parse error")
                return
            
            # Validate JSON-RPC format
            if not isinstance(request, dict) or request.get("jsonrpc") != "2.0":
                self._send_jsonrpc_error(request.get("id"), -32600, "Invalid Request")
                return
            
            method = request.get("method")
            params = request.get("params", {})
            request_id = request.get("id")
            
            # Route to method handlers
            if method == "tasks/send":
                result = self._handle_tasks_send(params)
                self._send_jsonrpc_response(request_id, result)
                
            elif method == "tasks/get":
                result = self._handle_tasks_get(params)
                if result is None:
                    self._send_jsonrpc_error(request_id, -32001, "Task not found")
                else:
                    self._send_jsonrpc_response(request_id, result)
                    
            elif method == "tasks/cancel":
                result = self._handle_tasks_cancel(params)
                if result is None:
                    self._send_jsonrpc_error(request_id, -32001, "Task not found")
                else:
                    self._send_jsonrpc_response(request_id, result)
                    
            elif method == "tasks/list":
                result = self._handle_tasks_list(params)
                self._send_jsonrpc_response(request_id, result)
                
            else:
                self._send_jsonrpc_error(request_id, -32601, "Method not found")
                
        except Exception as e:
            self._send_jsonrpc_error(None, -32603, "Internal error")
    
    def _handle_tasks_send(self, params):
        """Handle tasks/send method - create and run workflow."""
        message = params.get("message")
        if not message:
            raise ValueError("Missing message parameter")
        
        # Create task
        task = task_manager.create_task(message)
        
        # Run workflow
        task = task_manager.run_workflow(task["id"])
        
        return task
    
    def _handle_tasks_get(self, params):
        """Handle tasks/get method - retrieve task by ID."""
        task_id = params.get("id")
        if not task_id:
            return None
        
        return task_manager.get_task(task_id)
    
    def _handle_tasks_cancel(self, params):
        """Handle tasks/cancel method - cancel task by ID."""
        task_id = params.get("id")
        if not task_id:
            return None
        
        return task_manager.cancel_task(task_id)
    
    def _handle_tasks_list(self, params):
        """Handle tasks/list method - return all tasks."""
        return task_manager.list_tasks()
    
    def _send_jsonrpc_response(self, request_id, result):
        """Send successful JSON-RPC 2.0 response."""
        response = {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": result
        }
        
        response_data = json.dumps(response)
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(response_data)))
        self.end_headers()
        self.wfile.write(response_data.encode('utf-8'))
    
    def _send_jsonrpc_error(self, request_id, code, message):
        """Send JSON-RPC 2.0 error response."""
        response = {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": code,
                "message": message
            }
        }
        
        response_data = json.dumps(response)
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(response_data)))
        self.end_headers()
        self.wfile.write(response_data.encode('utf-8'))
    
    def _send_404(self):
        """Send 404 Not Found response."""
        self.send_response(404)
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()
        self.wfile.write(b'Not Found')
    
    def log_message(self, format, *args):
        """Override to provide cleaner log output."""
        print(f"[A2A Server] {format % args}")


def run_server(host="localhost", port=8000):
    """
    Start the A2A HTTP server.
    
    Args:
        host (str): Server host address
        port (int): Server port number
    """
    with socketserver.TCPServer((host, port), A2ARequestHandler) as httpd:
        print(f"A2A Server running on http://{host}:{port}")
        print("Press Ctrl+C to stop the server")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
            httpd.shutdown()
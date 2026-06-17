# A2A Protocol Testing Guide
**Complete Testing Instructions for Your A2A Implementation**

---

## 🧪 Testing Overview

This guide provides multiple ways to test your A2A Protocol implementation:
1. **Quick Manual Tests** - Using command line tools
2. **Interactive Testing Script** - Python-based automated tests
3. **Web Browser Testing** - Using browser tools
4. **Integration Testing** - Testing with external programs
5. **Load Testing** - Performance validation

---

## 🚀 Quick Start Testing

### Step 1: Start the Server
```bash
# Open your first terminal/command prompt
cd "path/to/your/project"
python main.py --server
```

You should see:
```
Starting A2A server on http://localhost:8000
Agent Card available at:
http://localhost:8000/.well-known/agent.json
A2A Server running on http://localhost:8000
Press Ctrl+C to stop the server
```

### Step 2: Test Agent Card (In a new terminal)
```bash
# Test 1: Get Agent Card
curl http://localhost:8000/.well-known/agent.json
```

**Expected Response:**
```json
{
  "name": "A2A Greeting-Calculation Demo",
  "description": "An agent that greets the user and performs addition via a 3-agent pipeline.",
  "url": "http://localhost:8000/",
  "version": "1.0.0",
  "capabilities": {
    "streaming": false,
    "pushNotifications": false,
    "stateTransitionHistory": false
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
```

---

## 💻 Command Line Testing

### Windows PowerShell Testing

```powershell
# Test 1: Agent Card
Invoke-RestMethod -Uri "http://localhost:8000/.well-known/agent.json"

# Test 2: Send Task (Calculate 3 + 5)
$body = @{
    jsonrpc = "2.0"
    id = 1
    method = "tasks/send"
    params = @{
        message = @{
            role = "user"
            parts = @(
                @{
                    type = "text"
                    text = "3 5"
                }
            )
        }
    }
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://localhost:8000/" -Method POST -Body $body -ContentType "application/json"

# Test 3: List all tasks
$listBody = @{
    jsonrpc = "2.0"
    id = 2
    method = "tasks/list" 
    params = @{}
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/" -Method POST -Body $listBody -ContentType "application/json"
```

### Linux/Mac Bash Testing

```bash
# Test 1: Agent Card
curl -s http://localhost:8000/.well-known/agent.json | jq '.'

# Test 2: Send Task (Calculate 10 + 20)
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tasks/send",
    "params": {
      "message": {
        "role": "user",
        "parts": [
          {
            "type": "text",
            "text": "10 20"
          }
        ]
      }
    }
  }' | jq '.'

# Test 3: Get specific task (replace TASK_ID with actual ID from previous response)
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tasks/get",
    "params": {
      "id": "TASK_ID_HERE"
    }
  }' | jq '.'

# Test 4: Cancel task
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tasks/cancel",
    "params": {
      "id": "TASK_ID_HERE"
    }
  }' | jq '.'
```

---

## 🐍 Python Testing Script

Create this comprehensive testing script:

```python
#!/usr/bin/env python3
"""
A2A Protocol Comprehensive Test Suite
Run this script while your server is running to test all functionality
"""

import json
import requests
import time
import sys

# Server configuration
BASE_URL = "http://localhost:8000"

def test_agent_card():
    """Test Agent Card endpoint"""
    print("\n🔍 Testing Agent Card...")
    try:
        response = requests.get(f"{BASE_URL}/.well-known/agent.json")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Agent Card retrieved successfully")
            print(f"   Service Name: {data.get('name')}")
            print(f"   Version: {data.get('version')}")
            print(f"   Skills: {len(data.get('skills', []))}")
            return True
        else:
            print(f"❌ Failed: HTTP {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Failed: Cannot connect to server")
        print("   Make sure server is running: python main.py --server")
        return False
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False

def send_task(numbers_text):
    """Send a calculation task"""
    print(f"\n📤 Sending task: '{numbers_text}'")
    
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tasks/send",
        "params": {
            "message": {
                "role": "user",
                "parts": [
                    {
                        "type": "text",
                        "text": numbers_text
                    }
                ]
            }
        }
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/",
            headers={"Content-Type": "application/json"},
            json=payload
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if "result" in data:
                task = data["result"]
                task_id = task.get("id")
                state = task.get("status", {}).get("state")
                
                print("✅ Task sent and executed successfully")
                print(f"   Task ID: {task_id}")
                print(f"   Status: {state}")
                
                # Extract result
                if task.get("artifacts"):
                    result_text = task["artifacts"][0]["parts"][0]["text"]
                    print(f"   Result: {result_text}")
                
                return task_id, task
            else:
                print(f"❌ Error in response: {data.get('error', {}).get('message')}")
                return None, None
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return None, None
            
    except Exception as e:
        print(f"❌ Failed: {e}")
        return None, None

def get_task(task_id):
    """Retrieve a task by ID"""
    print(f"\n🔍 Getting task: {task_id}")
    
    payload = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tasks/get",
        "params": {
            "id": task_id
        }
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/",
            headers={"Content-Type": "application/json"},
            json=payload
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if "result" in data:
                task = data["result"]
                state = task.get("status", {}).get("state")
                print("✅ Task retrieved successfully")
                print(f"   Status: {state}")
                return task
            else:
                print(f"❌ Task not found or error: {data.get('error', {}).get('message')}")
                return None
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Failed: {e}")
        return None

def list_tasks():
    """List all tasks"""
    print("\n📋 Listing all tasks...")
    
    payload = {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tasks/list",
        "params": {}
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/",
            headers={"Content-Type": "application/json"},
            json=payload
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if "result" in data:
                tasks = data["result"]
                print(f"✅ Found {len(tasks)} task(s)")
                
                for i, task in enumerate(tasks, 1):
                    task_id = task.get("id", "unknown")
                    state = task.get("status", {}).get("state", "unknown")
                    print(f"   {i}. {task_id[:8]}... - {state}")
                
                return tasks
            else:
                print(f"❌ Error: {data.get('error', {}).get('message')}")
                return []
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return []
            
    except Exception as e:
        print(f"❌ Failed: {e}")
        return []

def cancel_task(task_id):
    """Cancel a task"""
    print(f"\n❌ Canceling task: {task_id}")
    
    payload = {
        "jsonrpc": "2.0",
        "id": 4,
        "method": "tasks/cancel",
        "params": {
            "id": task_id
        }
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/",
            headers={"Content-Type": "application/json"},
            json=payload
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if "result" in data:
                task = data["result"]
                state = task.get("status", {}).get("state")
                print("✅ Task canceled successfully")
                print(f"   New status: {state}")
                return task
            else:
                print(f"❌ Error: {data.get('error', {}).get('message')}")
                return None
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Failed: {e}")
        return None

def test_error_handling():
    """Test error cases"""
    print("\n🚨 Testing error handling...")
    
    # Test unknown method
    payload = {
        "jsonrpc": "2.0",
        "id": 5,
        "method": "unknown/method",
        "params": {}
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/",
            headers={"Content-Type": "application/json"},
            json=payload
        )
        
        data = response.json()
        if "error" in data and data["error"]["code"] == -32601:
            print("✅ Unknown method error handling works")
        else:
            print("❌ Unknown method error handling failed")
            
    except Exception as e:
        print(f"❌ Error test failed: {e}")
    
    # Test task not found
    payload = {
        "jsonrpc": "2.0",
        "id": 6,
        "method": "tasks/get",
        "params": {
            "id": "nonexistent-task-id"
        }
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/",
            headers={"Content-Type": "application/json"},
            json=payload
        )
        
        data = response.json()
        if "error" in data and data["error"]["code"] == -32001:
            print("✅ Task not found error handling works")
        else:
            print("❌ Task not found error handling failed")
            
    except Exception as e:
        print(f"❌ Task not found test failed: {e}")

def run_comprehensive_test():
    """Run all tests in sequence"""
    print("🧪 A2A Protocol Comprehensive Test Suite")
    print("=" * 50)
    
    # Test 1: Agent Card
    if not test_agent_card():
        print("\n❌ Basic connectivity failed. Stopping tests.")
        return
    
    # Test 2: Send various tasks
    test_cases = ["3 5", "10 20", "100 200", "1.5 2.5"]
    task_ids = []
    
    for test_case in test_cases:
        task_id, task = send_task(test_case)
        if task_id:
            task_ids.append(task_id)
    
    # Test 3: List all tasks
    list_tasks()
    
    # Test 4: Get specific tasks
    if task_ids:
        get_task(task_ids[0])
    
    # Test 5: Cancel a task
    if len(task_ids) > 1:
        cancel_task(task_ids[1])
    
    # Test 6: Error handling
    test_error_handling()
    
    # Final summary
    print("\n" + "=" * 50)
    print("🎉 Test suite completed!")
    print(f"   Tasks created: {len(task_ids)}")
    print("   Check server logs for detailed execution traces")

def interactive_test():
    """Interactive testing mode"""
    while True:
        print("\n🧪 A2A Protocol Interactive Tester")
        print("=" * 40)
        print("1. Test Agent Card")
        print("2. Send Task (Calculate Numbers)")
        print("3. List All Tasks")
        print("4. Get Specific Task")
        print("5. Cancel Task")
        print("6. Run Full Test Suite")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            test_agent_card()
            
        elif choice == "2":
            numbers = input("Enter two numbers (e.g., '3 5'): ").strip()
            send_task(numbers)
            
        elif choice == "3":
            list_tasks()
            
        elif choice == "4":
            task_id = input("Enter task ID: ").strip()
            get_task(task_id)
            
        elif choice == "5":
            task_id = input("Enter task ID to cancel: ").strip()
            cancel_task(task_id)
            
        elif choice == "6":
            run_comprehensive_test()
            
        elif choice == "7":
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_test()
    else:
        run_comprehensive_test()
```

Save this as `test_a2a.py` and run it:

```bash
# Run comprehensive test suite
python test_a2a.py

# Run interactive testing
python test_a2a.py --interactive
```

---

## 🌐 Web Browser Testing

### Using Browser Developer Tools

1. **Open your browser** and go to `http://localhost:8000/.well-known/agent.json`
2. **Open Developer Tools** (F12)
3. **Go to Console tab**
4. **Run these JavaScript commands:**

```javascript
// Test 1: Send a task
fetch('http://localhost:8000/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    jsonrpc: "2.0",
    id: 1,
    method: "tasks/send",
    params: {
      message: {
        role: "user", 
        parts: [{
          type: "text",
          text: "15 25"
        }]
      }
    }
  })
})
.then(response => response.json())
.then(data => {
  console.log('Task Result:', data);
  // Save task ID for next test
  window.lastTaskId = data.result.id;
});

// Test 2: Get the task we just created
fetch('http://localhost:8000/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    jsonrpc: "2.0",
    id: 2,
    method: "tasks/get",
    params: {
      id: window.lastTaskId
    }
  })
})
.then(response => response.json())
.then(data => console.log('Retrieved Task:', data));

// Test 3: List all tasks
fetch('http://localhost:8000/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    jsonrpc: "2.0",
    id: 3,
    method: "tasks/list",
    params: {}
  })
})
.then(response => response.json())
.then(data => console.log('All Tasks:', data));
```

---

## 🔧 Advanced Testing Scenarios

### Load Testing (Multiple Simultaneous Requests)

```python
#!/usr/bin/env python3
"""
Load testing script for A2A Protocol
"""

import requests
import threading
import time
import json

BASE_URL = "http://localhost:8000"

def send_concurrent_task(thread_id, numbers):
    """Send a task from a specific thread"""
    payload = {
        "jsonrpc": "2.0",
        "id": thread_id,
        "method": "tasks/send",
        "params": {
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": numbers}]
            }
        }
    }
    
    start_time = time.time()
    try:
        response = requests.post(
            f"{BASE_URL}/",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=10
        )
        
        end_time = time.time()
        duration = end_time - start_time
        
        if response.status_code == 200:
            data = response.json()
            if "result" in data:
                task_id = data["result"]["id"]
                print(f"✅ Thread {thread_id}: Success in {duration:.2f}s - Task {task_id[:8]}...")
            else:
                print(f"❌ Thread {thread_id}: Error - {data.get('error', {}).get('message')}")
        else:
            print(f"❌ Thread {thread_id}: HTTP {response.status_code}")
            
    except Exception as e:
        end_time = time.time()
        duration = end_time - start_time
        print(f"❌ Thread {thread_id}: Failed in {duration:.2f}s - {e}")

def load_test(num_threads=5, requests_per_thread=3):
    """Run load test with multiple threads"""
    print(f"🚀 Load Testing: {num_threads} threads, {requests_per_thread} requests each")
    print("=" * 60)
    
    threads = []
    start_time = time.time()
    
    for thread_id in range(num_threads):
        for request_id in range(requests_per_thread):
            # Different numbers for each request
            numbers = f"{thread_id + 1} {request_id + 1}"
            
            thread = threading.Thread(
                target=send_concurrent_task,
                args=(f"{thread_id}-{request_id}", numbers)
            )
            threads.append(thread)
            thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    total_time = end_time - start_time
    total_requests = num_threads * requests_per_thread
    
    print("\n" + "=" * 60)
    print(f"Load test completed in {total_time:.2f} seconds")
    print(f"Total requests: {total_requests}")
    print(f"Requests per second: {total_requests/total_time:.2f}")

if __name__ == "__main__":
    load_test(num_threads=10, requests_per_thread=2)
```

### Integration Testing with External Programs

```python
#!/usr/bin/env python3
"""
Integration test - Using A2A service from another program
"""

import requests
import json

class CalculationService:
    """A class that uses our A2A service for calculations"""
    
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.request_id = 1
    
    def calculate(self, num1, num2):
        """Use A2A service to calculate two numbers"""
        payload = {
            "jsonrpc": "2.0",
            "id": self.request_id,
            "method": "tasks/send",
            "params": {
                "message": {
                    "role": "user",
                    "parts": [{"type": "text", "text": f"{num1} {num2}"}]
                }
            }
        }
        self.request_id += 1
        
        try:
            response = requests.post(
                f"{self.base_url}/",
                headers={"Content-Type": "application/json"},
                json=payload
            )
            
            if response.status_code == 200:
                data = response.json()
                if "result" in data:
                    # Extract the numerical result
                    result_text = data["result"]["artifacts"][0]["parts"][0]["text"]
                    # Parse "Final Result = X" to get X
                    result_value = result_text.split("=")[-1].strip()
                    return float(result_value)
                else:
                    raise Exception(f"A2A Error: {data.get('error', {}).get('message')}")
            else:
                raise Exception(f"HTTP Error: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            raise Exception("Cannot connect to A2A service. Is it running?")

# Example usage
if __name__ == "__main__":
    print("🧮 A2A Integration Test - Using A2A as a Calculation Service")
    print("=" * 60)
    
    calc = CalculationService()
    
    test_cases = [
        (5, 10),
        (100, 200), 
        (1.5, 2.5),
        (0, 0),
        (-5, 10)
    ]
    
    for num1, num2 in test_cases:
        try:
            result = calc.calculate(num1, num2)
            expected = num1 + num2
            
            if result == expected:
                print(f"✅ {num1} + {num2} = {result} (Correct!)")
            else:
                print(f"❌ {num1} + {num2} = {result} (Expected: {expected})")
                
        except Exception as e:
            print(f"❌ {num1} + {num2} failed: {e}")
    
    print("\n🎉 Integration test completed!")
```

---

## ✅ Testing Checklist

Use this checklist to ensure comprehensive testing:

### Basic Functionality ✅
- [ ] Server starts without errors
- [ ] Agent Card endpoint returns valid JSON
- [ ] tasks/send creates and executes tasks
- [ ] tasks/get retrieves tasks by ID
- [ ] tasks/list shows all tasks
- [ ] tasks/cancel updates task state
- [ ] Interactive mode still works (`python main.py`)

### Input Validation ✅
- [ ] Valid number inputs work (e.g., "3 5", "10.5 20.3")
- [ ] Invalid inputs are handled gracefully
- [ ] Empty inputs are handled
- [ ] Single number input is handled
- [ ] Non-numeric input is handled

### Error Handling ✅
- [ ] Unknown JSON-RPC methods return error -32601
- [ ] Invalid task IDs return error -32001  
- [ ] Malformed JSON requests are handled
- [ ] Network errors are handled gracefully

### Concurrent Access ✅
- [ ] Multiple requests can be processed
- [ ] Task IDs are unique across requests
- [ ] No race conditions in task management
- [ ] Server remains stable under load

### JSON-RPC 2.0 Compliance ✅
- [ ] Request format follows specification
- [ ] Response format follows specification  
- [ ] Error format follows specification
- [ ] ID preservation works correctly

---

## 🎯 Expected Test Results

### Successful Agent Card Response:
```json
{
  "name": "A2A Greeting-Calculation Demo",
  "version": "1.0.0",
  "capabilities": {...},
  "skills": [...]
}
```

### Successful Task Execution:
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "id": "uuid-here",
    "status": {"state": "completed"},
    "artifacts": [
      {
        "name": "summary",
        "parts": [{"text": "Final Result = 8"}]
      }
    ]
  }
}
```

### Server Console Output During Testing:
```
[A2A Server] "GET /.well-known/agent.json HTTP/1.1" 200 -
[GreetingAgent]
Hello! Welcome.
[MathAgent]  
3 + 5 = 8
[SummaryAgent]
Task completed successfully.
Final Result = 8
[A2A Server] "POST / HTTP/1.1" 200 -
```

---

## 🔍 Troubleshooting

### Common Issues and Solutions:

#### Server Won't Start
```bash
# Check if port 8000 is already in use
netstat -an | findstr :8000  # Windows
lsof -i :8000               # Mac/Linux

# Try a different port (modify server.py)
# Or kill the process using port 8000
```

#### Connection Refused
- Ensure server is running: `python main.py --server`
- Check firewall settings
- Verify correct URL: `http://localhost:8000`

#### JSON Parse Errors  
- Ensure Content-Type header: `application/json`
- Validate JSON format using online JSON validators
- Check for proper escaping of quotes

#### Task Execution Failures
- Check server console for Python errors
- Verify input format: two numbers separated by space
- Ensure agents directory is accessible

### Debug Mode
Add debug output to your testing:

```python
import requests
import json

# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

response = requests.post(url, json=payload)
print(f"Status: {response.status_code}")
print(f"Headers: {response.headers}")
print(f"Response: {response.text}")
```

---

## 🎉 Success Criteria

Your A2A Protocol implementation is working correctly if:

✅ **All endpoints respond** with correct HTTP status codes
✅ **Agent Card** returns valid service description  
✅ **Task execution** completes with proper results
✅ **JSON-RPC format** is followed correctly
✅ **Error handling** works for invalid inputs
✅ **Concurrent requests** are handled properly
✅ **Interactive mode** continues to work unchanged

Congratulations! You now have a fully functional A2A Protocol implementation that follows industry standards and can integrate with other systems.
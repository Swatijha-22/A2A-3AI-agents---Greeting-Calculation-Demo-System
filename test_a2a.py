#!/usr/bin/env python3
"""
A2A Protocol Comprehensive Test Suite
Run this script while your server is running to test all functionality

Usage:
  python test_a2a.py                    # Run comprehensive test suite
  python test_a2a.py --interactive      # Interactive testing mode
  python test_a2a.py --load            # Load testing mode
"""

import json
import requests
import time
import sys
import threading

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

def send_concurrent_task(thread_id, numbers):
    """Send a task from a specific thread for load testing"""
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
        print("6. Test Error Handling")
        print("7. Run Full Test Suite")
        print("8. Load Test")
        print("9. Exit")
        
        choice = input("\nEnter your choice (1-9): ").strip()
        
        if choice == "1":
            test_agent_card()
            
        elif choice == "2":
            numbers = input("Enter two numbers (e.g., '3 5'): ").strip()
            if numbers:
                send_task(numbers)
            else:
                print("Please enter two numbers.")
            
        elif choice == "3":
            list_tasks()
            
        elif choice == "4":
            task_id = input("Enter task ID: ").strip()
            if task_id:
                get_task(task_id)
            else:
                print("Please enter a task ID.")
            
        elif choice == "5":
            task_id = input("Enter task ID to cancel: ").strip()
            if task_id:
                cancel_task(task_id)
            else:
                print("Please enter a task ID.")
            
        elif choice == "6":
            test_error_handling()
            
        elif choice == "7":
            run_comprehensive_test()
            
        elif choice == "8":
            threads = int(input("Number of threads (default 5): ") or "5")
            requests = int(input("Requests per thread (default 3): ") or "3")
            load_test(threads, requests)
            
        elif choice == "9":
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

def main():
    """Main function"""
    if len(sys.argv) > 1:
        if sys.argv[1] == "--interactive":
            interactive_test()
        elif sys.argv[1] == "--load":
            load_test(num_threads=10, requests_per_thread=2)
        elif sys.argv[1] == "--help":
            print(__doc__)
        else:
            print(f"Unknown option: {sys.argv[1]}")
            print(__doc__)
    else:
        run_comprehensive_test()

if __name__ == "__main__":
    main()
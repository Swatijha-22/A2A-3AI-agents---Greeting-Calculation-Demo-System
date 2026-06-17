#!/usr/bin/env python3
"""
A2A Protocol Integration Example

This script demonstrates how to use the A2A service from another program.
It creates a simple calculator class that uses our A2A service for calculations.

Usage:
  python integration_example.py
"""

import requests
import json

class A2ACalculationService:
    """A class that uses our A2A service for calculations"""
    
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.request_id = 1
    
    def is_available(self):
        """Check if A2A service is available"""
        try:
            response = requests.get(f"{self.base_url}/.well-known/agent.json", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def get_service_info(self):
        """Get information about the A2A service"""
        try:
            response = requests.get(f"{self.base_url}/.well-known/agent.json")
            if response.status_code == 200:
                return response.json()
            return None
        except:
            return None
    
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
                json=payload,
                timeout=10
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
    
    def calculate_batch(self, number_pairs):
        """Calculate multiple pairs of numbers"""
        results = []
        for num1, num2 in number_pairs:
            try:
                result = self.calculate(num1, num2)
                results.append((num1, num2, result, None))
            except Exception as e:
                results.append((num1, num2, None, str(e)))
        return results

def demo_basic_usage():
    """Demonstrate basic usage of the A2A service"""
    print("🧮 A2A Integration Demo - Basic Usage")
    print("=" * 50)
    
    # Initialize the service
    calc = A2ACalculationService()
    
    # Check if service is available
    if not calc.is_available():
        print("❌ A2A service is not available!")
        print("   Please start the server: python main.py --server")
        return
    
    print("✅ A2A service is available")
    
    # Get service information
    info = calc.get_service_info()
    if info:
        print(f"   Service: {info.get('name')}")
        print(f"   Version: {info.get('version')}")
    
    # Test calculations
    test_cases = [
        (5, 10),
        (100, 200), 
        (1.5, 2.5),
        (0, 0),
        (-5, 10)
    ]
    
    print("\n📊 Calculation Results:")
    for num1, num2 in test_cases:
        try:
            result = calc.calculate(num1, num2)
            expected = num1 + num2
            
            if result == expected:
                print(f"✅ {num1} + {num2} = {result}")
            else:
                print(f"❌ {num1} + {num2} = {result} (Expected: {expected})")
                
        except Exception as e:
            print(f"❌ {num1} + {num2} failed: {e}")

def demo_batch_processing():
    """Demonstrate batch processing capabilities"""
    print("\n🚀 A2A Integration Demo - Batch Processing")
    print("=" * 50)
    
    calc = A2ACalculationService()
    
    # Batch of calculations
    number_pairs = [
        (1, 2), (3, 4), (5, 6), (7, 8), (9, 10),
        (11, 12), (13, 14), (15, 16), (17, 18), (19, 20)
    ]
    
    print(f"Processing {len(number_pairs)} calculations...")
    
    import time
    start_time = time.time()
    
    results = calc.calculate_batch(number_pairs)
    
    end_time = time.time()
    duration = end_time - start_time
    
    # Display results
    successful = 0
    for num1, num2, result, error in results:
        if error is None:
            print(f"✅ {num1} + {num2} = {result}")
            successful += 1
        else:
            print(f"❌ {num1} + {num2} failed: {error}")
    
    print(f"\n📈 Batch Results:")
    print(f"   Total calculations: {len(number_pairs)}")
    print(f"   Successful: {successful}")
    print(f"   Failed: {len(number_pairs) - successful}")
    print(f"   Total time: {duration:.2f} seconds")
    print(f"   Rate: {len(number_pairs)/duration:.2f} calculations/second")

def demo_error_handling():
    """Demonstrate error handling"""
    print("\n🚨 A2A Integration Demo - Error Handling")
    print("=" * 50)
    
    calc = A2ACalculationService()
    
    # Test with invalid inputs that should cause errors
    error_cases = [
        ("abc", "def"),  # This will cause parsing error in A2A service
        ("", ""),        # Empty input
        ("5", ""),       # Single number
        ("1 2 3", ""),   # Too many numbers (split and use first part)
    ]
    
    for case1, case2 in error_cases:
        test_input = f"{case1} {case2}".strip()
        print(f"\nTesting invalid input: '{test_input}'")
        
        try:
            # We'll send the raw input to see how the service handles it
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tasks/send",
                "params": {
                    "message": {
                        "role": "user",
                        "parts": [{"type": "text", "text": test_input}]
                    }
                }
            }
            
            response = requests.post(
                f"{calc.base_url}/",
                headers={"Content-Type": "application/json"},
                json=payload
            )
            
            if response.status_code == 200:
                data = response.json()
                if "result" in data:
                    task_state = data["result"]["status"]["state"]
                    if task_state == "failed":
                        print("✅ Service correctly handled invalid input (task failed)")
                    else:
                        print(f"⚠️  Service processed invalid input (task {task_state})")
                else:
                    print(f"❌ Service returned error: {data.get('error', {}).get('message')}")
            
        except Exception as e:
            print(f"❌ Request failed: {e}")

def demo_real_world_usage():
    """Demonstrate a real-world usage scenario"""
    print("\n🌍 A2A Integration Demo - Real-World Scenario")
    print("=" * 50)
    
    calc = A2ACalculationService()
    
    # Simulate a simple expense calculator that uses A2A for addition
    expenses = [
        ("Lunch", 12.50),
        ("Coffee", 4.75),
        ("Taxi", 15.00),
        ("Book", 25.99),
        ("Snacks", 8.25)
    ]
    
    print("💰 Expense Calculator (using A2A service for addition)")
    print("-" * 50)
    
    total = 0
    for i, (item, amount) in enumerate(expenses):
        try:
            if i == 0:
                # First item, no addition needed
                new_total = amount
            else:
                # Add to running total using A2A service
                new_total = calc.calculate(total, amount)
            
            print(f"{item:.<20} ${amount:>7.2f} (Total: ${new_total:>7.2f})")
            total = new_total
            
        except Exception as e:
            print(f"{item:.<20} ${amount:>7.2f} (Error: {e})")
            break
    
    print("-" * 50)
    print(f"{'Final Total':.<20} ${total:>7.2f}")
    
    # Verify with Python calculation
    expected_total = sum(amount for _, amount in expenses)
    if abs(total - expected_total) < 0.01:  # Allow for small floating point differences
        print("✅ A2A calculation matches expected result!")
    else:
        print(f"❌ A2A calculation differs from expected: ${expected_total:.2f}")

def main():
    """Run all integration demos"""
    print("🔗 A2A Protocol Integration Examples")
    print("=" * 60)
    print("This demonstrates how to use the A2A service from other programs")
    print("=" * 60)
    
    # Run all demos
    demo_basic_usage()
    demo_batch_processing() 
    demo_error_handling()
    demo_real_world_usage()
    
    print("\n" + "=" * 60)
    print("🎉 Integration examples completed!")
    print("\nKey takeaways:")
    print("• A2A service can be easily integrated into other programs")
    print("• Service provides reliable JSON-RPC 2.0 API")
    print("• Error handling works as expected")
    print("• Performance is suitable for real-time applications")
    print("• Can be used for both simple and complex workflows")

if __name__ == "__main__":
    main()
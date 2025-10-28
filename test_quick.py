"""
Quick API test - Minimal testing for development.

Usage:
    python test_quick.py

This script performs basic smoke tests of the API.
"""
import requests
import json
import time

BASE_URL = "http://localhost:8000"


def main():
    print("\n🚀 Quick API Test")
    print("=" * 50)
    
    # Test 1: Health check
    print("\n1. Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        print(f"✅ Server is running: {response.json()}")
    except Exception as e:
        print(f"❌ Server not responding: {e}")
        return
    
    # Test 2: Submit goal
    print("\n2. Submitting a test goal...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/goal/submit",
            json={
                "goal": "Learn Python basics",
                "timeframe": "2 months"
            },
            timeout=120  # Increased for AI processing time
        )
        
        if response.status_code == 200:
            data = response.json()
            goal_id = data["goal_id"]
            print(f"✅ Goal submitted: {goal_id}")
            print(f"   Status: {data.get('status')}")
            print(f"   Needs questionnaire: {data.get('needs_questionnaire')}")
            
            # Test 3: Get status
            time.sleep(2)
            print(f"\n3. Getting status for {goal_id}...")
            response = requests.get(f"{BASE_URL}/api/goal/{goal_id}/status", timeout=10)
            if response.status_code == 200:
                print(f"✅ Status retrieved: {response.json().get('status')}")
            
            # Test 4: List all goals
            time.sleep(1)
            print("\n4. Listing all goals...")
            response = requests.get(f"{BASE_URL}/api/goals", timeout=10)
            if response.status_code == 200:
                goals = response.json().get('goals', [])
                print(f"✅ Found {len(goals)} goals")
            
            print("\n✅ Quick test completed successfully!")
            
        else:
            print(f"❌ Unexpected status: {response.status_code}")
            print(f"   {response.text}")
    
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()


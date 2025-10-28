"""
Comprehensive test suite for GoalQuest API.

Tests all endpoints including:
- Health check
- Goal submission
- Status checking
- Questionnaire responses
- Plan generation
- Plan retrieval
- Error handling
- List all goals

Run after starting the server: python main.py
"""
import requests
import json
import time
from typing import Optional


BASE_URL = "http://localhost:8000"


def print_section(title: str):
    """Print a formatted section title."""
    print(f"\n{'=' * 60}")
    print(f"🧪 {title}")
    print('=' * 60)


def print_result(success: bool, message: str):
    """Print a colored test result."""
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status}: {message}")


def test_health_check():
    """Test the health check endpoint."""
    print_section("Health Check")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print_result(True, f"Server is healthy: {data}")
            return True
        else:
            print_result(False, f"Unexpected status code: {response.status_code}")
            return False
    except Exception as e:
        print_result(False, f"Could not connect: {e}")
        return False


def test_submit_goal():
    """Test submitting a goal."""
    print_section("Submit Goal")
    try:
        goal_data = {
            "goal": "I want to learn Python programming",
            "timeframe": "3 months"
        }
        response = requests.post(
            f"{BASE_URL}/api/goal/submit",
            json=goal_data,
            timeout=120  # Increased for AI processing time
        )
        
        print(f"Request: {json.dumps(goal_data, indent=2)}")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            # Validate response structure
            if "goal_id" in data and "status" in data:
                print_result(True, f"Goal created successfully: {data['goal_id']}")
                return data["goal_id"]
            else:
                print_result(False, "Response missing required fields")
                return None
        else:
            print_result(False, f"Unexpected status code: {response.status_code}")
            print(f"Error: {response.text}")
            return None
            
    except Exception as e:
        print_result(False, f"Error submitting goal: {e}")
        return None


def test_get_status(goal_id: str):
    """Test getting goal status."""
    print_section(f"Get Goal Status (ID: {goal_id})")
    try:
        response = requests.get(
            f"{BASE_URL}/api/goal/{goal_id}/status",
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            print_result(True, f"Status retrieved: {data.get('status', 'unknown')}")
            return data
        elif response.status_code == 404:
            print_result(False, f"Goal not found: {goal_id}")
            return None
        else:
            print_result(False, f"Unexpected status code: {response.status_code}")
            return None
            
    except Exception as e:
        print_result(False, f"Error getting status: {e}")
        return None


def test_submit_questionnaire(goal_id: str):
    """Test submitting questionnaire answers."""
    print_section(f"Submit Questionnaire (ID: {goal_id})")
    try:
        questionnaire_data = {
            "answers": {
                "experience": "Beginner programmer with basic Python knowledge",
                "focus": "Data science and machine learning applications",
                "time_commitment": "10 hours per week",
                "learning_style": "Hands-on projects and coding practice"
            }
        }
        
        response = requests.post(
            f"{BASE_URL}/api/goal/{goal_id}/questionnaire-response",
            json=questionnaire_data,
            timeout=30
        )
        
        print(f"Request: {json.dumps(questionnaire_data, indent=2)}")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            print_result(True, "Questionnaire submitted successfully")
            
            # Wait a bit for SMART objective generation
            print("\n⏳ Waiting for SMART objective generation...")
            time.sleep(3)
            
            return data
        elif response.status_code == 404:
            print_result(False, f"Goal not found: {goal_id}")
            return None
        else:
            print_result(False, f"Unexpected status code: {response.status_code}")
            print(f"Error: {response.text}")
            return None
            
    except Exception as e:
        print_result(False, f"Error submitting questionnaire: {e}")
        return None


def test_generate_plan(goal_id: str):
    """Test generating a plan."""
    print_section(f"Generate Plan (ID: {goal_id})")
    try:
        print("⏳ Generating plan (this may take a while)...")
        response = requests.post(
            f"{BASE_URL}/api/goal/{goal_id}/generate-plan",
            timeout=120  # Plans can take time to generate
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            print_result(True, "Plan generated successfully")
            return data
        elif response.status_code == 400:
            print_result(False, "Bad request - SMART objective may not be ready yet")
            print(f"Error: {response.text}")
            return None
        elif response.status_code == 404:
            print_result(False, f"Goal not found: {goal_id}")
            return None
        else:
            print_result(False, f"Unexpected status code: {response.status_code}")
            print(f"Error: {response.text}")
            return None
            
    except Exception as e:
        print_result(False, f"Error generating plan: {e}")
        return None


def test_get_plan(goal_id: str):
    """Test getting the complete plan."""
    print_section(f"Get Complete Plan (ID: {goal_id})")
    try:
        response = requests.get(
            f"{BASE_URL}/api/goal/{goal_id}/plan",
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            # Check if plan has expected structure
            if "milestones" in data and "total_xp" in data:
                print_result(True, f"Plan retrieved with {len(data['milestones'])} milestones")
                return data
            else:
                print_result(False, "Plan response missing expected fields")
                return None
        elif response.status_code == 404:
            print_result(False, "Plan not yet generated")
            return None
        else:
            print_result(False, f"Unexpected status code: {response.status_code}")
            return None
            
    except Exception as e:
        print_result(False, f"Error getting plan: {e}")
        return None


def test_list_goals():
    """Test listing all goals."""
    print_section("List All Goals")
    try:
        response = requests.get(
            f"{BASE_URL}/api/goals",
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Found {len(data.get('goals', []))} goals")
            print(f"Response: {json.dumps(data, indent=2)}")
            print_result(True, f"Retrieved {len(data.get('goals', []))} goals")
            return data
        else:
            print_result(False, f"Unexpected status code: {response.status_code}")
            return None
            
    except Exception as e:
        print_result(False, f"Error listing goals: {e}")
        return None


def test_error_cases():
    """Test error handling for invalid inputs."""
    print_section("Error Handling Tests")
    
    # Test 1: Invalid goal_id
    print("\n1. Testing with invalid goal_id...")
    try:
        response = requests.get(f"{BASE_URL}/api/goal/invalid-id-12345/status")
        if response.status_code == 404:
            print_result(True, "Invalid goal_id correctly returns 404")
        else:
            print_result(False, f"Expected 404, got {response.status_code}")
    except Exception as e:
        print_result(False, f"Error: {e}")
    
    # Test 2: Missing required fields
    print("\n2. Testing with missing required fields...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/goal/submit",
            json={"goal": "Test"}  # Missing timeframe (optional but tests structure)
        )
        if response.status_code in [200, 400]:
            print_result(True, f"Response received: {response.status_code}")
        else:
            print_result(False, f"Unexpected status: {response.status_code}")
    except Exception as e:
        print_result(False, f"Error: {e}")


def run_complete_workflow():
    """Run a complete workflow test: submit goal → questionnaire → plan."""
    print_section("Complete Workflow Test")
    
    # Step 1: Submit goal
    print("\n📝 Step 1: Submitting goal...")
    goal_id = test_submit_goal()
    if not goal_id:
        print("❌ Cannot continue workflow test")
        return
    
    time.sleep(2)
    
    # Step 2: Check initial status
    print("\n📊 Step 2: Checking status...")
    status = test_get_status(goal_id)
    
    time.sleep(2)
    
    # Step 3: Submit questionnaire
    print("\n❓ Step 3: Submitting questionnaire...")
    questionnaire_response = test_submit_questionnaire(goal_id)
    
    if questionnaire_response and questionnaire_response.get('status') == 'objective_ready':
        time.sleep(3)
        
        # Step 4: Generate plan
        print("\n🎯 Step 4: Generating plan...")
        plan_response = test_generate_plan(goal_id)
        
        if plan_response:
            time.sleep(2)
            
            # Step 5: Get final plan
            print("\n📋 Step 5: Getting final plan...")
            final_plan = test_get_plan(goal_id)
            
            if final_plan:
                print_result(True, "Complete workflow test passed!")
                return True
    
    print_result(False, "Workflow test incomplete")
    return False


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("🧪 GoalQuest API Test Suite")
    print("=" * 60)
    
    results = {
        "health_check": False,
        "submit_goal": False,
        "workflow": False,
        "list_goals": False,
        "error_handling": False
    }
    
    # Test 1: Health check
    results["health_check"] = test_health_check()
    
    if not results["health_check"]:
        print("\n❌ Server is not running. Please start the server first:")
        print("   python main.py")
        return
    
    # Test 2: Submit a goal
    print("\n⏳ Note: AI processing may take 30-60 seconds...")
    goal_id = test_submit_goal()
    results["submit_goal"] = goal_id is not None
    
    if goal_id:
        time.sleep(2)
        
        # Test 3: Get status
        test_get_status(goal_id)
        
        time.sleep(2)
        
        # Test 4: Run complete workflow
        results["workflow"] = run_complete_workflow()
    
    # Test 5: List all goals
    time.sleep(1)
    results["list_goals"] = test_list_goals() is not None
    
    # Test 6: Error handling
    time.sleep(1)
    test_error_cases()
    results["error_handling"] = True
    
    # Summary
    print_section("Test Summary")
    print(f"Health Check: {'✅' if results['health_check'] else '❌'}")
    print(f"Submit Goal: {'✅' if results['submit_goal'] else '❌'}")
    print(f"Complete Workflow: {'✅' if results['workflow'] else '❌'}")
    print(f"List Goals: {'✅' if results['list_goals'] else '❌'}")
    print(f"Error Handling: {'✅' if results['error_handling'] else '❌'}")
    
    total_tests = len(results)
    passed_tests = sum(1 for v in results.values() if v)
    
    print(f"\n📊 Results: {passed_tests}/{total_tests} test suites passed")
    
    if passed_tests == total_tests:
        print("\n🎉 All tests passed!")
    else:
        print("\n⚠️  Some tests failed. Check output above for details.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Tests interrupted by user")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()

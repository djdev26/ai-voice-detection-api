import requests
import base64
import json

def test_api(base_url, api_key):
    """
    Test the AI Voice Detection API
    """
    print("=" * 60)
    print("AI Voice Detection API - Test Suite")
    print("=" * 60)
    
    # Test 1: Health Check
    print("\n[TEST 1] Health Check")
    print("-" * 60)
    try:
        response = requests.get(f"{base_url}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 200, "Health check failed"
        print("✅ PASSED")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
    
    # Test 2: Missing API Key
    print("\n[TEST 2] Missing API Key")
    print("-" * 60)
    try:
        response = requests.post(
            f"{base_url}/detect",
            json={
                "language": "en",
                "audio_format": "mp3",
                "audio_base64": "dummy_base64_data"
            }
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 401, "Should return 401 for missing API key"
        print("✅ PASSED")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
    
    # Test 3: Invalid API Key
    print("\n[TEST 3] Invalid API Key")
    print("-" * 60)
    try:
        response = requests.post(
            f"{base_url}/detect",
            headers={"x-api-key": "invalid-key"},
            json={
                "language": "en",
                "audio_format": "mp3",
                "audio_base64": "dummy_base64_data"
            }
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 401, "Should return 401 for invalid API key"
        print("✅ PASSED")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
    
    # Test 4: Missing Required Fields
    print("\n[TEST 4] Missing Required Fields")
    print("-" * 60)
    try:
        response = requests.post(
            f"{base_url}/detect",
            headers={"x-api-key": api_key},
            json={"language": "en"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 400, "Should return 400 for missing fields"
        print("✅ PASSED")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
    
    # Test 5: Invalid Language
    print("\n[TEST 5] Invalid Language")
    print("-" * 60)
    try:
        # Create a small dummy base64 audio
        dummy_audio = "A" * 200  # At least 100 characters
        
        response = requests.post(
            f"{base_url}/detect",
            headers={"x-api-key": api_key},
            json={
                "language": "invalid",
                "audio_format": "mp3",
                "audio_base64": dummy_audio
            }
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 400, "Should return 400 for invalid language"
        print("✅ PASSED")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
    
    # Test 6: Invalid Audio Format
    print("\n[TEST 6] Invalid Audio Format")
    print("-" * 60)
    try:
        dummy_audio = "A" * 200
        
        response = requests.post(
            f"{base_url}/detect",
            headers={"x-api-key": api_key},
            json={
                "language": "en",
                "audio_format": "invalid",
                "audio_base64": dummy_audio
            }
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 400, "Should return 400 for invalid format"
        print("✅ PASSED")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
    
    # Test 7: Valid Request with Mock Audio
    print("\n[TEST 7] Valid Request")
    print("-" * 60)
    try:
        # Create a valid base64 encoded dummy audio
        dummy_audio_bytes = b"This is dummy audio data" * 20
        dummy_audio_base64 = base64.b64encode(dummy_audio_bytes).decode('utf-8')
        
        response = requests.post(
            f"{base_url}/detect",
            headers={"x-api-key": api_key},
            json={
                "language": "en",
                "audio_format": "mp3",
                "audio_base64": dummy_audio_base64
            }
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 200, "Should return 200 for valid request"
        
        # Validate response structure
        data = response.json()
        assert "success" in data, "Response should have 'success' field"
        assert "data" in data, "Response should have 'data' field"
        assert "is_ai_generated" in data["data"], "Should have 'is_ai_generated' field"
        assert "confidence" in data["data"], "Should have 'confidence' field"
        
        print("✅ PASSED")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
    
    print("\n" + "=" * 60)
    print("Test Suite Complete!")
    print("=" * 60)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python test_api.py <base_url> <api_key>")
        print("Example: python test_api.py http://localhost:5000 your-api-key")
        sys.exit(1)
    
    base_url = sys.argv[1].rstrip('/')
    api_key = sys.argv[2]
    
    test_api(base_url, api_key)

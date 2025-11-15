#!/usr/bin/env python3
"""Test the FastAPI server with Vietnamese queries"""

import requests
import json

def test_api_endpoints():
    base_url = "http://localhost:8000"
    
    print("🧪 Testing FastAPI endpoints...")
    
    # Test root endpoint
    print("\n1. Testing root endpoint...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Root endpoint working")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Root endpoint error: {e}")
    
    # Test company info endpoint
    print("\n2. Testing company info endpoint...")
    try:
        response = requests.get(f"{base_url}/api/company/VIC")
        if response.status_code == 200:
            data = response.json()
            print("✅ Company info endpoint working")
            print(f"Ticker: {data.get('ticker')}")
            print(f"Company: {data.get('company_name')}")
            print(f"Status: {data.get('status')}")
        else:
            print(f"❌ Company info failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Company info error: {e}")
    
    # Test stock history endpoint
    print("\n3. Testing stock history endpoint...")
    try:
        response = requests.get(f"{base_url}/api/stock/VNM/history?period=3M")
        if response.status_code == 200:
            data = response.json()
            print("✅ Stock history endpoint working")
            print(f"Ticker: {data.get('ticker')}")
            print(f"Data points: {data.get('data_points')}")
            print(f"Latest close: {data.get('summary', {}).get('latest_close')}")
        else:
            print(f"❌ Stock history failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Stock history error: {e}")
    
    # Test technical analysis endpoint
    print("\n4. Testing technical analysis endpoint...")
    try:
        response = requests.get(f"{base_url}/api/stock/FPT/technical")
        if response.status_code == 200:
            data = response.json()
            print("✅ Technical analysis endpoint working")
            indicators = data.get('indicators', {})
            print(f"Number of indicators: {len(indicators)}")
            for name, indicator in indicators.items():
                if "error" not in indicator and "value" in indicator:
                    print(f"  {name}: {indicator['value']}")
        else:
            print(f"❌ Technical analysis failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Technical analysis error: {e}")
    
    # Test agent endpoint with Vietnamese query
    print("\n5. Testing agent endpoint with Vietnamese query...")
    try:
        query_data = {"query": "Cho tôi biết thông tin về công ty VIC"}
        headers = {"Content-Type": "application/json"}
        response = requests.post(f"{base_url}/api/agent", json=query_data, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Agent endpoint working")
            print(f"Answer: {data.get('answer')}")
            print(f"Ticker detected: {data.get('ticker_detected')}")
        else:
            print(f"❌ Agent failed: {response.status_code}")
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"❌ Agent error: {e}")

if __name__ == "__main__":
    test_api_endpoints()
    print("\n🎉 API testing completed!")
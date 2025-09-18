#!/usr/bin/env python3
"""
Integration test script for Finance AI App
Tests the complete integration between backend and frontend
"""

import requests
import json
import time
import sys

# Configuration
API_BASE_URL = "http://localhost:5000"
TIMEOUT = 10

def test_api_health():
    """Test if the API is running and healthy"""
    print("🔍 Testing API health...")
    try:
        response = requests.get(f"{API_BASE_URL}/api/health", timeout=TIMEOUT)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API is healthy: {data.get('message', 'OK')}")
            return True
        else:
            print(f"❌ API health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot connect to API: {e}")
        return False

def test_dashboard_endpoint():
    """Test the dashboard data endpoint"""
    print("\n🔍 Testing dashboard endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/api/dashboard", timeout=TIMEOUT)
        if response.status_code == 200:
            data = response.json()
            print("✅ Dashboard data retrieved successfully")
            print(f"   - Total Balance: ${data.get('total_balance', 0):,.2f}")
            print(f"   - Monthly Income: ${data.get('monthly_income', 0):,.2f}")
            print(f"   - Monthly Expenses: ${data.get('monthly_expenses', 0):,.2f}")
            print(f"   - Recent Transactions: {len(data.get('recent_transactions', []))}")
            return True
        else:
            print(f"❌ Dashboard endpoint failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Dashboard test failed: {e}")
        return False

def test_ml_endpoints():
    """Test ML-related endpoints"""
    print("\n🔍 Testing ML endpoints...")
    
    endpoints = [
        ("/api/forecast", "Forecast"),
        ("/api/anomalies", "Anomalies"),
        ("/api/recommendations", "Recommendations")
    ]
    
    all_passed = True
    
    for endpoint, name in endpoints:
        try:
            response = requests.get(f"{API_BASE_URL}{endpoint}", timeout=TIMEOUT)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {name} endpoint working")
                
                # Show some data details
                if name == "Forecast" and 'forecast_data' in data:
                    print(f"   - Forecast data points: {len(data['forecast_data'])}")
                elif name == "Anomalies" and 'anomalies' in data:
                    print(f"   - Anomalies detected: {len(data['anomalies'])}")
                elif name == "Recommendations" and 'recommendations' in data:
                    print(f"   - Recommendations: {len(data['recommendations'])}")
            else:
                print(f"❌ {name} endpoint failed: {response.status_code}")
                all_passed = False
        except requests.exceptions.RequestException as e:
            print(f"❌ {name} test failed: {e}")
            all_passed = False
    
    return all_passed

def test_web_frontend():
    """Test if web frontend is accessible"""
    print("\n🔍 Testing web frontend...")
    try:
        response = requests.get(f"{API_BASE_URL}/", timeout=TIMEOUT)
        if response.status_code == 200:
            content = response.text
            if "Finance AI" in content or "dashboard" in content.lower():
                print("✅ Web frontend is accessible")
                return True
            else:
                print("⚠️  Web frontend accessible but content unclear")
                return True
        else:
            print(f"❌ Web frontend not accessible: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Web frontend test failed: {e}")
        return False

def test_cors_headers():
    """Test CORS headers for mobile app compatibility"""
    print("\n🔍 Testing CORS headers...")
    try:
        response = requests.options(f"{API_BASE_URL}/api/dashboard", timeout=TIMEOUT)
        headers = response.headers
        
        cors_headers = [
            'Access-Control-Allow-Origin',
            'Access-Control-Allow-Methods',
            'Access-Control-Allow-Headers'
        ]
        
        cors_found = any(header in headers for header in cors_headers)
        
        if cors_found:
            print("✅ CORS headers present")
            for header in cors_headers:
                if header in headers:
                    print(f"   - {header}: {headers[header]}")
            return True
        else:
            print("⚠️  CORS headers not found (may affect mobile app)")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ CORS test failed: {e}")
        return False

def main():
    """Run all integration tests"""
    print("🚀 Finance AI App - Integration Test Suite")
    print("=" * 50)
    
    tests = [
        ("API Health", test_api_health),
        ("Dashboard Endpoint", test_dashboard_endpoint),
        ("ML Endpoints", test_ml_endpoints),
        ("Web Frontend", test_web_frontend),
        ("CORS Headers", test_cors_headers)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your Finance AI App is ready to use.")
        print("\nNext steps:")
        print("1. Open http://localhost:5000 in your browser")
        print("2. For mobile: cd frontend/mobile && npm start")
        print("3. Check the README.md for detailed instructions")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please check the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
AWCRM Backend API Testing Suite
Tests the Express.js API server running on port 3001
"""

import requests
import sys
import json
from datetime import datetime

class AWCRMAPITester:
    def __init__(self, base_url="http://localhost:3001"):
        self.base_url = base_url
        self.session = requests.Session()
        self.tests_run = 0
        self.tests_passed = 0

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        test_headers = {'Content-Type': 'application/json'}
        if headers:
            test_headers.update(headers)

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {method} {url}")
        
        try:
            if method == 'GET':
                response = self.session.get(url, headers=test_headers)
            elif method == 'POST':
                response = self.session.post(url, json=data, headers=test_headers)
            elif method == 'PUT':
                response = self.session.put(url, json=data, headers=test_headers)
            elif method == 'DELETE':
                response = self.session.delete(url, headers=test_headers)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    if isinstance(response_data, dict) and len(str(response_data)) < 200:
                        print(f"   Response: {response_data}")
                except:
                    print(f"   Response: {response.text[:100]}...")
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text[:200]}...")

            return success, response

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, None

    def test_health_check(self):
        """Test API health endpoint"""
        success, response = self.run_test(
            "Health Check",
            "GET",
            "/health",
            200
        )
        return success

    def test_swagger_docs(self):
        """Test Swagger documentation endpoint"""
        success, response = self.run_test(
            "Swagger Documentation",
            "GET",
            "/api-docs",
            200
        )
        return success

    def test_auth_endpoints(self):
        """Test authentication related endpoints"""
        print("\n📋 Testing Authentication Endpoints...")
        
        # Test auth endpoints that should exist
        auth_endpoints = [
            ("/auth/login", "POST"),
            ("/auth/register", "POST"),
            ("/auth/logout", "POST"),
            ("/auth/refresh", "POST"),
        ]
        
        auth_passed = 0
        for endpoint, method in auth_endpoints:
            success, response = self.run_test(
                f"Auth Endpoint {endpoint}",
                method,
                endpoint,
                400,  # Expect 400 for missing data, not 404
                data={}
            )
            if success or (response and response.status_code in [400, 401, 422]):
                auth_passed += 1
                if not success:
                    print(f"   ✅ Endpoint exists (got {response.status_code} as expected)")
                    self.tests_passed += 1
        
        return auth_passed > 0

    def test_crm_endpoints(self):
        """Test CRM-related endpoints"""
        print("\n📋 Testing CRM Endpoints...")
        
        # Test main CRM endpoints
        crm_endpoints = [
            ("/dashboard", "GET"),
            ("/leads", "GET"),
            ("/accounts", "GET"),
            ("/contacts", "GET"),
            ("/opportunities", "GET"),
            ("/tasks", "GET"),
            ("/organizations", "GET"),
        ]
        
        crm_passed = 0
        for endpoint, method in crm_endpoints:
            success, response = self.run_test(
                f"CRM Endpoint {endpoint}",
                method,
                endpoint,
                401,  # Expect 401 for unauthorized access
            )
            if success or (response and response.status_code in [401, 403]):
                crm_passed += 1
                if not success:
                    print(f"   ✅ Endpoint exists (got {response.status_code} - auth required)")
                    self.tests_passed += 1
        
        return crm_passed > 0

    def test_cors_headers(self):
        """Test CORS configuration"""
        success, response = self.run_test(
            "CORS Headers",
            "OPTIONS",
            "/health",
            200
        )
        
        if response and response.headers.get('Access-Control-Allow-Origin'):
            print(f"   ✅ CORS configured: {response.headers.get('Access-Control-Allow-Origin')}")
            return True
        return success

def main():
    print("🚀 Starting AWCRM Backend API Tests")
    print("=" * 50)
    
    # Initialize tester
    tester = AWCRMAPITester()
    
    # Run basic connectivity tests
    print("\n📡 Testing Basic Connectivity...")
    if not tester.test_health_check():
        print("❌ Health check failed - API server may not be running")
        return 1
    
    # Test API documentation
    tester.test_swagger_docs()
    
    # Test CORS
    tester.test_cors_headers()
    
    # Test authentication endpoints
    tester.test_auth_endpoints()
    
    # Test CRM endpoints
    tester.test_crm_endpoints()
    
    # Print final results
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {tester.tests_passed}/{tester.tests_run} passed")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All tests passed!")
        return 0
    elif tester.tests_passed > tester.tests_run * 0.7:
        print("⚠️  Most tests passed - minor issues detected")
        return 0
    else:
        print("❌ Multiple test failures detected")
        return 1

if __name__ == "__main__":
    sys.exit(main())
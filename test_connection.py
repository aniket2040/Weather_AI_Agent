#!/usr/bin/env python3
"""
Standalone connection test script.
Run this to diagnose connection issues.
"""

import os
import socket
import sys
from urllib.parse import urlparse
from dotenv import load_dotenv

load_dotenv()

def test_dns(hostname: str) -> bool:
    """Test DNS resolution."""
    try:
        ip = socket.gethostbyname(hostname)
        print(f"  ✅ DNS resolved {hostname} -> {ip}")
        return True
    except socket.gaierror as e:
        print(f"  ❌ DNS failed for {hostname}: {e}")
        return False

def test_connection(host: str, port: int) -> bool:
    """Test TCP connection."""
    try:
        sock = socket.create_connection((host, port), timeout=5)
        sock.close()
        print(f"  ✅ Connected to {host}:{port}")
        return True
    except Exception as e:
        print(f"  ❌ Connection failed to {host}:{port}: {e}")
        return False

def test_api_call():
    """Test actual API call."""
    try:
        import httpx
        
        api_key = os.getenv("OPENWEATHER_API_KEY")
        base_url = os.getenv("OPENWEATHER_BASE_URL", "https://api.openweathermap.org/data/2.5/weather")
        
        if not api_key:
            print("  ❌ OPENWEATHER_API_KEY not set")
            return False
        
        params = {'q': 'London', 'appid': api_key, 'units': 'metric'}
        
        with httpx.Client(timeout=10) as client:
            response = client.get(base_url, params=params)
            print(f"  API Response Status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"  ✅ API Success: {data['name']}, {data['main']['temp']}°C")
                return True
            else:
                print(f"  ❌ API Error: {response.text}")
                return False
                
    except Exception as e:
        print(f"  ❌ API call failed: {type(e).__name__}: {e}")
        return False

def main():
    print("\n" + "="*50)
    print("🔧 Weather API Connection Diagnostics")
    print("="*50 + "\n")
    
    # Check environment variables
    print("1️⃣ Checking Environment Variables...")
    api_key = os.getenv("OPENWEATHER_API_KEY")
    base_url = os.getenv("OPENWEATHER_BASE_URL", "https://api.openweathermap.org/data/2.5/weather")
    groq_key = os.getenv("GROQ_API_KEY")
    
    print(f"  OPENWEATHER_API_KEY: {'✅ Set' if api_key else '❌ Not set'}")
    print(f"  OPENWEATHER_BASE_URL: {base_url}")
    print(f"  GROQ_API_KEY: {'✅ Set' if groq_key else '❌ Not set'}")
    
    # Parse URL
    print("\n2️⃣ Parsing URL...")
    try:
        parsed = urlparse(base_url)
        hostname = parsed.hostname
        port = parsed.port or (443 if parsed.scheme == 'https' else 80)
        print(f"  Hostname: {hostname}")
        print(f"  Port: {port}")
        print(f"  Scheme: {parsed.scheme}")
    except Exception as e:
        print(f"  ❌ URL parsing failed: {e}")
        sys.exit(1)
    
    # Test DNS
    print("\n3️⃣ Testing DNS Resolution...")
    if not test_dns("google.com"):
        print("  ⚠️ Cannot resolve google.com - check internet connection")
    
    if hostname:
        test_dns(hostname)
    
    # Test TCP connection
    print("\n4️⃣ Testing TCP Connection...")
    test_connection("8.8.8.8", 53)  # Google DNS
    if hostname:
        test_connection(hostname, port)
    
    # Test API
    print("\n5️⃣ Testing API Call...")
    test_api_call()
    
    print("\n" + "="*50)
    print("Diagnostics Complete")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
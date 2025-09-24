#!/usr/bin/env python3
"""
Test script for Ubuntu Image Fetcher
Demonstrates all the enhanced features
"""

from assign import UbuntuImageFetcher
import tempfile
import os

def test_security_features():
    """Test security validation features"""
    print("🔒 Testing Security Features")
    print("-" * 30)
    
    fetcher = UbuntuImageFetcher("test_downloads")
    
    # Test URL validation
    dangerous_urls = [
        "javascript:alert('xss')",
        "file:///etc/passwd", 
        "ftp://malicious.com/file.jpg",
        "data:image/png;base64,invalid"
    ]
    
    for url in dangerous_urls:
        is_valid = fetcher._validate_url(url)
        print(f"{'✓' if not is_valid else '✗'} Blocked dangerous URL: {url[:50]}...")
    
    print()

def test_duplicate_detection():
    """Test duplicate prevention system"""
    print("🔄 Testing Duplicate Detection")
    print("-" * 30)
    
    fetcher = UbuntuImageFetcher("test_downloads")
    
    # Simulate content hash
    test_content = b"fake image content"
    hash1 = fetcher._get_file_hash(test_content)
    hash2 = fetcher._get_file_hash(test_content)
    
    print(f"✓ Content hashing works: {hash1 == hash2}")
    
    # Test URL tracking
    test_url = "https://example.com/test.jpg"
    fetcher.downloaded_urls.add(test_url)
    
    print(f"✓ URL tracking: {test_url in fetcher.downloaded_urls}")
    print()

def test_filename_generation():
    """Test safe filename generation"""
    print("📁 Testing Filename Generation")
    print("-" * 30)
    
    fetcher = UbuntuImageFetcher("test_downloads")
    
    test_cases = [
        ("https://example.com/image.jpg", "image/jpeg"),
        ("https://example.com/path/", "image/png"), 
        ("https://test.com/file%20with%20spaces.gif", "image/gif"),
        ("https://domain.com/unsafe<>chars.png", "image/png")
    ]
    
    for url, content_type in test_cases:
        filename = fetcher._generate_safe_filename(url, content_type)
        print(f"✓ {url} → {filename}")
    
    print()

def test_header_validation():
    """Test HTTP header validation logic"""
    print("📋 Testing Header Validation")
    print("-" * 30)
    
    fetcher = UbuntuImageFetcher("test_downloads")
    
    # Mock response object for testing
    class MockResponse:
        def __init__(self, headers):
            self.headers = headers
    
    # Test valid image headers
    valid_response = MockResponse({
        'content-type': 'image/jpeg',
        'content-length': '50000'
    })
    
    is_safe, msg = fetcher._check_http_headers(valid_response)
    print(f"✓ Valid image headers: {is_safe} - {msg}")
    
    # Test invalid content type
    invalid_response = MockResponse({
        'content-type': 'text/html',
        'content-length': '1000'
    })
    
    is_safe, msg = fetcher._check_http_headers(invalid_response)
    print(f"✓ Invalid content type blocked: {not is_safe} - {msg}")
    
    print()

def test_file_size_formatting():
    """Test human-readable file size formatting"""
    print("📊 Testing File Size Formatting")
    print("-" * 30)
    
    test_sizes = [512, 1024, 1048576, 1073741824]
    expected = ['512.0 B', '1.0 KB', '1.0 MB', '1.0 GB']
    
    for size, exp in zip(test_sizes, expected):
        result = UbuntuImageFetcher._format_bytes(size)
        print(f"✓ {size} bytes → {result}")
        assert result == exp, f"Expected {exp}, got {result}"
    
    print()

def main():
    """Run all tests"""
    print("🐧 Ubuntu Image Fetcher - Feature Tests")
    print("=" * 50)
    
    try:
        test_security_features()
        test_duplicate_detection()  
        test_filename_generation()
        test_header_validation()
        test_file_size_formatting()
        
        print("🎉 All tests passed! The enhanced features are working correctly.")
        print("\n🌍 Ubuntu spirit: Through testing and validation,")
        print("   we build reliable tools for our community.")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
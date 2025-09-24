# Ubuntu-Inspired Image Fetcher

A respectful and secure image downloading tool built with Ubuntu principles of community, respect, and collaboration.

## 🌟 Features

### Challenge Requirements Implemented

#### 1. Multiple URL Handling
- **Batch Processing**: Download multiple images in a single session
- **Three Input Methods**:
  - Interactive one-by-one URL entry
  - Comma-separated URL list
  - File-based URL loading from text files
- **Progress Tracking**: Real-time progress display for batch operations

#### 2. Security Precautions for Unknown Sources
- **URL Validation**: Blocks dangerous schemes (javascript:, data:, file:, ftp:)
- **Content-Type Verification**: Only allows legitimate image MIME types
- **File Size Limits**: Maximum 10MB per file to prevent resource exhaustion
- **Safe Headers**: Proper User-Agent and respectful request headers
- **HEAD Request Pre-check**: Validates headers before downloading content
- **Streaming Downloads**: Memory-efficient handling of large files
- **Filename Sanitization**: Prevents directory traversal and invalid characters

#### 3. Duplicate Prevention System
- **Content-Based Detection**: SHA-256 hashing prevents identical files
- **URL Tracking**: Remembers previously downloaded URLs
- **Persistent History**: Saves download history across sessions
- **Filename Conflict Resolution**: Automatic numbering for name conflicts

#### 4. Important HTTP Headers Checking
- **Content-Type**: Validates image format before processing
- **Content-Length**: Checks file size before download
- **Content-Disposition**: Respects server filename suggestions
- **Security Headers**: Reports X-Frame-Options, X-Content-Type-Options
- **Response Status**: Proper HTTP status code handling

### Additional Ubuntu-Inspired Features

#### 🤝 Community-Focused Design
- **Clear Documentation**: Comprehensive code comments and user messages
- **Accessible Interface**: Multiple input methods for different user preferences
- **Inclusive Error Messages**: Helpful, non-technical error explanations
- **Progress Transparency**: Users always know what's happening

#### 🛡️ Respectful Web Interaction
- **Proper User-Agent**: Identifies as a respectful community tool
- **Timeout Management**: Prevents hanging connections
- **Connection Reuse**: Efficient session management
- **Rate Limiting Ready**: Foundation for future rate limiting features

#### 📊 Comprehensive Reporting
- **Detailed Summary**: Complete session statistics
- **Categorized Results**: Success, failure, and skip tracking
- **File Size Reporting**: Human-readable download sizes
- **Failure Analysis**: Specific error reasons for troubleshooting

## 🚀 Usage

### Basic Usage
```bash
python assign.py
```

### Input Methods

#### Method 1: Interactive Entry
```
Choose option (1-3): 1
Enter image URLs (press Enter twice when finished):
URL: https://example.com/image1.jpg
URL: https://example.com/image2.png
URL: [Press Enter to finish]
```

#### Method 2: Comma-Separated
```
Choose option (1-3): 2
Enter URLs separated by commas: https://example.com/image1.jpg, https://example.com/image2.png
```

#### Method 3: File Input
```
Choose option (1-3): 3
Enter path to text file containing URLs: test_urls.txt
```

### Example URL File Format
```
https://httpbin.org/image/jpeg
https://httpbin.org/image/png
https://httpbin.org/image/webp
```

## 🔧 Technical Implementation

### Security Features
- **Input Validation**: Multi-layer URL and content validation
- **Resource Limits**: Memory and storage protection
- **Safe File Handling**: Prevents overwrite and corruption
- **Error Isolation**: Robust exception handling per download

### Performance Optimizations
- **Streaming Downloads**: Low memory footprint for large files
- **Session Reuse**: HTTP connection efficiency
- **Chunked Processing**: 8KB chunks for optimal performance
- **HEAD Requests**: Pre-validation without full download

### File Management
- **Automatic Directory Creation**: Creates download folders as needed
- **Smart Naming**: URL-based and content-type-aware filenames
- **Conflict Resolution**: Automatic renaming for duplicates
- **History Tracking**: JSON-based download history persistence

## 🛡️ Error Handling

The program handles various error scenarios gracefully:

- **Network Issues**: Timeout, connection errors, DNS failures
- **HTTP Errors**: 404, 403, 500, and other status codes
- **Content Issues**: Invalid formats, oversized files
- **File System**: Permission issues, disk space, path problems
- **Security**: Malicious URLs, suspicious content types

## 📁 File Structure

```
Fetched_Images/
├── download_history.json     # Duplicate tracking
├── image_from_domain1.jpg    # Downloaded images
├── image_from_domain2.png
└── another_image_1.webp      # Auto-renamed duplicates
```

## 🐧 Ubuntu Philosophy Integration

This tool embodies core Ubuntu principles:

- **"I am because we are"**: Built for community benefit and sharing
- **Respect**: Handles user data and web resources responsibly  
- **Community**: Clear code and documentation for collaboration
- **Humanity**: Accessible interface and helpful error messages

## 📋 Requirements

- Python 3.7+
- `requests` library
- Standard library modules: `os`, `hashlib`, `mimetypes`, `json`, `pathlib`, `urllib.parse`, `typing`

## 🔒 Security Considerations

- Only downloads from HTTP/HTTPS URLs
- Validates file types before saving
- Limits file sizes to prevent abuse
- Sanitizes filenames for filesystem safety
- Uses secure hashing for duplicate detection
- Implements proper timeout handling

## 🤝 Contributing

This tool is built with Ubuntu's collaborative spirit. Contributions that maintain security, accessibility, and respectful web practices are welcome.

## 📄 License

Built in the spirit of Ubuntu - for the community, by the community.
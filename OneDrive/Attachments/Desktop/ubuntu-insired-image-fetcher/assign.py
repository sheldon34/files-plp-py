import requests
import os
import hashlib
import mimetypes
import json
from urllib.parse import urlparse, urljoin
from pathlib import Path
from typing import List, Dict, Set, Tuple, Optional

class UbuntuImageFetcher:
    """
    Ubuntu-inspired Image Fetcher
    
    Embodying Ubuntu principles:
    - Community: Sharing knowledge through clear, documented code
    - Respect: Handling user input and web resources responsibly
    - Collaboration: Building tools that serve the greater good
    """
    
    def __init__(self, download_dir: str = "Fetched_Images"):
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(exist_ok=True)
        
        # Track downloaded files to prevent duplicates
        self.downloaded_hashes: Set[str] = set()
        self.downloaded_urls: Set[str] = set()
        
        # Load existing download history
        self._load_download_history()
        
        # Allowed image MIME types for security
        self.allowed_mime_types = {
            'image/jpeg', 'image/jpg', 'image/png', 'image/gif', 
            'image/webp', 'image/bmp', 'image/svg+xml', 'image/tiff'
        }
        
        # Maximum file size (10MB) for security
        self.max_file_size = 10 * 1024 * 1024
        
        # Session with proper headers for respectful web scraping
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Ubuntu-ImageFetcher/1.0 (Respectful Community Tool)',
            'Accept': 'image/*,*/*;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive'
        })

    def _load_download_history(self) -> None:
        """Load previously downloaded file hashes and URLs to prevent duplicates"""
        history_file = self.download_dir / "download_history.json"
        
        if history_file.exists():
            try:
                with open(history_file, 'r') as f:
                    history = json.load(f)
                    self.downloaded_hashes = set(history.get('hashes', []))
                    self.downloaded_urls = set(history.get('urls', []))
            except (json.JSONDecodeError, IOError) as e:
                print(f"⚠ Warning: Could not load download history: {e}")
                self.downloaded_hashes = set()
                self.downloaded_urls = set()

    def _save_download_history(self) -> None:
        """Save download history for future duplicate prevention"""
        history_file = self.download_dir / "download_history.json"
        
        try:
            history = {
                'hashes': list(self.downloaded_hashes),
                'urls': list(self.downloaded_urls)
            }
            with open(history_file, 'w') as f:
                json.dump(history, f, indent=2)
        except IOError as e:
            print(f"⚠ Warning: Could not save download history: {e}")

    def _validate_url(self, url: str) -> bool:
        """
        Validate URL for basic security checks
        
        Ubuntu principle: Respect for user security and privacy
        """
        try:
            parsed = urlparse(url)
            
            # Check for valid scheme
            if parsed.scheme not in ('http', 'https'):
                print(f"✗ Invalid URL scheme for {url}. Only HTTP/HTTPS allowed.")
                return False
            
            # Basic check for malicious patterns
            dangerous_patterns = ['javascript:', 'data:', 'file:', 'ftp:']
            if any(pattern in url.lower() for pattern in dangerous_patterns):
                print(f"✗ Potentially unsafe URL detected: {url}")
                return False
            
            return True
            
        except Exception as e:
            print(f"✗ URL validation error for {url}: {e}")
            return False

    def _check_http_headers(self, response: requests.Response) -> Tuple[bool, str]:
        """
        Check important HTTP headers before processing response
        
        Returns: (is_safe, reason)
        """
        headers = response.headers
        
        # Check Content-Type header
        content_type = headers.get('content-type', '').lower()
        mime_type = content_type.split(';')[0].strip()
        
        if mime_type not in self.allowed_mime_types:
            return False, f"Invalid content type: {content_type}. Expected image format."
        
        # Check Content-Length header
        content_length = headers.get('content-length')
        if content_length:
            try:
                size = int(content_length)
                if size > self.max_file_size:
                    return False, f"File too large: {size} bytes (max: {self.max_file_size})"
            except ValueError:
                print(f"⚠ Warning: Invalid Content-Length header: {content_length}")
        
        # Check for suspicious headers
        suspicious_headers = ['x-frame-options', 'x-content-type-options']
        security_info = []
        for header in suspicious_headers:
            if header in headers:
                security_info.append(f"{header}: {headers[header]}")
        
        if security_info:
            print(f"ℹ Security headers detected: {', '.join(security_info)}")
        
        # Check Content-Disposition for filename hints
        content_disposition = headers.get('content-disposition', '')
        if 'attachment' in content_disposition:
            print(f"ℹ Server suggests download: {content_disposition}")
        
        return True, "Headers validation passed"

    def _get_file_hash(self, content: bytes) -> str:
        """Generate SHA-256 hash of file content for duplicate detection"""
        return hashlib.sha256(content).hexdigest()

    def _generate_safe_filename(self, url: str, content_type: str) -> str:
        """
        Generate a safe filename based on URL and content type
        
        Ubuntu principle: Community-minded file naming for clarity
        """
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # Extract extension from content type if filename lacks one
        if not filename or '.' not in filename:
            extension = mimetypes.guess_extension(content_type.split(';')[0])
            if extension:
                if filename:
                    filename += extension
                else:
                    # Generate descriptive filename based on domain
                    domain = parsed_url.netloc.replace('www.', '').replace('.', '_')
                    filename = f"image_from_{domain}{extension}"
            else:
                filename = filename or "downloaded_image.jpg"
        
        # Sanitize filename for filesystem safety
        safe_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-_"
        filename = ''.join(c if c in safe_chars else '_' for c in filename)
        
        # Ensure filename isn't too long
        if len(filename) > 100:
            name, ext = os.path.splitext(filename)
            filename = name[:90] + ext
        
        return filename

    def _handle_duplicate_filename(self, filepath: Path) -> Path:
        """Handle filename conflicts by adding numbers"""
        counter = 1
        original_filepath = filepath
        
        while filepath.exists():
            name = original_filepath.stem
            suffix = original_filepath.suffix
            filepath = original_filepath.parent / f"{name}_{counter}{suffix}"
            counter += 1
        
        return filepath

    def fetch_single_image(self, url: str) -> Dict[str, any]:
        """
        Fetch a single image with comprehensive error handling and security checks
        
        Returns: Dictionary with status, message, and file info
        """
        result = {
            'url': url,
            'success': False,
            'message': '',
            'filepath': None,
            'skipped': False
        }
        
        try:
            # Validate URL
            if not self._validate_url(url):
                result['message'] = 'URL validation failed'
                return result
            
            # Check if URL already downloaded
            if url in self.downloaded_urls:
                result['message'] = 'Already downloaded (URL duplicate)'
                result['skipped'] = True
                return result
            
            print(f"🌐 Connecting to {url}")
            
            # Make HEAD request first to check headers without downloading content
            try:
                head_response = self.session.head(url, timeout=10, allow_redirects=True)
                if head_response.status_code == 200:
                    is_safe, safety_msg = self._check_http_headers(head_response)
                    if not is_safe:
                        result['message'] = f'Header validation failed: {safety_msg}'
                        return result
            except requests.exceptions.RequestException:
                # If HEAD fails, continue with GET (some servers don't support HEAD)
                pass
            
            # Fetch the image with streaming to handle large files safely
            response = self.session.get(url, timeout=30, stream=True)
            response.raise_for_status()
            
            # Validate headers on actual response
            is_safe, safety_msg = self._check_http_headers(response)
            if not is_safe:
                result['message'] = f'Response validation failed: {safety_msg}'
                return result
            
            # Download content with size monitoring
            content = bytearray()
            downloaded_size = 0
            
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    downloaded_size += len(chunk)
                    if downloaded_size > self.max_file_size:
                        result['message'] = f'File too large: {downloaded_size} bytes'
                        return result
                    content.extend(chunk)
            
            content = bytes(content)
            
            # Check for content duplicates
            file_hash = self._get_file_hash(content)
            if file_hash in self.downloaded_hashes:
                result['message'] = 'Already downloaded (content duplicate)'
                result['skipped'] = True
                return result
            
            # Generate safe filename
            content_type = response.headers.get('content-type', 'application/octet-stream')
            filename = self._generate_safe_filename(url, content_type)
            filepath = self.download_dir / filename
            
            # Handle filename conflicts
            filepath = self._handle_duplicate_filename(filepath)
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(content)
            
            # Update tracking sets
            self.downloaded_hashes.add(file_hash)
            self.downloaded_urls.add(url)
            
            result.update({
                'success': True,
                'message': f'Successfully downloaded ({len(content)} bytes)',
                'filepath': str(filepath),
                'size': len(content)
            })
            
        except requests.exceptions.Timeout:
            result['message'] = 'Request timed out - server may be slow or unresponsive'
        except requests.exceptions.ConnectionError:
            result['message'] = 'Connection error - check your internet connection'
        except requests.exceptions.HTTPError as e:
            result['message'] = f'HTTP error: {e.response.status_code} - {e.response.reason}'
        except requests.exceptions.RequestException as e:
            result['message'] = f'Network error: {str(e)}'
        except IOError as e:
            result['message'] = f'File system error: {str(e)}'
        except Exception as e:
            result['message'] = f'Unexpected error: {str(e)}'
        
        return result

    def fetch_multiple_images(self, urls: List[str]) -> Dict[str, List]:
        """
        Fetch multiple images with detailed reporting
        
        Ubuntu principle: Community benefit through batch processing
        """
        results = {
            'successful': [],
            'failed': [],
            'skipped': []
        }
        
        print(f"🎯 Processing {len(urls)} image URLs")
        print("─" * 50)
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] Processing: {url}")
            
            result = self.fetch_single_image(url)
            
            if result['success']:
                print(f"✓ {result['message']}")
                print(f"  📁 Saved to: {result['filepath']}")
                results['successful'].append(result)
            elif result['skipped']:
                print(f"⏭ Skipped: {result['message']}")
                results['skipped'].append(result)
            else:
                print(f"✗ Failed: {result['message']}")
                results['failed'].append(result)
        
        # Save download history after batch processing
        self._save_download_history()
        
        return results

    def print_summary(self, results: Dict[str, List]) -> None:
        """Print a comprehensive summary of the download session"""
        print("\n" + "═" * 60)
        print("📊 DOWNLOAD SESSION SUMMARY")
        print("═" * 60)
        
        successful = len(results['successful'])
        failed = len(results['failed'])
        skipped = len(results['skipped'])
        total = successful + failed + skipped
        
        print(f"✓ Successfully downloaded: {successful}")
        print(f"✗ Failed downloads: {failed}")
        print(f"⏭ Skipped (duplicates): {skipped}")
        print(f"📈 Total processed: {total}")
        
        if successful > 0:
            total_size = sum(r.get('size', 0) for r in results['successful'])
            print(f"💾 Total data downloaded: {self._format_bytes(total_size)}")
            print(f"📁 Download directory: {self.download_dir}")
        
        if results['failed']:
            print(f"\n🚨 Failed URLs:")
            for result in results['failed']:
                print(f"  • {result['url']}: {result['message']}")
        
        print("\n🌍 Ubuntu spirit: Through community and collaboration,")
        print("   we build tools that serve and respect one another.")

    @staticmethod
    def _format_bytes(size: int) -> str:
        """Format byte size in human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"


def get_urls_from_user() -> List[str]:
    """
    Get URLs from user with multiple input methods
    
    Ubuntu principle: Accessibility and user choice
    """
    print("🔗 URL Input Options:")
    print("1. Enter URLs one by one (press Enter twice when done)")
    print("2. Enter multiple URLs separated by commas")
    print("3. Read URLs from a text file")
    
    choice = input("\nChoose option (1-3): ").strip()
    urls = []
    
    if choice == "1":
        print("\nEnter image URLs (press Enter twice when finished):")
        while True:
            url = input("URL: ").strip()
            if not url:
                break
            urls.append(url)
    
    elif choice == "2":
        url_input = input("\nEnter URLs separated by commas: ").strip()
        urls = [url.strip() for url in url_input.split(',') if url.strip()]
    
    elif choice == "3":
        file_path = input("\nEnter path to text file containing URLs: ").strip()
        try:
            with open(file_path, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
            print(f"📄 Loaded {len(urls)} URLs from file")
        except IOError as e:
            print(f"✗ Could not read file: {e}")
            return []
    
    else:
        print("✗ Invalid choice")
        return []
    
    # Filter out empty URLs and validate basic format
    valid_urls = []
    for url in urls:
        if url and ('http://' in url or 'https://' in url):
            valid_urls.append(url)
        elif url:
            print(f"⚠ Skipping invalid URL format: {url}")
    
    return valid_urls


def main():
    """
    Main function embodying Ubuntu principles of community and respect
    """
    print("🐧 Welcome to the Ubuntu Image Fetcher")
    print("═" * 50)
    print("A tool for mindfully collecting images from the web")
    print("Built with Ubuntu principles of community, respect, and collaboration\n")
    
    # Initialize the fetcher
    fetcher = UbuntuImageFetcher()
    
    # Get URLs from user
    urls = get_urls_from_user()
    
    if not urls:
        print("❌ No valid URLs provided. Exiting gracefully.")
        return
    
    print(f"\n🎯 Ready to process {len(urls)} image(s)")
    
    # Confirm before proceeding
    if len(urls) > 5:
        confirm = input("⚠ Processing many URLs. Continue? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Operation cancelled by user.")
            return
    
    # Process the images
    try:
        results = fetcher.fetch_multiple_images(urls)
        fetcher.print_summary(results)
        
    except KeyboardInterrupt:
        print("\n\n⚠ Operation interrupted by user")
        print("Partial downloads may have been saved.")
    
    except Exception as e:
        print(f"\n💥 Unexpected error in main process: {e}")
        print("This helps us improve - please report this issue to the community.")


if __name__ == "__main__":
    main()
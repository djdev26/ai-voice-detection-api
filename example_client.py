#!/usr/bin/env python3
"""
Example client for AI Voice Detection API

Usage:
    python example_client.py <audio_file> <api_url> <api_key>

Example:
    python example_client.py sample.mp3 https://your-api.com your-api-key
"""

import sys
import requests
import base64
import json
from pathlib import Path

def detect_ai_voice(audio_file_path, api_url, api_key, language='en'):
    """
    Send audio file to AI Voice Detection API
    
    Args:
        audio_file_path: Path to audio file
        api_url: Base URL of the API
        api_key: API authentication key
        language: Language code (default: 'en')
    
    Returns:
        API response as dictionary
    """
    
    # Validate file exists
    audio_path = Path(audio_file_path)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_file_path}")
    
    # Determine audio format from extension
    audio_format = audio_path.suffix.lstrip('.').lower()
    if audio_format not in ['mp3', 'wav', 'ogg', 'flac', 'm4a']:
        raise ValueError(f"Unsupported audio format: {audio_format}")
    
    # Read and encode audio file
    print(f"📁 Reading audio file: {audio_file_path}")
    with open(audio_file_path, 'rb') as f:
        audio_data = f.read()
    
    file_size_mb = len(audio_data) / (1024 * 1024)
    print(f"📊 File size: {file_size_mb:.2f} MB")
    
    print(f"🔄 Encoding to base64...")
    audio_base64 = base64.b64encode(audio_data).decode('utf-8')
    
    # Prepare request
    url = f"{api_url.rstrip('/')}/detect"
    headers = {
        'x-api-key': api_key,
        'Content-Type': 'application/json'
    }
    
    payload = {
        'language': language,
        'audio_format': audio_format,
        'audio_base64': audio_base64
    }
    
    # Send request
    print(f"🌐 Sending request to: {url}")
    print(f"🔑 Using API key: {api_key[:10]}...")
    print(f"🗣️  Language: {language}")
    print(f"🎵 Format: {audio_format}")
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        
        print("\n" + "=" * 60)
        print("✅ SUCCESS - API Response:")
        print("=" * 60)
        print(json.dumps(result, indent=2))
        print("=" * 60)
        
        # Display key results
        if result.get('success') and 'data' in result:
            data = result['data']
            print("\n📊 Detection Results:")
            print(f"   AI Generated: {'Yes' if data.get('is_ai_generated') else 'No'}")
            print(f"   Confidence: {data.get('confidence', 0) * 100:.2f}%")
            print(f"   Language: {data.get('detected_language')}")
            print(f"   Duration: {data.get('audio_duration_seconds')} seconds")
        
        return result
        
    except requests.exceptions.RequestException as e:
        print(f"\n❌ ERROR: {str(e)}")
        if hasattr(e.response, 'text'):
            print(f"Response: {e.response.text}")
        raise

def main():
    """Main function"""
    
    if len(sys.argv) < 4:
        print("Usage: python example_client.py <audio_file> <api_url> <api_key> [language]")
        print("\nExample:")
        print("  python example_client.py sample.mp3 https://your-api.com your-api-key en")
        print("\nSupported languages:")
        print("  en, es, fr, de, it, pt, ru, ja, ko, zh, ar, hi")
        sys.exit(1)
    
    audio_file = sys.argv[1]
    api_url = sys.argv[2]
    api_key = sys.argv[3]
    language = sys.argv[4] if len(sys.argv) > 4 else 'en'
    
    try:
        detect_ai_voice(audio_file, api_url, api_key, language)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

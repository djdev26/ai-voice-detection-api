# AI-Generated Voice Detection API

A Flask-based REST API for detecting AI-generated voices in audio samples. This API supports multiple languages and audio formats.

## 🎯 Features

- ✅ Multi-language support (12+ languages)
- ✅ Multiple audio format support (MP3, WAV, OGG, FLAC, M4A)
- ✅ Base64 audio input
- ✅ API key authentication
- ✅ Docker support
- ✅ Easy deployment to cloud platforms
- ✅ Comprehensive error handling
- ✅ Health check endpoint

## 📁 Project Structure

```
.
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── DEPLOYMENT_GUIDE.md    # Detailed deployment instructions
├── test_api.py           # API test suite
└── README.md             # This file
```

## 🚀 Quick Start

### Local Development

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your API key:**
   ```bash
   export API_KEY=your-secure-api-key-2024
   ```

3. **Run the server:**
   ```bash
   python app.py
   ```

4. **Test the API:**
   ```bash
   python test_api.py http://localhost:5000 your-secure-api-key-2024
   ```

### Docker Deployment

1. **Build the image:**
   ```bash
   docker build -t ai-voice-detection .
   ```

2. **Run the container:**
   ```bash
   docker run -p 5000:5000 -e API_KEY=your-secure-api-key ai-voice-detection
   ```

## 🌐 Cloud Deployment

For detailed deployment instructions to various cloud platforms, see [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

**Supported Platforms:**
- ☁️ Render.com (Free tier available)
- 🚂 Railway.app (Free tier available)
- 🔷 Heroku
- 🐳 Any Docker-compatible platform

## 📡 API Documentation

### Base URL
```
https://your-deployed-api.com
```

### Authentication
All requests (except `/health`) require the `x-api-key` header:
```
x-api-key: your-api-key
```

### Endpoints

#### 1. Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "AI Voice Detection API",
  "version": "1.0.0"
}
```

#### 2. Detect AI Voice
```http
POST /detect
Content-Type: application/json
x-api-key: your-api-key
```

**Request Body:**
```json
{
  "language": "en",
  "audio_format": "mp3",
  "audio_base64": "base64_encoded_audio_data"
}
```

**Response (Success):**
```json
{
  "success": true,
  "data": {
    "is_ai_generated": false,
    "confidence": 0.9234,
    "detected_language": "en",
    "audio_format": "mp3",
    "audio_duration_seconds": 5.23
  },
  "message": "Voice detection completed successfully"
}
```

**Response (Error):**
```json
{
  "error": "Bad Request",
  "message": "Missing required fields: audio_base64"
}
```

### Supported Languages
`en`, `es`, `fr`, `de`, `it`, `pt`, `ru`, `ja`, `ko`, `zh`, `ar`, `hi`

### Supported Audio Formats
`mp3`, `wav`, `ogg`, `flac`, `m4a`

## 🧪 Testing

### Using the Test Suite

```bash
python test_api.py <base_url> <api_key>
```

Example:
```bash
python test_api.py https://your-api.onrender.com your-api-key
```

### Using cURL

```bash
# Health check
curl https://your-api.com/health

# Detect AI voice
curl -X POST https://your-api.com/detect \
  -H "Content-Type: application/json" \
  -H "x-api-key: your-api-key" \
  -d '{
    "language": "en",
    "audio_format": "mp3",
    "audio_base64": "'"$(base64 -i audio.mp3 | tr -d '\n')"'"
  }'
```

### Using Python

```python
import requests
import base64

# Read and encode audio
with open('audio.mp3', 'rb') as f:
    audio_base64 = base64.b64encode(f.read()).decode('utf-8')

# Make request
response = requests.post(
    'https://your-api.com/detect',
    headers={
        'x-api-key': 'your-api-key',
        'Content-Type': 'application/json'
    },
    json={
        'language': 'en',
        'audio_format': 'mp3',
        'audio_base64': audio_base64
    }
)

print(response.json())
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `API_KEY` | API authentication key | `your-secret-api-key-here` |
| `PORT` | Server port | `5000` |

### Customizing the Detection Logic

The current implementation uses placeholder logic. To integrate your actual AI model:

1. Open `app.py`
2. Find the `detect_ai_voice()` function
3. Replace the mock logic with your model:

```python
def detect_ai_voice(audio_data, language, audio_format):
    # Load your model
    model = load_your_model()
    
    # Process audio
    features = extract_features(audio_data)
    
    # Make prediction
    prediction = model.predict(features)
    
    return {
        'is_ai_generated': bool(prediction),
        'confidence': float(confidence_score),
        'detected_language': language,
        'audio_format': audio_format,
        'audio_duration_seconds': duration
    }
```

## 🔒 Security

- ✅ API key authentication
- ✅ Input validation
- ✅ Error handling
- ⚠️ **Important:** Always change the default API key before deployment
- 💡 Use environment variables for secrets
- 🔐 Enable HTTPS in production (automatic with cloud platforms)

## 📊 Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Invalid/missing API key |
| 404 | Not Found - Invalid endpoint |
| 405 | Method Not Allowed |
| 500 | Internal Server Error |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For deployment issues or questions, please refer to:
- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) - Comprehensive deployment instructions
- Test your API with the provided `test_api.py` script
- Check the health endpoint: `GET /health`

## 🎉 Next Steps

1. ✅ Deploy your API to a cloud platform
2. ✅ Update the API key
3. ✅ Test with the endpoint tester
4. ✅ Implement your AI detection model
5. ✅ Submit for evaluation

Good luck! 🚀

# Flask Chatbot Service

This is a standalone Flask application that provides the chatbot functionality for my portfolio website. It's designed to be deployed to AWS Lambda to offload chatbot processing from the main Django server.

## Features
- **Same API endpoint**: `/api/chatbot/` (matches Django URL pattern)
- **Same database**: Uses existing SQLite database
- **Same logic**: Ported from Django chatbot_views.py
- **Lambda ready**: Includes lambda_function.py for AWS deployment

## Local Testing

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variable**:
   ```bash
   set GEMINI_API_KEY=your_api_key_here
   ```

3. **Run Flask app**:
   ```bash
   python app.py
   ```

4. **Test endpoint**:
   ```bash
   curl -X POST http://localhost:5000/api/chatbot/ \
   -H "Content-Type: application/json" \
   -d '{"question": "What projects have you worked on?"}'
   ```

## Directory Structure
```
chatbot_flask/
├── app.py              # Main Flask application
├── models.py           # SQLAlchemy models (converted from Django)
├── chatbot_service.py  # Core chatbot logic
├── lambda_function.py  # AWS Lambda handler
├── requirements.txt    # Dependencies
├── db.sqlite3         # Copy of Django database
└── README.md          # This file
```

## Deployment to Lambda
1. Package all files except README.md
2. Upload to Lambda with Python 3.9+ runtime
3. Set handler to `lambda_function.lambda_handler`
4. Configure API Gateway to route `/api/chatbot/` to Lambda
5. Set GEMINI_API_KEY environment variable in Lambda

## Frontend Integration
Once deployed, update frontend to point to Lambda URL:
```javascript
// Change from Django URL
// const response = await fetch('/api/chatbot/', {...})

// To Lambda URL
const response = await fetch('https://your-lambda-url/api/chatbot/', {...})
```
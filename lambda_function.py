import json
from app import app

def lambda_handler(event, context):
    """AWS Lambda handler for the Flask app."""
    try:
        # Handle API Gateway event
        if 'httpMethod' in event:
            # Convert API Gateway event to Flask-compatible format
            from werkzeug.test import Client
            from werkzeug.wrappers import Response
            
            client = Client(app, Response)
            
            # Extract request data
            method = event['httpMethod']
            path = event['path']
            headers = event.get('headers', {})
            body = event.get('body', '')
            
            # Make request to Flask app
            if method == 'POST':
                response = client.post(
                    path,
                    data=body,
                    headers=headers,
                    content_type='application/json'
                )
            else:
                response = client.get(path, headers=headers)
            
            # Return API Gateway compatible response
            return {
                'statusCode': response.status_code,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
                    'Access-Control-Allow-Headers': 'Content-Type'
                },
                'body': response.get_data(as_text=True)
            }
        
        # Direct invocation (for testing)
        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Chatbot Lambda function is running'})
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
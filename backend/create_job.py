import json
import boto3
import uuid

# AWS DynamoDB Resource
dynamodb = boto3.resource('dynamodb', region_name='us-east-1') # Region define karna zaroori hai

# Table ka naam wahi rakhein jo aapke template.yaml mein hai
table = dynamodb.Table('JobsTable') 

def lambda_handler(event, context):
    try:
        # Debugging ke liye event print karein (CloudShell terminal mein dikhega)
        print("Event received:", event)
        
        body = json.loads(event.get('body', '{}'))
        title = body.get('title')
        budget = body.get('budget')
        
        if not title or not budget:
            return {
                'statusCode': 400,
                'headers': { 'Access-Control-Allow-Origin': '*' },
                'body': json.dumps({'error': 'Title and Budget are required'})
            }
        
        job_id = str(uuid.uuid4())
        
        item = {
            'JobId': job_id,
            'Title': title,
            'Budget': str(budget),
            'Status': 'Escrow Locked'
        }
        
        # Data save karein
        table.put_item(Item=item)
        
        return {
            'statusCode': 201,
            'headers': { 'Access-Control-Allow-Origin': '*' },
            'body': json.dumps({'message': 'Job posted & Escrow Locked successfully!', 'jobId': job_id})
        }
    except Exception as e:
        print("Error:", str(e))
        return {
            'statusCode': 500,
            'headers': { 'Access-Control-Allow-Origin': '*' },
            'body': json.dumps({'error': str(e)})
        }
import json
import boto3

# DynamoDB ko explicitly region batana behtar hota hai
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')

# Table ka naam wahi rakhein jo aapke template.yaml mein hai
table = dynamodb.Table('JobsTable') 

def lambda_handler(event, context):
    try:
        # DynamoDB table se data fetch karna
        response = table.scan()
        jobs = response.get('Items', [])
        
        return {
            'statusCode': 200,
            'headers': { 
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,GET'
            },
            'body': json.dumps(jobs)
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': { 'Access-Control-Allow-Origin': '*' },
            'body': json.dumps({'error': str(e)})
        }
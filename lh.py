import os
import json
import urllib3

http = urllib3.PoolManager()

def lambda_handler(event, context):
    # print("Event received:", event)
    
    if 'body' in event:
        payload = json.loads(event['body'])
    else:
        payload = event
    
    try:
        issue_url = payload['issue']['html_url']
        print(f"Issue URL: {issue_url}")
    except KeyError:
        print("No issue found in payload.")
        return {
            'statusCode': 400,
            'body': 'No issue URL in payload'
        }
    
    slack_url = os.environ.get("SLACK_URL")
    if not slack_url:
        print("SLACK_URL environment variable not set")
        return {
            'statusCode': 500,
            'body': 'SLACK_URL not set'
        }
    
    slack_message = {
        "text": f"Issue Created: {issue_url}"
    }
    
    response = http.request(
        'POST',
        slack_url,
        body=json.dumps(slack_message),
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"Slack response status: {response.status}")
    
    return {
        'statusCode': 200,
        'body': f"Sent to Slack: {issue_url}"
    }

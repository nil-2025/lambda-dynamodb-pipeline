import json
import os
import uuid
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])

def response(body, status=200, content_type="application/json"):
    return {
        "statusCode": status,
        "statusDescription": f"{status} OK",
        "isBase64Encoded": False,
        "headers": {"Content-Type": content_type},
        "body": body
    }

def lambda_handler(event, context):
    path = event.get("path", "/")
    method = event.get("httpMethod", "GET")

    # UI
    if path == "/" and method == "GET":
        with open("static/index.html") as f:
            return response(f.read(), content_type="text/html")

    # Create item
    if path == "/api/item" and method == "POST":
        body = json.loads(event["body"])
        item = {
            "id": str(uuid.uuid4()),
            "value": body["value"]
        }
        table.put_item(Item=item)
        return response(json.dumps(item))

    # Read items
    if path == "/api/item" and method == "GET":
        items = table.scan()["Items"]
        return response(json.dumps(items))

    return response("Not Found", 404)

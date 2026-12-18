import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("visitors")

def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}
    name = params.get("name", "stranger")

    response = table.update_item(
        Key={"name": name},
        UpdateExpression="ADD visits :one",
        ExpressionAttributeValues={":one": 1},
        ReturnValues="UPDATED_NEW"
    )
    visits = int(response["Attributes"]["visits"])

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"message": f"Hello {name}, you are visit #{visits}"})
    }
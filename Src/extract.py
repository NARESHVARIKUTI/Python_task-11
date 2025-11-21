import boto3
import pandas as pd

def export_dynamodb_to_csv(customer_data):
    # Connect to DynamoDB
    dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")
    table = dynamodb.Table(customer_data)

    # Scan entire table
    response = table.scan()
    items = response.get("Items", [])

    # Handle pagination
    while "LastEvaluatedKey" in response:
        response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
        items.extend(response.get("Items", []))

    # Convert to DataFrame
    df = pd.DataFrame(items)


    return df


# ---- CALL FUNCTION ----
df = export_dynamodb_to_csv("customer_data")
print(df.head())

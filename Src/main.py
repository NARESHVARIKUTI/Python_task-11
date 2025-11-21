from extract import export_dynamodb_to_csv
from transform import extracting_data_from_dynamo
from load import load_data_into_mysql

# Step 1: Extract raw data from DynamoDB  
extract_data = export_dynamodb_to_csv("customer_data")   # pass table name

# Step 2: Transform the extracted data  
transform_customer_data = extracting_data_from_dynamo(extract_data)

load_data_into_mysql(transform_customer_data)



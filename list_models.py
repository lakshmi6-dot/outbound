import boto3
import os
from dotenv import load_dotenv

# Load .env file to get credentials and CA bundle path
load_dotenv()

# Check for the CA bundle file
ca_bundle_path = os.getenv('AWS_CA_BUNDLE')
if not ca_bundle_path or not os.path.exists(ca_bundle_path):
    print(f"Error: CA bundle file not found at path: {ca_bundle_path}")
    print("Please ensure AWS_CA_BUNDLE is set correctly in your .env file.")
    exit()

print("Attempting to connect to AWS Bedrock to list models...")

try:
    # Create a boto3 client, it will automatically use env vars for credentials
    # and the AWS_CA_BUNDLE for SSL verification.
    bedrock_client = boto3.client(
        'bedrock',
        region_name=os.getenv('AWS_DEFAULT_REGION', 'us-east-1'),
        verify=ca_bundle_path # Explicitly pass the verify parameter
    )

    response = bedrock_client.list_foundation_models()

    print("\n--- Available Bedrock Models ---")
    for model in response['modelSummaries']:
        # The modelId is what you use in the Strands Agent
        print(f"Model ID: {model['modelId']}")
    print("------------------------------\n")

except Exception as e:
    print(f"\nAn error occurred: {e}")
    print("\nTroubleshooting:")
    print("1. Verify your AWS credentials and region in the .env file.")
    print("2. Ensure the AWS_CA_BUNDLE path in .env is correct.")
    print("3. Check your IAM permissions for 'bedrock:ListFoundationModels'.")


#NOT NEEDED NOW
import os
from os import getenv
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
load_dotenv()

# Horizon connection configuration
HORIZON_API_BASE_URL = getenv('HORIZON_API_BASE_URL')
HORIZON_OAUTH_URL = getenv('HORIZON_OAUTH_URL')
HORIZON_CLIENT_ID = getenv('HORIZON_CLIENT_ID')
HORIZON_CLIENT_SECRET = getenv('HORIZON_CLIENT_SECRET')
HORIZON_GRANT_TYPE = getenv('HORIZON_GRANT_TYPE', 'client_credentials')
SSL_CERT_FILE = getenv('SSL_CERT_FILE')

def get_horizon_config():
    """
    Returns a dictionary containing Horizon connection configuration values.
    Raises ValueError if any required environment variables are missing.
    """
    config = {
        'api_base_url': HORIZON_API_BASE_URL,
        'oauth_url': HORIZON_OAUTH_URL,
        'client_id': HORIZON_CLIENT_ID,
        'client_secret': HORIZON_CLIENT_SECRET,
        'grant_type': HORIZON_GRANT_TYPE,
        'ssl_cert_file': str(Path(__file__).parent / SSL_CERT_FILE) if SSL_CERT_FILE else None
    }
    
    # Check if any required values are missing
    missing_vars = [k for k, v in config.items() if v is None]
    if missing_vars:
        raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
    
    return config

# Verify configuration on module load
def ensure_aws_credentials_from_env():
    """
    Ensure AWS-related environment variables from .env (or the environment)
    are present in os.environ so botocore/boto3 can pick them up.

    Returns True if both AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are present.
    """
    aws_access_key_id = getenv('AWS_ACCESS_KEY_ID')
    aws_secret_access_key = getenv('AWS_SECRET_ACCESS_KEY')
    aws_session_token = getenv('AWS_SESSION_TOKEN')
    aws_default_region = getenv('AWS_DEFAULT_REGION')

    # Only set into os.environ if the value exists (load_dotenv() already loaded .env)
    if aws_access_key_id:
        os.environ.setdefault('AWS_ACCESS_KEY_ID', aws_access_key_id)
    if aws_secret_access_key:
        os.environ.setdefault('AWS_SECRET_ACCESS_KEY', aws_secret_access_key)
    if aws_session_token:
        os.environ.setdefault('AWS_SESSION_TOKEN', aws_session_token)
    if aws_default_region:
        os.environ.setdefault('AWS_DEFAULT_REGION', aws_default_region)

    return bool(aws_access_key_id and aws_secret_access_key)

try:
    # Populate os.environ from .env for AWS if present
    aws_creds_present = ensure_aws_credentials_from_env()

    if aws_creds_present:
        print("AWS credentials loaded from environment.")
    else:
        print("Warning: AWS credentials not found in environment. If you expect to call AWS APIs, set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY in your .env or environment.")

    # Try to validate Horizon config now but don't make import-time failures
    # fatal. get_horizon_config() will raise if called and missing values.
    try:
        config = get_horizon_config()
        print("Horizon configuration loaded successfully.")
    except Exception as e:
        # Leave the module importable; provide a clear message for later failures
        print(f"Warning: Horizon configuration incomplete: {e}")
except Exception:
    # Unexpected errors should still propagate
    raise
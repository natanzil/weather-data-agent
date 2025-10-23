"""
Configuration loader for Weather Data Agent
Loads environment variables and validates required credentials
"""

import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for the Weather Data Agent"""

    # Anthropic API Configuration
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')

    # Google Cloud Configuration
    GOOGLE_APPLICATION_CREDENTIALS = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')

    # BigQuery Configuration
    BIGQUERY_PROJECT = 'bigquery-public-data'
    BIGQUERY_DATASET = 'noaa_gsod'
    BIGQUERY_TABLE = 'gsod2024'

    # Output Configuration
    OUTPUT_DIR = Path(__file__).parent / 'outputs'
    PROMPTS_DIR = Path(__file__).parent / 'prompts'

    # Query Limits (for POC)
    MAX_QUERY_ROWS = 10000

    @classmethod
    def validate(cls):
        """Validate that all required configuration is present"""
        errors = []

        if not cls.ANTHROPIC_API_KEY:
            errors.append("ANTHROPIC_API_KEY not found in environment variables")

        # Google credentials are optional if using Application Default Credentials
        if not cls.GOOGLE_APPLICATION_CREDENTIALS:
            print("Warning: GOOGLE_APPLICATION_CREDENTIALS not set. Will attempt to use Application Default Credentials.")

        # Create output directory if it doesn't exist
        cls.OUTPUT_DIR.mkdir(exist_ok=True)

        if errors:
            raise ValueError(f"Configuration errors:\n" + "\n".join(f"  - {e}" for e in errors))

        return True

    @classmethod
    def get_bigquery_table_path(cls):
        """Get the full BigQuery table path"""
        return f"{cls.BIGQUERY_PROJECT}.{cls.BIGQUERY_DATASET}.{cls.BIGQUERY_TABLE}"


# Validate configuration on import
if __name__ != "__main__":
    try:
        Config.validate()
        print("[OK] Configuration loaded successfully")
    except ValueError as e:
        print(f"[ERROR] Configuration error: {e}")
        print("\nPlease create a .env file with the following variables:")
        print("  ANTHROPIC_API_KEY=your_api_key_here")
        print("  GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account-key.json (optional)")

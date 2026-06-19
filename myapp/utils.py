import pandas as pd
import logging
from django.db import connection
from django.contrib.auth.models import User

logger = logging.getLogger(__name__)

def get_database_tables():
    """Get list of available database tables"""
    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public' 
                AND table_type = 'BASE TABLE'
                AND table_name NOT LIKE 'django_%'
                AND table_name NOT LIKE 'auth_%'
            """)
            tables = [row[0] for row in cursor.fetchall()]
        return tables
    except Exception as e:
        logger.error(f"Error getting database tables: {str(e)}")
        return ['claims_data', 'medical_claims', 'insurance_claims']

def get_full_table_data(table_name):
    """Get all data from a specific table"""
    try:
        with connection.cursor() as cursor:
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 1000")
            columns = [col[0] for col in cursor.description]
            data = cursor.fetchall()
        
        df = pd.DataFrame(data, columns=columns)
        return df
    except Exception as e:
        logger.error(f"Error getting table data for {table_name}: {str(e)}")
        return pd.DataFrame()

def safe_dataframe_to_dict(df):
    """Convert DataFrame to list of dictionaries safely"""
    try:
        # Replace NaN with None and convert to dict
        df = df.where(pd.notnull(df), None)
        return df.to_dict('records')
    except Exception as e:
        logger.error(f"Error converting DataFrame to dict: {str(e)}")
        return []

def safe_convert_value(value):
    """Safely convert any value to display-friendly format"""
    if value is None or pd.isna(value):
        return "N/A"
    try:
        return str(value)
    except:
        return "N/A"

def extract_clean_claim_id(claim_id):
    """Extract and clean claim ID from various formats"""
    if not claim_id:
        return "UNKNOWN"
    
    claim_str = str(claim_id).strip()
    
    # Remove any extra characters and get the core ID
    if claim_str.startswith('CLM_'):
        return claim_str
    elif claim_str.isdigit():
        return f"CLM_{claim_str.zfill(6)}"
    else:
        # Try to extract numbers
        import re
        numbers = re.findall(r'\d+', claim_str)
        if numbers:
            return f"CLM_{numbers[0].zfill(6)}"
        return claim_str
import psycopg2
from urllib.parse import urlparse

# Direct connection test to Neon
neon_url = "postgresql://neondb_owner:npg_QBDfpu71HFtr@ep-weathered-field-ahpb49c1-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

try:
    print("Attempting direct connection to Neon database...")

    # Parse the URL to extract connection parameters
    parsed = urlparse(neon_url)

    # Connect directly using psycopg2
    conn = psycopg2.connect(
        host=parsed.hostname,
        port=parsed.port,
        database=parsed.path[1:],  # Remove leading '/'
        user=parsed.username,
        password=parsed.password,
        sslmode='require'
    )

    cur = conn.cursor()
    cur.execute("SELECT version();")
    db_version = cur.fetchone()
    print(f"SUCCESS: Connected to database version: {db_version[0][:50]}...")

    # Test if it's Neon
    try:
        cur.execute("SELECT current_setting('neon.version');")
        neon_version = cur.fetchone()
        if neon_version:
            print(f"SUCCESS: Confirmed Neon serverless database - version: {neon_version[0]}")
        else:
            print("INFO: Connected to PostgreSQL (may not be Neon)")
    except:
        print("INFO: Connected to PostgreSQL (Neon-specific features not available)")

    cur.close()
    conn.close()
    print("SUCCESS: Direct Neon database connection test passed!")

except Exception as e:
    print(f"ERROR: Direct connection failed - {str(e)}")
    print("This may be due to incorrect credentials or network issues.")
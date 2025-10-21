# keep_alive.py
import os
from dotenv import load_dotenv
from faker import Faker
from supabase import create_client, Client
import datetime

# --- Load .env variables ---
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError("Missing SUPABASE_URL or SUPABASE_KEY in environment or .env file")

# --- Initialize Clients ---
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
fake = Faker()

def generate_user():
    """Generate random user details."""
    return {
        "full_name": fake.name(),
        "email": fake.unique.email(),
        "date_of_birth": fake.date_of_birth(minimum_age=18, maximum_age=90).isoformat(),
        "created_at": datetime.datetime.utcnow().isoformat(),
    }

def keep_alive():
    """Insert one random user to keep Supabase active."""
    user_data = generate_user()
    print("Generated user:", user_data)
    response = supabase.table("users").insert(user_data).execute()

    if hasattr(response, "error") and response.error:
        print("❌ Error:", response.error)
    else:
        print("✅ Successfully inserted user!")
        print(response.data)

if __name__ == "__main__":
    keep_alive()

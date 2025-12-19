from supabase import create_client
import requests
import os

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY", SUPABASE_KEY)

_supabase = None
_supabase_service = None

def _get_client():
    """Initialize Supabase client lazily"""
    global _supabase
    if _supabase is None:
        if not SUPABASE_URL or not SUPABASE_KEY:
            raise ValueError(
                "Supabase credentials not configured. "
                "Please set SUPABASE_URL and SUPABASE_KEY environment variables."
            )
        _supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
    return _supabase

def _get_service_client():
    """Initialize Supabase service client for storage operations"""
    global _supabase_service
    if _supabase_service is None:
        if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
            raise ValueError(
                "Supabase service credentials not configured. "
                "Please set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY environment variables."
            )
        _supabase_service = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
    return _supabase_service

def upload_image(image_url, topic, filename):
    """Télécharge une image depuis internet et l'upload sur Supabase Storage"""
    try:
        supabase = _get_service_client()  # Use service client for storage
        print(f"Downloading image from: {image_url}")
        res = requests.get(image_url, timeout=10)
        
        if res.status_code != 200:
            print(f"Failed to download image: Status {res.status_code}")
            return None
        
        path = f"{topic}/{filename}"
        print(f"Uploading to Supabase Storage at: {path}")
        
        try:
            supabase.storage.from_("quote-images").upload(path, res.content)
            public_url = supabase.storage.from_("quote-images").get_public_url(path)
            print(f"Successfully uploaded: {public_url}")
            return public_url
        except Exception as e:
            print(f"Storage upload error: {type(e).__name__}: {e}")
            print("\nTroubleshooting tips:")
            print("1. Make sure the 'quote-images' bucket exists in Supabase Storage")
            print("2. Check that you're using the service_role key for storage operations")
            print("3. Verify RLS policies or disable RLS for the bucket")
            return None
            
    except Exception as e:
        print(f"Unexpected error in upload_image: {type(e).__name__}: {e}")
        return None

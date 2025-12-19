from supabase import create_client
import os

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

_supabase = None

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

def insert_quote(quote_dict):
    """Insère une citation dans Supabase"""
    supabase = _get_client()
    data = supabase.table("quotes").insert(quote_dict).execute()
    return data

def get_quotes_by_topic(topic):
    """Récupère toutes les citations d'un sujet"""
    supabase = _get_client()
    response = supabase.table("quotes").select("*").eq("topic", topic).execute()
    return response.data

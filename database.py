import streamlit as st
from supabase import create_client


@st.cache_resource
def get_db_connection():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])


@st.cache_resource
def get_admin_connection():
    service_key = st.secrets.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if not service_key:
        return None
    return create_client(st.secrets["SUPABASE_URL"], service_key)


supabase = get_db_connection()
supabase_admin = get_admin_connection()

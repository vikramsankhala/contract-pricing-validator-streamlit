import streamlit as st
import os
from dotenv import load_dotenv
from streamlit_option_menu import option_menu
from validator import ContractPricingValidator
from ui_components import (
    show_dashboard,
    show_upload_contracts,
    show_view_contracts,
    show_run_validation,
    show_view_results,
    show_reports
)

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Contract Pricing Validator",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #c3e6cb;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #f5c6cb;
    }
</style>
""", unsafe_allow_html=True)

# Initialize the validator
@st.cache_resource
def get_validator():
    return ContractPricingValidator()

validator = get_validator()

def main():
    st.markdown('<h1 class="main-header">📋 Contract Pricing Validator</h1>', unsafe_allow_html=True)
    
    # Sidebar navigation
    with st.sidebar:
        st.title("Navigation")
        selected = option_menu(
            menu_title=None,
            options=["Dashboard", "Upload Contracts", "View Contracts", "Run Validation", "View Results", "Reports"],
            icons=["house", "cloud-upload", "file-earmark-text", "search", "graph-up", "bar-chart"],
            menu_icon="cast",
            default_index=0,
        )
    
    if selected == "Dashboard":
        show_dashboard(validator)
    elif selected == "Upload Contracts":
        show_upload_contracts(validator)
    elif selected == "View Contracts":
        show_view_contracts(validator)
    elif selected == "Run Validation":
        show_run_validation(validator)
    elif selected == "View Results":
        show_view_results(validator)
    elif selected == "Reports":
        show_reports(validator)

if __name__ == "__main__":
    main() 
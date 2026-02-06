import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json
from groq import Groq
import os

# Page configuration
st.set_page_config(
    page_title="DPCM - Data Principal Consent Management",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .status-consented {
        background-color: #4CAF50;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.85rem;
    }
    .status-denied {
        background-color: #f44336;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.85rem;
    }
    .status-withdrawn {
        background-color: #FF9800;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.85rem;
    }
    .status-not-delivered {
        background-color: #9E9E9E;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.85rem;
    }
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 2rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Groq client
def init_groq():
    """Initialize Groq client with API key"""
    api_key = os.getenv("GROQ_API_KEY", "")
    if not api_key:
        st.sidebar.warning("⚠️ Please enter your Groq API Key in the sidebar")
        return None
    return Groq(api_key=api_key)

# Sample data generation
@st.cache_data
def generate_sample_data():
    """Generate sample consent data"""
    data = {
        'S. No.': [1, 2, 3, 4, 5, 6, 7, 8],
        'Processing Activity': [
            'Car Insurance', 'Mediclaim', 'Travel Insurance', 'Home Loan',
            'Credit Card', 'Investment Portfolio', 'Mobile App Analytics', 'Newsletter'
        ],
        'File Manager': [
            'Priyanshu Kumar', 'nagma Kumar', 'nagma Kumar', 'Rahul Verma',
            'Priyanshu Kumar', 'Sanjay Patel', 'nagma Kumar', 'Priyanshu Kumar'
        ],
        'Name': [
            'Satyam Sharma', 'Satyam Sharma', 'Satyam Sharma', 'Amit Patel',
            'Priya Singh', 'Satyam Sharma', 'Rajesh Kumar', 'Neha Gupta'
        ],
        'E-Mail': [
            'satyam.sharma@yopmail.com', 'satyam.sharma@yopmail.com', 
            'satyam.sharma@yopmail.com', 'amit.patel@yopmail.com',
            'priya.singh@yopmail.com', 'satyam.sharma@yopmail.com',
            'rajesh.kumar@yopmail.com', 'neha.gupta@yopmail.com'
        ],
        'Phone': [
            '7987656545', '7987656545', '7987656545', '9876543210',
            '8765432109', '7987656545', '9123456789', '8234567890'
        ],
        'Consent/Issued On': [
            '03/17/2025 10:36:36', '03/17/2025 10:36:36', '03/17/2025 10:36:36',
            '03/18/2025 14:22:15', '03/19/2025 09:45:30', '03/20/2025 16:30:00',
            '03/21/2025 11:15:45', '03/22/2025 08:00:00'
        ],
        'Valid Till': [
            '04/17/2025 10:02:46', '04/17/2025 10:02:46', '04/17/2025 10:02:46',
            '04/18/2025 14:22:15', '04/19/2025 09:45:30', '04/20/2025 16:30:00',
            '04/21/2025 11:15:45', '04/22/2025 08:00:00'
        ],
        'Status': [
            'Consented', 'Deemed consent', 'Withdrawn', 'Consented',
            'Not Delivered', 'Consented', 'Deemed consent', 'Withdrawn'
        ]
    }
    return pd.DataFrame(data)

# LLM-powered consent analysis
def analyze_consent_with_llm(client, query, consent_data):
    """Use Groq LLM to analyze consent data and answer queries"""
    if not client:
        return "Please configure Groq API key to use AI analysis."
    
    # Prepare context
    consent_summary = f"""
    Total Consent Records: {len(consent_data)}
    Status Breakdown:
    - Consented: {len(consent_data[consent_data['Status'] == 'Consented'])}
    - Deemed Consent: {len(consent_data[consent_data['Status'] == 'Deemed consent'])}
    - Withdrawn: {len(consent_data[consent_data['Status'] == 'Withdrawn'])}
    - Not Delivered: {len(consent_data[consent_data['Status'] == 'Not Delivered'])}
    
    Sample Records:
    {consent_data.head(3).to_string()}
    """
    
    prompt = f"""You are an AI assistant for a Data Principal Consent Management (DPCM) system compliant with the Digital Personal Data Protection Act, 2023 (DPDPA).

Context about the consent data:
{consent_summary}

User Query: {query}

Please provide a helpful, accurate response about the consent data. Focus on:
- Compliance with DPDPA 2023
- Data principal rights
- Consent lifecycle management
- Regulatory requirements

Response:"""

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert in data privacy, consent management, and the Digital Personal Data Protection Act, 2023. Provide accurate, helpful responses about consent management."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=1024,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error in LLM analysis: {str(e)}"

# Generate consent insights with LLM
def generate_compliance_insights(client, consent_data):
    """Generate compliance insights using LLM"""
    if not client:
        return "Configure Groq API key for AI-powered insights."
    
    status_counts = consent_data['Status'].value_counts().to_dict()
    
    prompt = f"""As a DPDPA 2023 compliance expert, analyze this consent data:

Status Distribution:
{json.dumps(status_counts, indent=2)}

Total Records: {len(consent_data)}

Provide 3-4 key compliance insights and recommendations for improving consent management. Be specific and actionable."""

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a data privacy compliance expert specializing in DPDPA 2023."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=512,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error generating insights: {str(e)}"

# Main application
def main():
    # Header
    st.markdown('<div class="main-header">🔐 DPCM - Data Principal Consent Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Privacy Governance | Digital Personal Data Protection Act, 2023</div>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/6195/6195699.png", width=100)
        st.title("Navigation")
        
        # Groq API Key input
        st.subheader("🤖 AI Configuration")
        groq_api_key = st.text_input("Groq API Key", type="password", 
                                      help="Enter your Groq API key for LLM features")
        if groq_api_key:
            os.environ["GROQ_API_KEY"] = groq_api_key
        
        page = st.radio("Select Module", [
            "📊 Dashboard",
            "📝 Consent Records",
            "🤖 AI Assistant",
            "📈 Analytics",
            "⚙️ Templates"
        ])
        
        st.divider()
        
        # Processing activity filter
        st.subheader("Filters")
        processing_activity = st.selectbox(
            "Processing Activity",
            ["All", "Accounts", "Car Insurance", "Mediclaim", "Travel Insurance"]
        )
    
    # Initialize Groq client
    groq_client = init_groq()
    
    # Load data
    df = generate_sample_data()
    
    # Apply filters
    if processing_activity != "All":
        df_filtered = df[df['Processing Activity'] == processing_activity]
    else:
        df_filtered = df
    
    # Page routing
    if page == "📊 Dashboard":
        show_dashboard(df_filtered, groq_client)
    elif page == "📝 Consent Records":
        show_consent_records(df_filtered)
    elif page == "🤖 AI Assistant":
        show_ai_assistant(df, groq_client)
    elif page == "📈 Analytics":
        show_analytics(df_filtered)
    elif page == "⚙️ Templates":
        show_templates()

def show_dashboard(df, groq_client):
    """Display dashboard with metrics and charts"""
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        consented = len(df[df['Status'] == 'Consented'])
        st.metric("✅ Consented", consented, delta=None)
    
    with col2:
        deemed = len(df[df['Status'] == 'Deemed consent'])
        st.metric("📋 Deemed Consent", deemed)
    
    with col3:
        withdrawn = len(df[df['Status'] == 'Withdrawn'])
        st.metric("🚫 Withdrawn", withdrawn)
    
    with col4:
        not_delivered = len(df[df['Status'] == 'Not Delivered'])
        st.metric("⏳ Not Delivered", not_delivered)
    
    st.divider()
    
    # Charts row
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Processing Activity Status")
        # Bar chart
        activity_status = df.groupby(['Processing Activity', 'Status']).size().reset_index(name='Count')
        fig = px.bar(activity_status, x='Processing Activity', y='Count', color='Status',
                     color_discrete_map={
                         'Consented': '#4CAF50',
                         'Deemed consent': '#2196F3',
                         'Withdrawn': '#FF9800',
                         'Not Delivered': '#9E9E9E'
                     },
                     barmode='group')
        fig.update_layout(height=400, showlegend=True)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Status Summary")
        # Pie chart
        status_counts = df['Status'].value_counts()
        fig = go.Figure(data=[go.Pie(
            labels=status_counts.index,
            values=status_counts.values,
            marker=dict(colors=['#4CAF50', '#2196F3', '#9E9E9E', '#FF9800']),
            hole=0.4
        )])
        fig.update_layout(height=400, showlegend=True)
        st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # AI-powered insights
    if groq_client:
        with st.expander("🤖 AI-Powered Compliance Insights", expanded=False):
            if st.button("Generate Insights"):
                with st.spinner("Analyzing consent data..."):
                    insights = generate_compliance_insights(groq_client, df)
                    st.markdown(insights)

def show_consent_records(df):
    """Display consent records table"""
    st.subheader("Consent Records")
    
    # Action buttons
    col1, col2, col3 = st.columns([1, 1, 3])
    with col1:
        if st.button("🔍 Notice to seek consent"):
            st.info("Notice functionality - would trigger consent request workflow")
    with col2:
        if st.button("📥 Export"):
            csv = df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name="consent_records.csv",
                mime="text/csv"
            )
    
    st.divider()
    
    # Display table with styling
    st.dataframe(
        df,
        use_container_width=True,
        height=400,
        hide_index=True
    )
    
    # Pagination info
    st.caption(f"Showing {len(df)} of {len(df)} entries")

def show_ai_assistant(df, groq_client):
    """AI Assistant for consent management queries"""
    st.subheader("🤖 AI Consent Management Assistant")
    st.markdown("Ask questions about consent data, DPDPA compliance, or data principal rights.")
    
    if not groq_client:
        st.warning("⚠️ Please enter your Groq API key in the sidebar to use the AI Assistant.")
        st.info("""
        **Get your Groq API Key:**
        1. Visit [console.groq.com](https://console.groq.com)
        2. Sign up or log in
        3. Navigate to API Keys
        4. Create a new API key
        5. Paste it in the sidebar
        """)
        return
    
    # Suggested queries
    st.markdown("**Suggested Queries:**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📊 Analyze consent status"):
            query = "What is the current status of consents and what are the compliance implications?"
            st.session_state.ai_query = query
    
    with col2:
        if st.button("⚖️ DPDPA requirements"):
            query = "What are the key DPDPA 2023 requirements for consent management?"
            st.session_state.ai_query = query
    
    with col3:
        if st.button("🔄 Withdrawal process"):
            query = "How should we handle consent withdrawals according to DPDPA?"
            st.session_state.ai_query = query
    
    st.divider()
    
    # Chat interface
    if 'ai_query' not in st.session_state:
        st.session_state.ai_query = ""
    
    user_query = st.text_area(
        "Your Question:",
        value=st.session_state.ai_query,
        height=100,
        placeholder="e.g., How many consents are expiring this month?"
    )
    
    if st.button("🚀 Ask AI Assistant", type="primary"):
        if user_query:
            with st.spinner("🤖 AI is analyzing..."):
                response = analyze_consent_with_llm(groq_client, user_query, df)
                
                st.markdown("### 💡 AI Response:")
                st.markdown(response)
                
                # Show data context
                with st.expander("📊 Data Context Used"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Total Records", len(df))
                        st.metric("Consented", len(df[df['Status'] == 'Consented']))
                    with col2:
                        st.metric("Withdrawn", len(df[df['Status'] == 'Withdrawn']))
                        st.metric("Deemed Consent", len(df[df['Status'] == 'Deemed consent']))
        else:
            st.warning("Please enter a question.")
    
    st.divider()
    
    # Chat history
    st.markdown("### 💬 Recent Insights")
    st.info("""
    **Key Compliance Points:**
    - ✅ Consent must be freely given, specific, informed, and unambiguous
    - ✅ Data principals can withdraw consent at any time
    - ✅ Consent records must be maintained with timestamps
    - ✅ Notice must be clear and in plain language
    """)

def show_analytics(df):
    """Display advanced analytics"""
    st.subheader("📈 Advanced Analytics")
    
    tab1, tab2, tab3 = st.tabs(["Trends", "Activity Analysis", "Compliance Metrics"])
    
    with tab1:
        st.markdown("### Consent Trends Over Time")
        # Simulate trend data
        df['Date'] = pd.to_datetime(df['Consent/Issued On'])
        daily_consents = df.groupby(df['Date'].dt.date).size().reset_index(name='Count')
        
        fig = px.line(daily_consents, x='Date', y='Count', 
                      title="Daily Consent Requests",
                      markers=True)
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.markdown("### Processing Activity Distribution")
        activity_counts = df['Processing Activity'].value_counts()
        
        fig = px.bar(
            x=activity_counts.index,
            y=activity_counts.values,
            labels={'x': 'Processing Activity', 'y': 'Count'},
            title="Consent by Processing Activity"
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.markdown("### Compliance Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Consent rate
            total = len(df)
            consented = len(df[df['Status'].isin(['Consented', 'Deemed consent'])])
            consent_rate = (consented / total * 100) if total > 0 else 0
            
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=consent_rate,
                title={'text': "Consent Rate"},
                delta={'reference': 80},
                gauge={'axis': {'range': [None, 100]},
                       'bar': {'color': "darkblue"},
                       'steps': [
                           {'range': [0, 50], 'color': "lightgray"},
                           {'range': [50, 80], 'color': "gray"}],
                       'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 90}}
            ))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Withdrawal rate
            withdrawn = len(df[df['Status'] == 'Withdrawn'])
            withdrawal_rate = (withdrawn / total * 100) if total > 0 else 0
            
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=withdrawal_rate,
                title={'text': "Withdrawal Rate"},
                gauge={'axis': {'range': [None, 100]},
                       'bar': {'color': "orange"},
                       'steps': [
                           {'range': [0, 20], 'color': "lightgreen"},
                           {'range': [20, 50], 'color': "lightyellow"}]}
            ))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)

def show_templates():
    """Display consent templates"""
    st.subheader("⚙️ Consent Notice Templates")
    
    template_type = st.selectbox(
        "Select Template Type",
        ["Privacy Notice", "Consent Request", "Withdrawal Confirmation", "Data Access Request"]
    )
    
    st.divider()
    
    if template_type == "Privacy Notice":
        st.markdown("""
        ### Privacy Notice Template
        
        **Subject: Important - Privacy Notice for [Processing Activity]**
        
        Dear [Data Principal Name],
        
        In compliance with the Digital Personal Data Protection Act, 2023, we are writing to inform you about how we process your personal data.
        
        **Purpose of Processing:** [Purpose]
        
        **Categories of Personal Data:** [Data Categories]
        
        **Retention Period:** [Period]
        
        **Your Rights:**
        - Right to access your data
        - Right to correction
        - Right to erasure
        - Right to withdraw consent
        
        For any queries, please contact our Data Protection Officer at [Contact].
        
        Regards,
        [Organization Name]
        """)
        
        if st.button("📋 Copy Template"):
            st.success("Template copied to clipboard!")
    
    elif template_type == "Consent Request":
        st.markdown("""
        ### Consent Request Template
        
        **Subject: Consent Request for [Processing Activity]**
        
        Dear [Data Principal Name],
        
        We seek your consent to process your personal data for the following purpose:
        
        **Purpose:** [Specific Purpose]
        
        **Data to be Collected:**
        - [Data Category 1]
        - [Data Category 2]
        
        **How long we'll keep it:** [Period]
        
        **Your consent is voluntary.** You may withdraw consent at any time by [Withdrawal Method].
        
        [ ] I consent to the processing of my personal data as described above.
        
        Regards,
        [Organization Name]
        """)
        
        if st.button("📋 Copy Template"):
            st.success("Template copied to clipboard!")
    
    elif template_type == "Withdrawal Confirmation":
        st.markdown("""
        ### Consent Withdrawal Confirmation
        
        **Subject: Confirmation - Consent Withdrawal**
        
        Dear [Data Principal Name],
        
        We confirm that we have received and processed your request to withdraw consent for [Processing Activity].
        
        **Effective Date:** [Date]
        
        **Impact:** Your personal data will no longer be processed for this purpose. We will delete/anonymize your data within [Period] as per our retention policy.
        
        **Reference Number:** [Reference]
        
        If you have any questions, please contact us at [Contact].
        
        Regards,
        [Organization Name]
        """)
        
        if st.button("📋 Copy Template"):
            st.success("Template copied to clipboard!")

if __name__ == "__main__":
    main()

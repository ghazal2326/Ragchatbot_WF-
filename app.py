import streamlit as st
import os
from dotenv import load_dotenv
from agents.financial_analyst import FinancialAnalystAgent
from agents.risk_analyst import RiskAnalystAgent
from agents.business_strategist import BusinessStrategistAgent
from agents.query_router import QueryRouter
from utils.document_processor import DocumentProcessor
from utils.visualizations import VisualizationGenerator
import plotly.express as px
import pandas as pd

# Load environment variables
load_dotenv()

class WellsFargoChatbot:
    def __init__(self):
        self.document_processor = DocumentProcessor("data/wells_fargo-1.pdf")
        self.retriever = self.document_processor.get_retriever()
        self.router = QueryRouter()
        
        # Initialize agents
        self.financial_analyst = FinancialAnalystAgent(self.retriever)
        self.risk_analyst = RiskAnalystAgent(self.retriever)
        self.business_strategist = BusinessStrategistAgent(self.retriever)
        
        self.viz_generator = VisualizationGenerator()
    
    def process_query(self, query: str):
        """Process user query through appropriate agents"""
        
        # Route query to determine which agents should handle it
        agents_to_use = self.router.route_query(query)
        
        responses = []
        
        if "financial_analyst" in agents_to_use:
            responses.append(self.financial_analyst.analyze(query))
        
        if "risk_analyst" in agents_to_use:
            responses.append(self.risk_analyst.analyze(query))
            
        if "business_strategist" in agents_to_use:
            responses.append(self.business_strategist.analyze(query))
            
        return responses
    
    def generate_visualizations(self):
        """Generate sample visualizations based on report data"""
        
        # Sample data - in practice, you'd extract this from the document
        financial_metrics = {
            "Net Income": 19722,
            "Revenue": 82296,
            "ROTCE": 13.4,
            "Efficiency Ratio": 66
        }
        
        revenue_composition = {
            "Net Interest Income": 47676,
            "Noninterest Income": 34620
        }
        
        business_segments = {
            "Consumer Banking": {"Revenue": 36201, "Net Income": 7009},
            "Commercial Banking": {"Revenue": 12778, "Net Income": 4689},
            "Corporate Banking": {"Revenue": 19344, "Net Income": 7338},
            "Wealth Management": {"Revenue": 15436, "Net Income": 1902}
        }
        
        risk_metrics = {
            "CET1 Ratio": 11.07,
            "LCR": 125,
            "NPA Ratio": 0.87,
            "ACL/Loans": 1.60
        }
        
        return {
            "financial_metrics": self.viz_generator.create_financial_metrics_chart(financial_metrics),
            "revenue_composition": self.viz_generator.create_revenue_composition_chart(revenue_composition),
            "business_segments": self.viz_generator.create_business_segment_performance(business_segments),
            "risk_metrics": self.viz_generator.create_risk_metrics_chart(risk_metrics)
        }

def main():
    st.set_page_config(
        page_title="Wells Fargo 2024 Annual Report Analyzer",
        page_icon="🏦",
        layout="wide"
    )
    
    st.title("🏦 Wells Fargo 2024 Annual Report Analyzer")
    st.markdown("### Multi-Agent RAG System for Comprehensive Analysis")
    
    # Initialize chatbot
    if "chatbot" not in st.session_state:
        with st.spinner("Initializing Wells Fargo Analyzer..."):
            st.session_state.chatbot = WellsFargoChatbot()
            st.session_state.messages = []
            st.session_state.visualizations = st.session_state.chatbot.generate_visualizations()
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    app_mode = st.sidebar.selectbox(
        "Choose Analysis Mode",
        ["Chat Analysis", "Financial Overview", "Risk Analysis", "Strategic Insights"]
    )
    
    if app_mode == "Chat Analysis":
        display_chat_interface()
    elif app_mode == "Financial Overview":
        display_financial_overview()
    elif app_mode == "Risk Analysis":
        display_risk_analysis()
    elif app_mode == "Strategic Insights":
        display_strategic_insights()

def display_chat_interface():
    st.header("💬 Multi-Agent Chat Analysis")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "agent" in message:
                st.caption(f"Analyzed by: {message['agent']}")
    
    # Chat input
    if prompt := st.chat_input("Ask about Wells Fargo's 2024 performance..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get response from agents
        with st.chat_message("assistant"):
            with st.spinner("Consulting specialist agents..."):
                responses = st.session_state.chatbot.process_query(prompt)
                
                for response in responses:
                    st.subheader(f"🔍 {response['role']}")
                    st.markdown(response['analysis'])
                    with st.expander("View Source Context"):
                        st.text_area("", response['sources'], height=200)
                    
                    # Add to chat history
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": response['analysis'],
                        "agent": response['role']
                    })

def display_financial_overview():
    st.header("📊 Financial Performance Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(st.session_state.visualizations["financial_metrics"], use_container_width=True)
        st.plotly_chart(st.session_state.visualizations["revenue_composition"], use_container_width=True)
    
    with col2:
        st.plotly_chart(st.session_state.visualizations["business_segments"], use_container_width=True)
        
        # Key financial metrics table
        st.subheader("Key Financial Metrics")
        metrics_data = {
            "Metric": ["Net Income ($B)", "Revenue ($B)", "ROTCE (%)", "Efficiency Ratio (%)", "EPS ($)"],
            "2024": ["19.7", "82.3", "13.4", "66", "5.37"],
            "2023": ["19.1", "82.6", "13.1", "67", "4.83"],
            "Change": ["+3%", "-0.4%", "+0.3pp", "-1pp", "+11%"]
        }
        st.dataframe(pd.DataFrame(metrics_data), use_container_width=True)

def display_risk_analysis():
    st.header("🛡️ Risk Management Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(st.session_state.visualizations["risk_metrics"], use_container_width=True)
        
        # Risk metrics table
        st.subheader("Key Risk Metrics")
        risk_data = {
            "Metric": ["CET1 Ratio", "LCR", "NPA Ratio", "ACL/Loans", "Net Charge-offs"],
            "2024": ["11.07%", "125%", "0.87%", "1.60%", "0.52%"],
            "2023": ["11.43%", "125%", "0.88%", "1.61%", "0.37%"]
        }
        st.dataframe(pd.DataFrame(risk_data), use_container_width=True)
    
    with col2:
        st.subheader("Regulatory Progress")
        regulatory_data = {
            "Milestone": ["OCC Consent Order Closed", "Fed Consent Orders Closed", "CFPB Order Closed"],
            "Status": ["Completed", "Completed (2 orders)", "Completed"],
            "Date": ["Feb 2025", "Early 2025", "Jan 2025"]
        }
        st.dataframe(pd.DataFrame(regulatory_data), use_container_width=True)
        
        st.subheader("Risk Management Focus Areas")
        focus_areas = [
            "Building appropriate risk and control infrastructure",
            "Enhancing compliance risk management",
            "Strengthening operational risk controls",
            "Managing credit risk in commercial real estate",
            "Advancing cybersecurity capabilities"
        ]
        for area in focus_areas:
            st.markdown(f"• {area}")

def display_strategic_insights():
    st.header("🎯 Strategic Initiatives & Transformation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Key Strategic Priorities")
        priorities = [
            "**Business Simplification**: Exited non-strategic businesses and focused on core capabilities",
            "**Digital Transformation**: Enhanced mobile capabilities, digital account opening",
            "**Risk & Control Investment**: $2.5B+ additional spend since 2018",
            "**Talent Transformation**: Refreshed Operating Committee with new leadership",
            "**Customer Experience**: Branch refurbishment, Premier banking enhancements"
        ]
        for priority in priorities:
            st.markdown(f"• {priority}")
        
        st.subheader("Business Restructuring")
        restructuring = {
            "Action": ["Sold Asset Management", "Exited International Wealth", "Reduced Home Lending", "Expanded Credit Cards"],
            "Impact": ["Strategic focus", "Geographic optimization", "47% headcount reduction", "11 new cards launched"]
        }
        st.dataframe(pd.DataFrame(restructuring), use_container_width=True)
    
    with col2:
        st.subheader("Investment Highlights")
        investments = [
            "**Corporate & Investment Banking**: 75+ senior hires since 2019",
            "**Wealth Management**: 11,000+ financial advisors with technology enhancements",
            "**Commercial Banking**: Expansion in underpenetrated markets",
            "**Technology**: Digital and mobile platform enhancements",
            "**Branch Network**: 730 branches refurbished in 2024"
        ]
        for investment in investments:
            st.markdown(f"• {investment}")
        
        st.subheader("Growth Metrics")
        growth_data = {
            "Initiative": ["Credit Card Accounts", "Mobile Active Customers", "Zelle Transactions", "Investment Banking Fees"],
            "2024 Growth": ["2.4M new accounts", "+5%", "+22%", "+62%"],
            "Impact": ["$50.9B loans", "31.4M customers", "1B+ transactions", "$2.7B revenue"]
        }
        st.dataframe(pd.DataFrame(growth_data), use_container_width=True)

if __name__ == "__main__":
    main()
    
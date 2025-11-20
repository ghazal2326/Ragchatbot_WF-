import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import networkx as nx
from typing import Dict, List, Any

class VisualizationGenerator:
    @staticmethod
    def create_financial_metrics_chart(metrics_data: Dict[str, float]):
        """Create financial metrics bar chart"""
        fig = go.Figure(data=[
            go.Bar(name='2024', x=list(metrics_data.keys()), y=list(metrics_data.values()))
        ])
        
        fig.update_layout(
            title="Wells Fargo Key Financial Metrics 2024",
            xaxis_title="Metrics",
            yaxis_title="Values",
            template="plotly_white"
        )
        return fig
    
    @staticmethod
    def create_revenue_composition_chart(revenue_data: Dict[str, float]):
        """Create revenue composition pie chart"""
        fig = px.pie(
            values=list(revenue_data.values()),
            names=list(revenue_data.keys()),
            title="Revenue Composition 2024"
        )
        return fig
    
    @staticmethod
    def create_business_segment_performance(segment_data: Dict[str, Dict[str, float]]):
        """Create business segment performance chart"""
        df = pd.DataFrame(segment_data).T
        fig = px.bar(
            df,
            barmode="group",
            title="Business Segment Performance 2024"
        )
        return fig
    
    @staticmethod
    def create_risk_metrics_chart(risk_data: Dict[str, float]):
        """Create risk metrics chart"""
        fig = go.Figure(data=[
            go.Bar(x=list(risk_data.keys()), y=list(risk_data.values()))
        ])
        fig.update_layout(
            title="Risk Metrics Overview",
            template="plotly_white"
        )
        return fig
    
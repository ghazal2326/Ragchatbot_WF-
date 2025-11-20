from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from typing import Dict, Any, List

class QueryRouter:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4", temperature=0)
        
    def route_query(self, query: str) -> List[str]:
        """Route query to appropriate agents"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """Analyze the user's query and determine which specialist agents should handle it.
             Available agents:
             - Financial Analyst: For financial performance, metrics, earnings, revenue, profitability
             - Risk Analyst: For risk management, credit risk, regulatory compliance, controls
             - Business Strategist: For strategy, growth initiatives, competitive positioning, transformation
             
             Return a JSON list of agent names that should analyze this query."""),
            ("human", "Query: {query}")
        ])
        
        chain = prompt | self.llm
        response = chain.invoke({"query": query})
        
        # Parse response to get agent list
        # This is a simplified implementation - you might want to add more sophisticated parsing
        agents = []
        if "financial" in query.lower() or "revenue" in query.lower() or "profit" in query.lower():
            agents.append("financial_analyst")
        if "risk" in query.lower() or "regulatory" in query.lower() or "compliance" in query.lower():
            agents.append("risk_analyst")
        if "strategy" in query.lower() or "growth" in query.lower() or "business" in query.lower():
            agents.append("business_strategist")
            
        # If no specific match, use all agents
        if not agents:
            agents = ["financial_analyst", "risk_analyst", "business_strategist"]
            
        return agents
    
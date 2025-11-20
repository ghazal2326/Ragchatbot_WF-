from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.tools import Tool
from typing import Dict, Any

class RiskAnalystAgent:
    def __init__(self, retriever):
        self.retriever = retriever
        self.llm = ChatOpenAI(model="gpt-4", temperature=0)
        self.agent = self._create_agent()
    
    def _create_agent(self):
        """Create risk analysis agent"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a risk management expert specializing in banking risk assessment.
             Analyze Wells Fargo's risk profile, controls, and regulatory compliance.
             
             Key focus areas:
             - Credit risk metrics and trends
             - Operational risk management
             - Regulatory compliance and consent orders
             - Market risk and interest rate risk
             - Cybersecurity and information security
             - Risk governance framework
             
             Provide detailed risk assessment with specific metrics and regulatory developments."""),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])
        
        tools = [
            Tool(
                name="risk_data_retrieval",
                func=self._retrieve_risk_data,
                description="Retrieve risk management and regulatory data from Wells Fargo annual report"
            )
        ]
        
        agent = create_tool_calling_agent(self.llm, tools, prompt)
        return AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    def _retrieve_risk_data(self, query: str) -> str:
        """Retrieve relevant risk data"""
        docs = self.retriever.get_relevant_documents(query)
        return "\n\n".join([doc.page_content for doc in docs])
    
    def analyze(self, question: str) -> Dict[str, Any]:
        """Perform risk analysis"""
        response = self.agent.invoke({"input": question})
        return {
            "role": "Risk Analyst",
            "analysis": response["output"],
            "sources": self._retrieve_risk_data(question)
        }
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.tools import Tool
from typing import Dict, Any

class FinancialAnalystAgent:
    def __init__(self, retriever):
        self.retriever = retriever
        self.llm = ChatOpenAI(model="gpt-4", temperature=0)
        self.agent = self._create_agent()
    
    def _create_agent(self):
        """Create financial analysis agent"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a senior financial analyst specializing in banking and financial services. 
             Analyze Wells Fargo's financial performance, metrics, and strategic initiatives.
             
             Key focus areas:
             - Revenue and profitability trends
             - Business segment performance
             - Capital management and returns
             - Efficiency ratios and cost management
             - Strategic investments and growth initiatives
             
             Provide detailed, data-driven insights with specific numbers from the report."""),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])
        
        tools = [
            Tool(
                name="financial_data_retrieval",
                func=self._retrieve_financial_data,
                description="Retrieve financial data and metrics from Wells Fargo annual report"
            )
        ]
        
        agent = create_tool_calling_agent(self.llm, tools, prompt)
        return AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    def _retrieve_financial_data(self, query: str) -> str:
        """Retrieve relevant financial data"""
        docs = self.retriever.get_relevant_documents(query)
        return "\n\n".join([doc.page_content for doc in docs])
    
    def analyze(self, question: str) -> Dict[str, Any]:
        """Perform financial analysis"""
        response = self.agent.invoke({"input": question})
        return {
            "role": "Financial Analyst",
            "analysis": response["output"],
            "sources": self._retrieve_financial_data(question)
        }
        
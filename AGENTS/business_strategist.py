from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.tools import Tool
from typing import Dict, Any

class BusinessStrategistAgent:
    def __init__(self, retriever):
        self.retriever = retriever
        self.llm = ChatOpenAI(model="gpt-4", temperature=0)
        self.agent = self._create_agent()
    
    def _create_agent(self):
        """Create business strategy agent"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a business strategy expert focusing on banking and financial services.
             Analyze Wells Fargo's strategic initiatives, competitive positioning, and growth opportunities.
             
             Key focus areas:
             - Business transformation and simplification
             - Strategic investments in core businesses
             - Market positioning and competitive advantages
             - Growth initiatives and innovation
             - Customer experience and digital transformation
             - Regulatory and policy landscape impact
             
             Provide strategic insights with forward-looking perspectives."""),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])
        
        tools = [
            Tool(
                name="strategy_data_retrieval",
                func=self._retrieve_strategy_data,
                description="Retrieve strategic and business development data from Wells Fargo annual report"
            )
        ]
        
        agent = create_tool_calling_agent(self.llm, tools, prompt)
        return AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    def _retrieve_strategy_data(self, query: str) -> str:
        """Retrieve relevant strategy data"""
        docs = self.retriever.get_relevant_documents(query)
        return "\n\n".join([doc.page_content for doc in docs])
    
    def analyze(self, question: str) -> Dict[str, Any]:
        """Perform strategic analysis"""
        response = self.agent.invoke({"input": question})
        return {
            "role": "Business Strategist",
            "analysis": response["output"],
            "sources": self._retrieve_strategy_data(question)
        }
        
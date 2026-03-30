from langgraph.graph import StateGraph, START, END
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.nodes.chatbotnode import ChatBotNode

class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)
        
    def build_graph(self):
        """
        This is a basic ChatBot using LangGraph.
        This method initializes a chatbot
        """
        
        self.chatbot_node = ChatBotNode(self.llm)
        
        self.graph_builder.add_node("chatbot",self.chatbot_node.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END)
        
        return self.graph_builder
    
    def setup_graph(self, usecase):
        """
        set up the graph for the selected usecase
        """
        
        if usecase == "Basic ChatBot":
            self.graph_builder = StateGraph(State)
            self.build_graph()
            
        return self.graph_builder.compile()
        
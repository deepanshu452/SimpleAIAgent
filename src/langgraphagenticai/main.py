import streamlit as st
from src.langgraphagenticai.ui.streamlitui.uiloader import LoadStreamlitUI
from src.langgraphagenticai.llms.groq.groq_llm import GroqLLM
from src.langgraphagenticai.graph.graphbuilder import GraphBuilder
from src.langgraphagenticai.ui.streamlitui.uidisplay import DisplayResult


def load_langgraph_agenticai_app():
    """Loads and runs Agentic AI application using streamlit UI.
    This function initializes the UI, handels user input, configure the LLM model,
    set up the graph based on the selected usecase, and displays the output while
    implementing exception handling for robustness.
    """
    
    ui = LoadStreamlitUI()
    user_input = ui.load_streamlit_ui()
    
    if not user_input:
        st.error("Error: please load the user input from the UI")
        return
    
    user_message = st.chat_input("enter your message")
    
    if user_message:
        try:
            groq_llm_obj = GroqLLM(user_control_inputs=user_input)
            model = groq_llm_obj.get_llm_model()
            
            if not model:
                st.error("Error: LLM model is not initialized")
                return
            
            # initilize and setup graph based on usecase
            usecase = user_input.get("selected_usecase")
            
            if not usecase:
                st.error("Error: No usecase selected")
                return
            
            # graph builder
            
            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResult(usecase,graph,user_message).display_result_on_ui()
                
            except Exception as ex:
                st.error(f"Error: Graph setup failed, {ex}")
                return
            
            
        except Exception as ex:
            st.error(f"Error: Graph setup failed, {ex}")
            return
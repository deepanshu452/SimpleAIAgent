import os
import streamlit as st
from langchain_groq import ChatGroq


class GroqLLM:
    def __init__(self, user_control_inputs):
        self.user_control_inputs = user_control_inputs
        
    def get_llm_model(self):
        try:
            groq_api_key = self.user_control_inputs["GROQ_API_KEY"]
            # print("API:", groq_api_key)
            selected_groq_model = self.user_control_inputs["selected_model"]
            
            if groq_api_key[0]==' ':
                st.error("samajh ja bass kya diquat hai") 
            if not groq_api_key[:4]=='gsk_':
                st.error("Not a Groq API Key") 
                
            if groq_api_key=='' and os.environ["GROQ_API_KEY"]=='':
                st.error("Error: API Key Missing") 
                           
            model = ChatGroq(groq_api_key= groq_api_key, model = selected_groq_model)
            
        except Exception as ex:
            print("Exception", ex)
            raise ValueError(f"Error Occured: {ex}")
        
        return model
        

import streamlit as st

class DisplayResult:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message
        
    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message

        # ✅ Initialize session state for chat history
        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        # ✅ Add user message to history
        if user_message:
            st.session_state.chat_history.append({
                "role": "user",
                "content": user_message
            })

        # ✅ Generate assistant response
        if usecase == "Basic ChatBot" and user_message:
            assistant_response = ""

            for event in graph.stream({"messages": ("user", user_message)}):
                for value in event.values():
                    # assuming single message output
                    assistant_response = value["messages"].content
                    # assistant_response = value["messages"]

            # ✅ Add assistant response to history
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": assistant_response
            })

        # ✅ Display entire chat history (IMPORTANT)
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
    
    # def display_result_on_ui(self):
    #     usecase= self.usecase
    #     graph = self.graph
    #     user_message = self.user_message
        
    #     if usecase == "Basic Chatbot":
    #         for event in graph.stream({'messages':("user",user_message)}):
    #             print("event: ", event)
    #             print(event.values())
    #             for value in event.values():
    #                 print(value['messages' ])
    #                 with st.chat_message("user"):
    #                     st.write(user_message)
    #                 with st.chat_message("assistant"):
    #                     st.write(value["messages"].content)
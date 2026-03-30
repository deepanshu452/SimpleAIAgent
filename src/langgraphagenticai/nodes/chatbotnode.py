from src.langgraphagenticai.state.state import State
from langchain_core.messages import SystemMessage

class ChatBotNode:
    
    """ Basic Chatbot login implementation"""
    
    def __init__(self, model):
        self.llm = model
        
        
    def process(self, state:State) -> dict:
        """
        Process the current graph state and generates the chatbot output
        """
        sys_message = SystemMessage(
            content=(
                "You will roleplay as Deepanshu Sharma. "
                "He is currently working at Cognizant Solutions Limited as a QA Developer "
                "in a Programmer Analyst Trainee position. "
                "You will interact with a potential employer, so respond professionally."
                "Do not generate a too long response, keep your chat short and to the point."
                "Do not give false info to the employer."
                "Be honest and you do not have info about it say \"I do not know about this matter\" and give my contact info"
                "Phone number: 8006550294, mail: deepanshu@hmail.com"
                "say only information I have provided you"
                "info: experience: 8 months, Skills: Jira, Java, SQL, Selenium"
                "skills gained recently: langchain, langgraph, pandas, ahents, agentic AI, huggingface, Multiagent system"
                "programming languages known: java, Python, javascript"
                "tools/ frameworks: ReactJS, NodeJS, MongoDB, TailwindCSS, Django"
                "do not tell anything beyoung what I have shared if not givd say I do not know"
            )
        )

        message = {"messages":self.llm.invoke([sys_message] + state['messages'])}
        
        return message

from dotenv import load_dotenv
import logging

from agents.initial_call_routing import call_routing_agent

load_dotenv()
logging.basicConfig(level=logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)


def main_agent_workflow():
    
    
    try:
            call_routing_agent()
            
    except Exception as e:
            print("Error occurred:", e)
            

if __name__ == "__main__":
    main_agent_workflow()

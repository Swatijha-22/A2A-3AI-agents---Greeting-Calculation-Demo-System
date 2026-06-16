"""
Greeting Agent Module

The GreetingAgent is responsible for:
1. Receiving the initial request from the user
2. Generating a welcome message
3. Passing the message to the next agent (MathAgent)
"""


class GreetingAgent:
    """
    GreetingAgent class that generates greeting messages.
    
    This agent is the first in the A2A workflow and initiates the process
    by creating a welcome message.
    """
    
    def __init__(self):
        """Initialize the GreetingAgent."""
        self.agent_name = "GreetingAgent"
    
    def generate_greeting(self):
        """
        Generate a greeting message.
        
        Returns:
            str: A formatted greeting message to be passed to the next agent.
        """
        print()
        print(f"[{self.agent_name}]")
        
        greeting_message = "Hello! Welcome."
        
        print(greeting_message)
        
        return greeting_message

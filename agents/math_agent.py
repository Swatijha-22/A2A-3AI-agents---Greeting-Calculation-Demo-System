"""
Math Agent Module

The MathAgent is responsible for:
1. Receiving a message from the GreetingAgent
2. Performing a simple calculation
3. Passing the result to the SummaryAgent
"""


class MathAgent:
    """
    MathAgent class that performs mathematical calculations.
    
    This agent is the second in the A2A workflow. It receives a greeting
    message, performs a calculation, and passes the result to the next agent.
    """
    
    def __init__(self):
        """Initialize the MathAgent."""
        self.agent_name = "MathAgent"
    
    def process_and_calculate(self, greeting_message, operand1, operand2):
        """
        Process the received greeting message and perform a calculation.
        
        This method:
        1. Receives the greeting message
        2. Performs addition on user-provided operands
        3. Creates a result message to pass to the next agent
        
        Args:
            greeting_message (str): The message received from GreetingAgent
            operand1 (float): First number for calculation
            operand2 (float): Second number for calculation
            
        Returns:
            str: A formatted result message containing the calculation result
        """
        print()
        print(f"[{self.agent_name}]")
        
        # Perform the addition calculation
        result = operand1 + operand2
        
        # Format numbers as integers if they are whole numbers
        op1_display = int(operand1) if operand1 == int(operand1) else operand1
        op2_display = int(operand2) if operand2 == int(operand2) else operand2
        result_display = int(result) if result == int(result) else result
        
        result_message = f"{op1_display} + {op2_display} = {result_display}"
        
        print(result_message)
        
        return result_message

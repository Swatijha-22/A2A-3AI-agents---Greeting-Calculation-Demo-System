"""
Summary Agent Module

The SummaryAgent is responsible for:
1. Receiving the calculation result from the MathAgent
2. Generating a final summary message
3. Returning the output to the user
"""


class SummaryAgent:
    """
    SummaryAgent class that generates summary messages.
    
    This agent is the final in the A2A workflow. It receives the calculation
    result from the MathAgent and creates a final summary message for the user.
    """
    
    def __init__(self):
        """Initialize the SummaryAgent."""
        self.agent_name = "SummaryAgent"
    
    def generate_summary(self, result_message):
        """
        Generate a final summary message based on the calculation result.
        
        This method:
        1. Receives the result
        2. Extracts the numerical value
        3. Creates a final summary message
        4. Returns the output to the user
        
        Args:
            result_message (str): The result message received from MathAgent
            
        Returns:
            str: A formatted final summary message
        """
        print()
        print(f"[{self.agent_name}]")
        
        # Extract the numerical value from the result message
        # Example: "15 + 25 = 40" -> extract "40"
        result_value = result_message.split("=")[-1].strip()
        
        # Generate the final summary message
        print("Task completed successfully.")
        final_summary = f"Final Result = {result_value}"
        print(final_summary)
        
        return final_summary

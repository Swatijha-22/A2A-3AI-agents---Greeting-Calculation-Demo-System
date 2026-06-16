"""
A2A (Agent-to-Agent) Demo System - Main Orchestrator (Interactive Version)

This module demonstrates Agent-to-Agent communication by coordinating
the workflow between three autonomous agents:
    1. GreetingAgent: Generates a greeting
    2. MathAgent: Performs addition calculations
    3. SummaryAgent: Generates a final summary

The workflow demonstrates message passing between agents where each agent
processes the message and passes it to the next agent in the pipeline.

Author: A2A Demo System
Purpose: Educational demonstration of A2A communication patterns
Version: 2.0 (Interactive - Simplified)
"""

from agents.greeting_agent import GreetingAgent
from agents.math_agent import MathAgent
from agents.summary_agent import SummaryAgent


def get_user_input():
    """
    Collect user input for the workflow.
    
    Returns:
        tuple: (operand1, operand2) or (None, None) if error
    """
    try:
        operand1 = float(input("Enter first number: "))
        operand2 = float(input("Enter second number: "))
        return operand1, operand2
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return None, None


def run_a2a_workflow(operand1, operand2):
    """
    Execute the complete A2A (Agent-to-Agent) workflow with user input.
    
    Workflow:
    1. Initialize all agents
    2. Start with GreetingAgent to generate a greeting
    3. Pass greeting to MathAgent for calculation
    4. Pass result to SummaryAgent for final summary
    5. Return final output to user
    
    Args:
        operand1 (float): First number for calculation
        operand2 (float): Second number for calculation
    
    Returns:
        str: The final output from the SummaryAgent
    """
    
    # Initialize all agents
    greeting_agent = GreetingAgent()
    math_agent = MathAgent()
    summary_agent = SummaryAgent()
    
    # Start the workflow with GreetingAgent
    greeting_output = greeting_agent.generate_greeting()
    
    # Pass the greeting to MathAgent
    math_output = math_agent.process_and_calculate(greeting_output, operand1, operand2)
    
    # Pass the math result to SummaryAgent
    final_output = summary_agent.generate_summary(math_output)
    
    return final_output


def main():
    """
    Main entry point for the A2A Demo System (Interactive Version).
    
    This function:
    1. Displays the system title
    2. Runs the A2A workflow in a loop until user stops
    3. Collects user input for each execution
    4. Displays results and asks to run again
    """
    
    # Interactive loop
    while True:
        print()
        print("=" * 49)
        print("A2A DEMO SYSTEM".center(49))
        print("=" * 49)
        print()
        
        # Get user input
        operand1, operand2 = get_user_input()
        
        if operand1 is None or operand2 is None:
            continue
        
        # Run the workflow
        run_a2a_workflow(operand1, operand2)
        
        # Ask if user wants to continue
        print()
        while True:
            continue_choice = input("Run again? (y/n): ").strip().lower()
            if continue_choice in ['y', 'n']:
                break
            print("Please enter 'y' or 'n'.")
        
        if continue_choice == 'n':
            print()
            print("Thank you for using the A2A Demo System!")
            print()
            break


if __name__ == "__main__":
    import sys
    
    if "--server" in sys.argv:
        from a2a.server import run_server
        
        print("Starting A2A server on http://localhost:8000")
        print("Agent Card available at:")
        print("http://localhost:8000/.well-known/agent.json")
        
        run_server()
    else:
        main()

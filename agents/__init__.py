"""
Agents Package

This package contains all the agent classes for the A2A (Agent-to-Agent) demo system.

Agents:
    - GreetingAgent: Initiates the workflow with a greeting
    - MathAgent: Performs addition calculations
    - SummaryAgent: Generates final summary of the workflow
"""

from agents.greeting_agent import GreetingAgent
from agents.math_agent import MathAgent
from agents.summary_agent import SummaryAgent

__all__ = ['GreetingAgent', 'MathAgent', 'SummaryAgent']

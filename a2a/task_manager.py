"""
A2A Task Manager

This module implements task management functionality for the A2A protocol,
including task creation, execution, and state management.

The TaskManager class provides:
- In-memory task storage
- Task lifecycle management
- Workflow execution using existing agents
"""

import uuid
from .models import make_task, now_iso, WORKING, COMPLETED, FAILED, CANCELED


class TaskManager:
    """
    TaskManager handles task creation, storage, and execution for A2A protocol.
    
    Uses an in-memory store for simplicity as specified in requirements.
    """
    
    def __init__(self):
        """Initialize TaskManager with empty task storage."""
        self._tasks = {}
    
    def create_task(self, message):
        """
        Generate UUID4 task id, create task using make_task(), store and return task.
        
        Args:
            message (dict): Initial message for the task
            
        Returns:
            dict: Created task dictionary
        """
        task_id = str(uuid.uuid4())
        task = make_task(task_id, message)
        self._tasks[task_id] = task
        return task
    
    def get_task(self, task_id):
        """
        Return task by ID or None if not found.
        
        Args:
            task_id (str): Task identifier
            
        Returns:
            dict or None: Task dictionary if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def cancel_task(self, task_id):
        """
        Cancel task if found, update state to "canceled" and timestamp.
        
        Args:
            task_id (str): Task identifier
            
        Returns:
            dict or None: Updated task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task:
            task["status"]["state"] = CANCELED
            task["status"]["timestamp"] = now_iso()
            return task
        return None
    
    def list_tasks(self):
        """
        Return list of all tasks.
        
        Returns:
            list: List of all task dictionaries
        """
        return list(self._tasks.values())
    
    def run_workflow(self, task_id):
        """
        Execute the workflow for the specified task.
        
        Workflow:
        1. Retrieve task and set state to "working"
        2. Parse user input for two numbers
        3. Execute existing agents in sequence
        4. Create artifact with summary result
        5. Set state to "completed" or "failed"
        
        Args:
            task_id (str): Task identifier
            
        Returns:
            dict: Updated task dictionary
        """
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        # Set state to working
        task["status"]["state"] = WORKING
        task["status"]["timestamp"] = now_iso()
        
        try:
            # Read user text from task messages
            user_text = task["messages"][0]["parts"][0]["text"]
            
            # Parse both values as float
            parts = user_text.strip().split()
            if len(parts) != 2:
                raise ValueError("Expected exactly two numbers")
            
            num1 = float(parts[0])
            num2 = float(parts[1])
            
            # Execute existing agents exactly as specified
            from agents.greeting_agent import GreetingAgent
            from agents.math_agent import MathAgent
            from agents.summary_agent import SummaryAgent
            
            greeting = GreetingAgent().generate_greeting()
            
            math_output = MathAgent().process_and_calculate(
                greeting,
                num1,
                num2
            )
            
            summary = SummaryAgent().generate_summary(
                math_output
            )
            
            # Create artifact
            artifact = {
                "name": "summary",
                "parts": [
                    {
                        "type": "text",
                        "text": summary
                    }
                ],
                "index": 0
            }
            
            # Append artifact to task
            task["artifacts"].append(artifact)
            
            # Set state to completed
            task["status"]["state"] = COMPLETED
            task["status"]["timestamp"] = now_iso()
            
        except Exception as e:
            # If parsing fails, set state to failed
            task["status"]["state"] = FAILED
            task["status"]["timestamp"] = now_iso()
        
        return task
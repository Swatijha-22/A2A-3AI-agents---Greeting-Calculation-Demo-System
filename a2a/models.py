"""
A2A Protocol Models

This module implements A2A model structures using plain Python dictionaries
as specified in the A2A protocol specification.

Contains:
- Task state constants
- Helper functions for task creation
- ISO8601 timestamp utilities
"""

import datetime
import uuid

# Task States as defined in A2A specification
SUBMITTED = "submitted"
WORKING = "working"
INPUT_REQUIRED = "input-required"
COMPLETED = "completed"
FAILED = "failed"
CANCELED = "canceled"


def now_iso():
    """
    Returns current UTC timestamp as ISO8601 string.
    
    Returns:
        str: Current UTC timestamp in ISO8601 format
    """
    return datetime.datetime.utcnow().isoformat() + "Z"


def make_task(task_id, initial_message):
    """
    Returns a Task dictionary with the specified task_id and initial message.
    
    Args:
        task_id (str): Unique identifier for the task
        initial_message (dict): Initial message for the task
    
    Returns:
        dict: Task dictionary following A2A specification format
    """
    return {
        "id": task_id,
        "status": {
            "state": SUBMITTED,
            "timestamp": now_iso()
        },
        "messages": [initial_message],
        "artifacts": []
    }
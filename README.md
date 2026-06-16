# A2A (Agent-to-Agent) Demo System

## Table of Contents

1. [Project Overview](#project-overview)
2. [What is an AI Agent?](#what-is-an-ai-agent)
3. [What is Agent-to-Agent (A2A) Communication?](#what-is-agent-to-agent-a2a-communication)
4. [Architecture Diagram](#architecture-diagram)
5. [Workflow Explanation](#workflow-explanation)
6. [How to Run the Project](#how-to-run-the-project)
7. [Example Output](#example-output)
8. [Future Improvements](#future-improvements)

---

## Project Overview

The **A2A Demo System** is a beginner-friendly Python project that demonstrates the concept of **Agent-to-Agent (A2A) communication**. This project showcases how multiple autonomous agents can work together by passing messages sequentially to accomplish a task.

### Key Features

- ✅ **Simple and Clean Code**: Easy to understand for beginners
- ✅ **Object-Oriented Design**: Uses Python classes for each agent
- ✅ **Message Passing Pattern**: Demonstrates inter-agent communication
- ✅ **Clear Execution Logs**: Shows which agent is executing at each step
- ✅ **Educational Purpose**: Perfect for learning A2A concepts
- ✅ **No External Dependencies**: Uses only Python standard library

### Project Goals

1. Demonstrate how autonomous agents communicate with each other
2. Show message passing between different agents
3. Provide a foundation for understanding more complex A2A systems
4. Keep code beginner-friendly and well-documented

---

## What is an AI Agent?

An **AI Agent** is an autonomous software entity that:

- **Perceives** its environment and receives input (messages)
- **Reasons** about what it needs to do with that input
- **Acts** by processing the input and generating output
- **Communicates** by passing results to other agents or users

### Characteristics of an Agent

| Characteristic | Description |
|---|---|
| **Autonomy** | Operates independently without direct human intervention |
| **Reactivity** | Responds to messages and events |
| **Proactivity** | Takes initiative to accomplish its goals |
| **Communication** | Can interact with other agents and entities |

### Simple Agent Example

In this project, each agent:
1. Receives input (a message)
2. Processes it according to its responsibility
3. Generates output
4. Passes it to the next agent

---

## What is Agent-to-Agent (A2A) Communication?

**Agent-to-Agent (A2A) Communication** refers to the process where multiple autonomous agents exchange messages and collaborate to solve problems or complete tasks.

### Key Concepts

#### 1. **Message Passing**
Agents communicate by sending messages to each other. These messages contain:
- Information about what has been done
- Data that needs to be processed
- Instructions for the next agent

#### 2. **Sequential Processing**
In this demo, agents process messages sequentially:
```
Agent 1 → Message → Agent 2 → Message → Agent 3 → Output
```

#### 3. **Division of Responsibility**
Each agent has a specific responsibility:
- **Agent 1**: Generate greeting
- **Agent 2**: Perform calculation
- **Agent 3**: Summarize results

#### 4. **Decoupling**
Agents are independent and don't need to know the internal implementation of other agents. They only need to understand the message format.

### Advantages of A2A Communication

| Advantage | Explanation |
|---|---|
| **Modularity** | Each agent can be developed and tested independently |
| **Scalability** | Easy to add new agents or modify existing ones |
| **Reusability** | Agents can be reused in different workflows |
| **Maintainability** | Changes to one agent don't affect others |

---

## Architecture Diagram

### System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      USER INPUT                         │
│                                                         │
│            (Start A2A Workflow Request)                 │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
        ┌────────────────────────────────┐
        │   GREETING AGENT               │
        ├────────────────────────────────┤
        │ Generate Welcome Message       │
        │ "Hello! Welcome to..."         │
        └────────────────┬───────────────┘
                         │
                         ▼ (Message Pass)
        ┌────────────────────────────────┐
        │   MATH AGENT                   │
        ├────────────────────────────────┤
        │ Calculate: 5 + 5               │
        │ Return: "Calculation Result=10"│
        └────────────────┬───────────────┘
                         │
                         ▼ (Message Pass)
        ┌────────────────────────────────┐
        │   SUMMARY AGENT                │
        ├────────────────────────────────┤
        │ Generate Final Summary         │
        │ "Task completed. Result = 10"  │
        └────────────────┬───────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   FINAL OUTPUT                          │
│                                                         │
│         Display results to user                         │
└─────────────────────────────────────────────────────────┘
```

### Project File Structure

```
a2a_demo/
│
├── agents/                    # Package containing all agent classes
│   ├── __init__.py           # Package initialization
│   ├── greeting_agent.py     # GreetingAgent implementation
│   ├── math_agent.py         # MathAgent implementation
│   └── summary_agent.py      # SummaryAgent implementation
│
├── main.py                   # Main orchestrator and entry point
├── README.md                 # Project documentation (this file)
├── REPORT.md                 # Technical report with test cases
└── requirements.txt          # Python dependencies
```

---

## Workflow Explanation

### Step-by-Step Workflow

#### **Step 1: System Initialization**
- The `main.py` script starts
- All three agents are instantiated (created)
- The system is ready to process the workflow

#### **Step 2: GreetingAgent Execution**
```python
greeting_agent = GreetingAgent()
greeting_message = greeting_agent.generate_greeting()
# Output: "Hello! Welcome to the A2A Demo System."
```
- GreetingAgent generates a welcome message
- Message is passed to the next agent (MathAgent)

#### **Step 3: MathAgent Execution**
```python
math_agent = MathAgent()
result_message = math_agent.process_and_calculate(greeting_message)
# Calculates: 5 + 5 = 10
# Output: "Calculation Result = 10"
```
- MathAgent receives the greeting
- Performs a calculation (5 + 5)
- Generates a result message
- Message is passed to the next agent (SummaryAgent)

#### **Step 4: SummaryAgent Execution**
```python
summary_agent = SummaryAgent()
final_output = summary_agent.generate_summary(result_message)
# Output: "Task completed successfully. Result = 10."
```
- SummaryAgent receives the calculation result
- Generates a final summary message
- Returns output to the user

#### **Step 5: Final Output**
- The system displays the final summary message
- Workflow is complete

### Message Flow Diagram

```
GreetingAgent.generate_greeting()
        │
        └─→ "Hello! Welcome to the A2A Demo System."
                │
                └─→ MathAgent.process_and_calculate(message)
                        │
                        └─→ "Calculation Result = 10"
                                │
                                └─→ SummaryAgent.generate_summary(message)
                                        │
                                        └─→ "Task completed successfully. Result = 10."
                                                │
                                                └─→ USER (Final Output)
```

---

## How to Run the Project

### Prerequisites

- **Python 3.7 or higher** (download from [python.org](https://www.python.org/downloads/))
- Any text editor or IDE (VS Code, PyCharm, etc.)

### Installation & Execution

#### Option 1: Using Command Line (Windows, Mac, Linux)

1. **Navigate to the project directory:**
   ```bash
   cd path/to/a2a_demo
   ```

2. **Run the main script:**
   ```bash
   python main.py
   ```

3. **View the output** in your terminal/command prompt

#### Option 2: Using Python IDE

1. **Open the project** in your favorite IDE (VS Code, PyCharm, etc.)
2. **Right-click** on `main.py`
3. **Select** "Run" or "Execute"
4. **View the output** in the IDE console

#### Option 3: Using PowerShell (Windows)

```powershell
cd "C:\Users\Swati Jha\OneDrive\Desktop\WBG Tasks\A2A Project with 3 AI agents - Greet&Maths"
python main.py
```

#### Option 4: Using Bash (Mac/Linux)

```bash
cd ~/Desktop/a2a_demo
python3 main.py
```

### Running Specific Agents (Advanced)

If you want to test individual agents:

```python
# Test GreetingAgent only
from agents.greeting_agent import GreetingAgent
agent = GreetingAgent()
message = agent.generate_greeting()
print(message)

# Test MathAgent only
from agents.math_agent import MathAgent
agent = MathAgent()
result = agent.process_and_calculate("Hello!")
print(result)

# Test SummaryAgent only
from agents.summary_agent import SummaryAgent
agent = SummaryAgent()
summary = agent.generate_summary("Calculation Result = 10")
print(summary)
```

---

## Example Output

When you run `python main.py`, you should see output similar to:

```
**********************************************************************
          WELCOME TO THE A2A (AGENT-TO-AGENT) DEMO SYSTEM
**********************************************************************

This project demonstrates Agent-to-Agent communication patterns
where autonomous agents collaborate to complete a task through
message passing and sequential processing.

======================================================================
                    A2A (Agent-to-Agent) DEMO SYSTEM - Workflow Execution
======================================================================

[SYSTEM] Initializing agents...
[SYSTEM] All agents initialized successfully!

[SYSTEM] Starting A2A workflow...
----------------------------------------------------------------------
[GreetingAgent] Generating greeting message...
[GreetingAgent] Hello! Welcome to the A2A Demo System.
[GreetingAgent] Passing message to MathAgent...

----------------------------------------------------------------------
[MathAgent] Received greeting: 'Hello! Welcome to the A2A Demo System.'
[MathAgent] Calculating 5 + 5...
[MathAgent] Calculation Result = 10
[MathAgent] Passing result to SummaryAgent...

----------------------------------------------------------------------
[SummaryAgent] Received result: 'Calculation Result = 10'
[SummaryAgent] Task completed successfully. Result = 10.
[SummaryAgent] Returning output to user...

----------------------------------------------------------------------
[SYSTEM] Workflow completed!
[SYSTEM] Returning final output to user...
======================================================================

FINAL OUTPUT FROM SYSTEM:
----------------------------------------------------------------------
  Task completed successfully. Result = 10.
----------------------------------------------------------------------
```

### Expected Behavior

✅ **All three agents execute in sequence**
✅ **Each agent prints its status and actions**
✅ **Messages are passed correctly between agents**
✅ **Final output is displayed clearly**

---

## Future Improvements

### Phase 1: Enhanced Functionality
- [ ] Add multiple calculation types (subtraction, multiplication, division)
- [ ] Allow user input for operands
- [ ] Implement error handling for invalid inputs
- [ ] Add logging to a file

### Phase 2: Advanced A2A Patterns
- [ ] Implement parallel agent execution
- [ ] Add agent-to-agent direct messaging
- [ ] Create agent request/response patterns
- [ ] Implement agent failure and retry logic

### Phase 3: Real-World Applications
- [ ] Create data processing pipeline with multiple agents
- [ ] Build a distributed task management system
- [ ] Implement a multi-agent debate system
- [ ] Create an agent collaboration framework

### Phase 4: Production Features
- [ ] Add configuration management
- [ ] Implement agent monitoring and metrics
- [ ] Add authentication and security
- [ ] Create REST API for external agent communication
- [ ] Implement message queuing system (RabbitMQ, Kafka)

### Phase 5: AI Integration
- [ ] Integrate with LLMs (GPT, Claude, etc.)
- [ ] Add natural language processing
- [ ] Implement learning mechanisms
- [ ] Create adaptive agent behaviors

---

## Key Learnings

By studying and running this project, you will understand:

1. **Autonomous Agents**: How independent software entities work
2. **Message Passing**: How agents communicate with each other
3. **Workflow Orchestration**: How to coordinate multiple agents
4. **Separation of Concerns**: Each agent has a single responsibility
5. **Scalability**: How to extend the system with more agents
6. **Python OOP**: Using classes to create agent abstractions

---

## Contributing

This is an educational project. Feel free to:
- Modify the code to experiment with different patterns
- Add new agents to extend functionality
- Create variations of the workflow
- Share improvements with your team

---

## License

This project is open-source and available for educational purposes.

---

## Author & Support

**Project**: A2A (Agent-to-Agent) Demo System
**Purpose**: Educational demonstration for team leaders and developers
**Created**: 2024

For questions or suggestions, feel free to review the REPORT.md file for technical details.

---

**Happy Learning! 🚀**

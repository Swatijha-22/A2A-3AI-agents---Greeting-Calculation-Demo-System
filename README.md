# A2A (Agent-to-Agent) Demo System with Protocol Support

## Table of Contents

1. [Project Overview](#project-overview)
2. [New: A2A Protocol Web Service](#new-a2a-protocol-web-service)
3. [What is an AI Agent?](#what-is-an-ai-agent)
4. [What is Agent-to-Agent (A2A) Communication?](#what-is-agent-to-agent-a2a-communication)
5. [Architecture Diagram](#architecture-diagram)
6. [How to Run the Project](#how-to-run-the-project)
7. [A2A Protocol Usage](#a2a-protocol-usage)
8. [Workflow Explanation](#workflow-explanation)
9. [Example Output](#example-output)
10. [Future Improvements](#future-improvements)

---

## Project Overview

The **A2A Demo System** is a comprehensive Python project that demonstrates **Agent-to-Agent (A2A) communication** in two ways:
1. **Interactive Mode**: Simple local demonstration
2. **A2A Protocol Server**: Professional web service following A2A specification

This project showcases how multiple autonomous agents can work together by passing messages sequentially to accomplish a task, and now provides a professional HTTP/JSON-RPC web API.

### Key Features

- ✅ **A2A Protocol Compliant**: Implements A2A specification up to §3.1.4
- ✅ **Dual Operation Modes**: Interactive + Web Service
- ✅ **Professional Web API**: HTTP/JSON-RPC 2.0 server
- ✅ **Task Management**: Create, retrieve, cancel, and list tasks
- ✅ **Agent Card**: Discoverable service capabilities
- ✅ **Simple and Clean Code**: Easy to understand for beginners
- ✅ **Object-Oriented Design**: Uses Python classes for each agent
- ✅ **Message Passing Pattern**: Demonstrates inter-agent communication
- ✅ **Clear Execution Logs**: Shows which agent is executing at each step
- ✅ **Educational Purpose**: Perfect for learning A2A concepts
- ✅ **No External Dependencies**: Uses only Python standard library
- ✅ **Backward Compatible**: Original interactive mode unchanged

### Project Goals

1. Demonstrate how autonomous agents communicate with each other
2. Show message passing between different agents
3. **NEW**: Provide professional A2A Protocol web service
4. **NEW**: Enable remote access and integration capabilities
5. Provide a foundation for understanding more complex A2A systems
6. Keep code beginner-friendly and well-documented

---

## 🌐 New: A2A Protocol Web Service

### What's New?
We've added a complete **A2A Protocol layer** that transforms our simple 3-agent system into a professional web service that follows industry standards.

### Two Ways to Use the System

#### 1. **Interactive Mode** (Original)
```bash
python main.py
```
- Simple command-line interface
- Perfect for learning and experimentation
- Works exactly as before

#### 2. **A2A Protocol Server** (New!)
```bash
python main.py --server
```
- Professional web service
- HTTP/JSON-RPC 2.0 API
- Remote access capability
- Task management system
- A2A Protocol compliant

### A2A Protocol Features

| Feature | Description | Endpoint |
|---------|-------------|----------|
| **Agent Card** | Service discovery and capabilities | `GET /.well-known/agent.json` |
| **Send Task** | Create and execute tasks | `POST / {"method": "tasks/send"}` |
| **Get Task** | Retrieve task by ID | `POST / {"method": "tasks/get"}` |
| **List Tasks** | Show all tasks | `POST / {"method": "tasks/list"}` |
| **Cancel Task** | Cancel a running task | `POST / {"method": "tasks/cancel"}` |

### What is A2A Protocol?
The **A2A (Agent-to-Agent) Protocol** is a standardized way for AI agents to communicate over the internet. It enables:
- **Interoperability**: Different AI systems can work together
- **Scalability**: Handle multiple requests simultaneously  
- **Professional Integration**: Enterprise-ready web API
- **Industry Standards**: JSON-RPC 2.0 compliance

### Simple Example
```bash
# Send calculation request
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tasks/send", 
    "params": {
      "message": {
        "parts": [{"type": "text", "text": "3 5"}]
      }
    }
  }'

# Response: Complete task with "Final Result = 8"
```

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

### System Architecture (Updated)

```
┌─────────────────────────────────────────────────────────┐
│                  A2A PROTOCOL LAYER                     │
│                      (NEW!)                             │
│  ┌─────────────────┐  ┌─────────────────────────────┐  │
│  │   HTTP Server   │  │     Task Manager            │  │
│  │   JSON-RPC 2.0  │  │   - Create tasks            │  │
│  │   Agent Card    │  │   - Track progress          │  │
│  │                 │  │   - Manage workflow         │  │
│  └─────────────────┘  └─────────────────────────────┘  │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼ (Task Execution)
┌─────────────────────────────────────────────────────────┐
│                 AGENT LAYER                             │
│                 (EXISTING)                              │
│                                                         │
│  GreetingAgent → MathAgent → SummaryAgent               │
│                                                         │
└─────────────────┬───────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────┐
│              DUAL OUTPUT                                │
│                                                         │
│  Interactive: Terminal display                          │
│  A2A Protocol: JSON response with artifacts            │
└─────────────────────────────────────────────────────────┘
```

### Project File Structure (Updated)

```
a2a_demo/
│
├── a2a/                      # NEW: A2A Protocol package
│   ├── __init__.py           # Package initialization  
│   ├── models.py             # Data structures and helpers
│   ├── task_manager.py       # Task management system
│   └── server.py             # HTTP/JSON-RPC server
│
├── agents/                   # Package containing all agent classes
│   ├── __init__.py           # Package initialization
│   ├── greeting_agent.py     # GreetingAgent implementation
│   ├── math_agent.py         # MathAgent implementation
│   └── summary_agent.py      # SummaryAgent implementation
│
├── main.py                   # UPDATED: Orchestrator + server launcher
├── README.md                 # UPDATED: Project documentation  
├── REPORT.md                 # Original technical report
├── A2A_PROTOCOL_IMPLEMENTATION_REPORT.md  # NEW: A2A implementation guide
└── requirements.txt          # UPDATED: Dependencies (still none!)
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

#### Option 1: Interactive Mode (Original)

1. **Navigate to the project directory:**
   ```bash
   cd path/to/a2a_demo
   ```

2. **Run the interactive script:**
   ```bash
   python main.py
   ```

3. **Follow the prompts** to enter two numbers and see the agents work

#### Option 2: A2A Protocol Server (New!)

1. **Navigate to the project directory:**
   ```bash
   cd path/to/a2a_demo
   ```

2. **Start the A2A server:**
   ```bash
   python main.py --server
   ```

3. **Server will start** on `http://localhost:8000`

4. **You'll see:**
   ```
   Starting A2A server on http://localhost:8000
   Agent Card available at:
   http://localhost:8000/.well-known/agent.json
   A2A Server running on http://localhost:8000
   Press Ctrl+C to stop the server
   ```

#### Option 3: Using Python IDE

1. **Open the project** in your favorite IDE (VS Code, PyCharm, etc.)
2. **Right-click** on `main.py`
3. **Select** "Run" or "Execute"
4. **For server mode:** Add `--server` to run configuration
5. **View the output** in the IDE console

---

## 🚀 A2A Protocol Usage

### 1. Check Agent Capabilities (Agent Card)
```bash
# Visit the agent card to see what our service can do
curl http://localhost:8000/.well-known/agent.json
```

**Response:**
```json
{
  "name": "A2A Greeting-Calculation Demo",
  "description": "An agent that greets the user and performs addition via a 3-agent pipeline.",
  "skills": [
    {
      "id": "greeting_calculation",
      "name": "Greeting and Calculation", 
      "description": "Accepts two numbers, greets the user, adds them, and returns a summary.",
      "inputModes": ["text"],
      "outputModes": ["text"],
      "examples": ["3 5", "10 20"]
    }
  ]
}
```

### 2. Send a Task (Calculate Numbers)
```bash
# Send two numbers for calculation
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tasks/send",
    "params": {
      "message": {
        "role": "user",
        "parts": [
          {
            "type": "text", 
            "text": "3 5"
          }
        ]
      }
    }
  }'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "id": "abc-123-def",
    "status": {
      "state": "completed",
      "timestamp": "2024-01-01T12:00:00Z"
    },
    "messages": [...],
    "artifacts": [
      {
        "name": "summary",
        "parts": [
          {
            "type": "text",
            "text": "Final Result = 8"
          }
        ],
        "index": 0
      }
    ]
  }
}
```

### 3. Get Task Status
```bash
# Check the status of a specific task
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tasks/get",
    "params": {
      "id": "abc-123-def"
    }
  }'
```

### 4. List All Tasks
```bash
# Get a list of all tasks
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tasks/list",
    "params": {}
  }'
```

### 5. Cancel a Task
```bash
# Cancel a specific task
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 4,
    "method": "tasks/cancel",
    "params": {
      "id": "abc-123-def"
    }
  }'
```

### Integration Example (Python)
```python
import requests
import json

# Send a calculation request
response = requests.post('http://localhost:8000/', 
  headers={'Content-Type': 'application/json'},
  json={
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tasks/send",
    "params": {
      "message": {
        "parts": [{"type": "text", "text": "10 20"}]
      }
    }
  }
)

result = response.json()
print(f"Calculation result: {result['result']['artifacts'][0]['parts'][0]['text']}")
# Output: Calculation result: Final Result = 30
```

---

## Example Output

### Interactive Mode Output
When you run `python main.py`, you should see output similar to:

```
=================================================
                 A2A DEMO SYSTEM
=================================================

Enter first number: 3
Enter second number: 5

[GreetingAgent]
Hello! Welcome.

[MathAgent]
3 + 5 = 8

[SummaryAgent]
Task completed successfully.
Final Result = 8

Run again? (y/n): n

Thank you for using the A2A Demo System!
```

### Server Mode Output
When you run `python main.py --server`:

```
Starting A2A server on http://localhost:8000
Agent Card available at:
http://localhost:8000/.well-known/agent.json
A2A Server running on http://localhost:8000
Press Ctrl+C to stop the server
```

### A2A Protocol Response Examples

#### Agent Card Response:
```json
{
  "name": "A2A Greeting-Calculation Demo",
  "description": "An agent that greets the user and performs addition via a 3-agent pipeline.",
  "url": "http://localhost:8000/",
  "version": "1.0.0",
  "capabilities": {
    "streaming": false,
    "pushNotifications": false,
    "stateTransitionHistory": false
  },
  "skills": [
    {
      "id": "greeting_calculation",
      "name": "Greeting and Calculation",
      "description": "Accepts two numbers, greets the user, adds them, and returns a summary.",
      "inputModes": ["text"],
      "outputModes": ["text"],
      "examples": ["3 5", "10 20"]
    }
  ]
}
```

#### Task Execution Response:
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "id": "f62f1f4a-edfb-44be-b410-87639735eb25",
    "status": {
      "state": "completed",
      "timestamp": "2024-01-01T12:00:00Z"
    },
    "messages": [
      {
        "role": "user",
        "parts": [
          {
            "type": "text",
            "text": "3 5"
          }
        ]
      }
    ],
    "artifacts": [
      {
        "name": "summary",
        "parts": [
          {
            "type": "text",
            "text": "Final Result = 8"
          }
        ],
        "index": 0
      }
    ]
  }
}
```

### Expected Behavior

✅ **Interactive Mode**: All three agents execute in sequence  
✅ **Server Mode**: HTTP server starts and responds to requests  
✅ **Agent Execution**: Each agent prints its status and actions  
✅ **Message Passing**: Messages are passed correctly between agents  
✅ **A2A Compliance**: Responses follow JSON-RPC 2.0 format  
✅ **Task Management**: Tasks are created, tracked, and completed  
✅ **Final Output**: Results are displayed clearly in both modes

---

## Future Improvements

### Phase 1: Enhanced A2A Features
- [ ] Add authentication and API keys for secure access
- [ ] Implement WebSocket support for real-time task updates
- [ ] Add task queuing and priority handling
- [ ] Support for multiple calculation types (subtraction, multiplication, division)
- [ ] Enhanced error handling with detailed error codes
- [ ] Rate limiting and request throttling

### Phase 2: Advanced Integration
- [ ] Add HTTPS support and SSL certificates
- [ ] Implement task persistence with database storage
- [ ] Add monitoring and metrics dashboard
- [ ] Support for batch operations
- [ ] Agent health checks and status monitoring
- [ ] Load balancing for multiple server instances

### Phase 3: Multi-Agent Orchestration
- [ ] Dynamic agent discovery and registration
- [ ] Parallel agent execution capabilities
- [ ] Agent-to-agent direct messaging
- [ ] Complex workflow orchestration
- [ ] Agent marketplace and plugin system
- [ ] Distributed agent networks

### Phase 4: Enterprise Features
- [ ] Multi-tenant support for different organizations
- [ ] Advanced analytics and reporting
- [ ] SLA guarantees and service monitoring
- [ ] Enterprise security and compliance
- [ ] Cloud deployment templates (AWS, Azure, GCP)
- [ ] Container orchestration with Docker and Kubernetes

### Phase 5: AI and Machine Learning Integration
- [ ] Integration with Large Language Models (LLMs)
- [ ] Agent learning from user feedback
- [ ] Adaptive agent behaviors
- [ ] Natural language processing for complex inputs
- [ ] Intelligent task routing and optimization
- [ ] Automated agent training and improvement

### Phase 6: Real-World Applications
- [ ] Smart city infrastructure integration
- [ ] Financial trading system agents
- [ ] Healthcare diagnostic workflows
- [ ] IoT device coordination
- [ ] Supply chain optimization
- [ ] Autonomous vehicle communication

---

## Key Learnings

By studying and running this project, you will understand:

1. **Autonomous Agents**: How independent software entities work
2. **Message Passing**: How agents communicate with each other
3. **Workflow Orchestration**: How to coordinate multiple agents
4. **A2A Protocol**: Industry standards for agent communication
5. **Web APIs**: How to build professional HTTP/JSON-RPC services
6. **Task Management**: How to track and manage asynchronous work
7. **Service Discovery**: How agents advertise their capabilities
8. **JSON-RPC 2.0**: Standard protocol for remote procedure calls
9. **Separation of Concerns**: Each agent has a single responsibility
10. **Scalability**: How to extend the system with more agents
11. **Python OOP**: Using classes to create agent abstractions
12. **Dual-Mode Architecture**: Supporting both interactive and service modes

---

## 📚 Documentation

### Complete Documentation Set

- **[README.md](README.md)** - This comprehensive user guide
- **[REPORT.md](REPORT.md)** - Original technical report with test cases  
- **[A2A_PROTOCOL_IMPLEMENTATION_REPORT.md](A2A_PROTOCOL_IMPLEMENTATION_REPORT.md)** - Detailed A2A Protocol implementation guide

### Quick Reference

#### Interactive Mode
```bash
python main.py
# Follow prompts to enter numbers
```

#### Server Mode  
```bash
python main.py --server
# Server starts on http://localhost:8000
```

#### Agent Card
```bash
curl http://localhost:8000/.well-known/agent.json
```

#### Send Task
```bash
curl -X POST http://localhost:8000/ \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tasks/send","params":{"message":{"parts":[{"type":"text","text":"3 5"}]}}}'
```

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

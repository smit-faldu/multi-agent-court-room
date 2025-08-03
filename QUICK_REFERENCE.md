# 🚀 Quick Reference Guide

## 📋 Essential Commands

### Run the Simulation
```bash
python courtroom_simulator_demo.py
```

### Install Dependencies (if needed)
```bash
pip install pyautogen autogen-ext[openai] python-dotenv
```

## 🔑 Key Imports Explained

```python
# AutoGen Framework - Multi-agent system
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage

# Environment and async support
from dotenv import load_dotenv
import asyncio
import os
```

## 🤖 Agent Creation Pattern

```python
def create_agent(model_client, role_description):
    return AssistantAgent(
        name="Agent_Name",
        system_message="You are a [role]. Your job is to [objectives]...",
        model_client=model_client
    )
```

## 💬 Agent Communication Pattern

```python
# Send message to agent
message = TextMessage(content="Your request here", source="system")
response = await agent.on_messages([message], cancellation_token=None)
result = response.chat_message.content
```

## 🔧 Model Client Setup

```python
def create_gemini_client():
    return OpenAIChatCompletionClient(
        model="gemini-1.5-flash",  # Fast and cost-effective
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=os.getenv("GEMINI_API_KEY"),
        model_info={
            "vision": True,
            "function_calling": True, 
            "json_output": True,
            "family": "gemini",
        },
    )
```

## 📁 File Structure

```
courtroom_simulator_demo.py  ← Main file (run this!)
config.py                    ← Configuration
.env                         ← Your API key
README.md                    ← Full documentation
QUICK_REFERENCE.md          ← This file
```

## 🎯 Core Functions

| Function | Purpose |
|----------|---------|
| `create_gemini_client()` | Sets up Gemini AI connection |
| `create_case_generator_agent()` | Creates case generator |
| `create_defense_lawyer_agent()` | Creates defense lawyer |
| `create_prosecutor_agent()` | Creates prosecutor |
| `create_judge_agent()` | Creates judge |
| `generate_case()` | Creates new legal case |
| `conduct_courtroom_proceedings()` | Runs the trial |
| `run_complete_courtroom_simulation()` | Main orchestrator |

## 🔍 Troubleshooting

| Error | Solution |
|-------|----------|
| `ModuleNotFoundError: autogen` | `pip install pyautogen autogen-ext[openai]` |
| `Please set GEMINI_API_KEY` | Add key to `.env` file |
| `Error creating client` | Check API key and internet |

## 🎮 Usage Examples

### Basic Run
```bash
python courtroom_simulator_demo.py
```

### Check if everything is installed
```python
import autogen_agentchat
import autogen_ext
print("✅ All packages installed!")
```

## 🧠 Key Concepts

- **Agent**: AI entity with specific role and behavior
- **System Message**: Instructions that define agent personality
- **Model Client**: Connection to the AI model (Gemini)
- **TextMessage**: Standard message format between agents
- **Async/Await**: Non-blocking operations for better performance

## 🎯 Agent Roles

| Agent | Role | Key Behavior |
|-------|------|--------------|
| Case Generator | Creates cases | Generates realistic legal scenarios |
| Defense Lawyer | Defends client | Argues for innocence, creates doubt |
| Prosecutor | Seeks conviction | Presents evidence, argues guilt |
| Judge | Makes verdict | Evaluates arguments, renders decision |

## 💡 Customization Tips

### Change Agent Personality
Modify the `system_message` in agent creation functions.

### Use Different Model
Change `model="gemini-1.5-flash"` to `model="gemini-1.5-pro"`

### Add New Agent Type
```python
def create_jury_agent(model_client):
    return AssistantAgent(
        name="Jury_Member",
        system_message="You are a jury member...",
        model_client=model_client
    )
```

## 🔄 Simulation Flow

1. **Initialize** → Create model client
2. **Generate** → Create case with Case Generator
3. **Setup** → Create all courtroom agents
4. **Proceed** → Run courtroom proceedings
5. **Conclude** → Display results

---

**Need help? Check the full README.md for detailed explanations!**
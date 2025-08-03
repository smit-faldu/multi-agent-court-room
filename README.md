# 🏛️ Multi-Agent Courtroom Simulator

A sophisticated multi-agent system that simulates realistic courtroom proceedings using Microsoft AutoGen and Google Gemini AI.

## 🎯 What This Project Does

This simulator creates realistic legal cases and conducts full courtroom proceedings with AI agents playing different roles:

- **Case Generator**: Creates diverse criminal cases with evidence
- **Defense Lawyer**: Argues for the defendant's innocence  
- **Prosecutor**: Argues for conviction
- **Judge**: Makes final verdict based on arguments

Each simulation generates a unique case and conducts a complete trial with realistic legal arguments!

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

### 2. Installation
```bash
# Clone or download the project
cd "d:\extra\multi agent court room"

# Install dependencies (if not already installed)
pip install pyautogen autogen-ext[openai] python-dotenv
```

### 3. Setup API Key
Create a `.env` file in the project directory:
```
GEMINI_API_KEY=your-actual-gemini-api-key-here
```

### 4. Run the Simulation
```bash
python courtroom_simulator_demo.py
```

## 📁 Project Structure

```
d:\extra\multi agent court room\
├── courtroom_simulator_demo.py  # Main simulation file ⭐
├── config.py                    # Configuration settings
├── .env                         # API keys (create this)
├── .env.example                 # Template for .env file
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🧠 How It Works

### Agent Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Case Generator │    │ Defense Lawyer  │    │   Prosecutor    │
│                 │    │                 │    │                 │
│ Creates cases   │    │ Defends client  │    │ Seeks conviction│
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                         ┌─────────────────┐
                         │     Judge       │
                         │                 │
                         │ Makes verdict   │
                         └─────────────────┘
```

### Simulation Flow
1. **Case Generation**: AI creates a realistic criminal case
2. **Agent Creation**: All courtroom participants are initialized with case details
3. **Proceedings**: 
   - Defense opening statement
   - Prosecution opening statement
   - Defense rebuttal
   - Prosecution closing argument
   - Judge's final verdict
4. **Results**: Complete transcript of the trial

## 🔧 Technical Details

### Key Technologies
- **Microsoft AutoGen**: Multi-agent framework for AI agent communication
- **Google Gemini**: Large language model providing intelligence to agents
- **Python asyncio**: Asynchronous programming for efficient agent communication

### Core Components

#### 1. Model Client Setup
```python
def create_gemini_client():
    """Creates Gemini client using OpenAI-compatible API"""
    return OpenAIChatCompletionClient(
        model="gemini-1.5-flash",
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=api_key,
        # ... configuration
    )
```

#### 2. Agent Creation
```python
def create_defense_lawyer_agent(model_client, case_details):
    """Creates specialized defense lawyer agent"""
    return AssistantAgent(
        name="Defense_Lawyer",
        system_message="You are a skilled Defense Lawyer...",  # Role definition
        model_client=model_client
    )
```

#### 3. Agent Communication
```python
# Send message to agent
message = TextMessage(content="Present your opening statement", source="court")
response = await agent.on_messages([message], cancellation_token=None)
print(response.chat_message.content)
```

### Agent Specialization

Each agent has a unique `system_message` that defines:
- **Role and responsibilities**
- **Knowledge and expertise**
- **Communication style**
- **Behavioral guidelines**
- **Specific objectives**

This creates realistic, specialized behavior for each courtroom participant.

## 🎮 Example Output

```
🏛️ MULTI-AGENT COURTROOM SIMULATOR
============================================================
📋 GENERATING NEW CASE...

📄 CASE DETAILS:
Case Type: Grand Larceny
The defendant is accused of stealing a valuable diamond necklace...
Evidence: Security footage, witness testimony, financial records...

🏛️ COURT IS NOW IN SESSION

👨‍💼 DEFENSE OPENING STATEMENT:
Defense Lawyer: Your Honor, the prosecution's case rests on circumstantial evidence...

👩‍💼 PROSECUTION OPENING STATEMENT:
Prosecutor: The evidence will clearly demonstrate the defendant's guilt...

⚖️ JUDGE'S FINAL VERDICT:
Judge: After careful consideration... NOT GUILTY. The prosecution failed to prove...

🔨 COURT ADJOURNED!
```

## 🔄 Key Features

- **Dynamic Case Generation**: Each run creates a completely new case
- **Realistic Legal Arguments**: Agents use proper legal reasoning and terminology
- **Multi-Turn Conversations**: Agents respond to each other's arguments
- **Varied Outcomes**: Cases can result in guilty or not guilty verdicts
- **Educational Value**: Learn about legal proceedings and AI agent systems

## 🛠️ Customization Options

### Modify Agent Behavior
Edit the `system_message` in agent creation functions to change:
- Personality traits
- Legal strategies
- Communication style
- Expertise areas

### Add New Agent Types
```python
def create_jury_agent(model_client, case_details):
    return AssistantAgent(
        name="Jury",
        system_message="You are a jury member...",
        model_client=model_client
    )
```

### Change LLM Model
Modify the `create_gemini_client()` function to use different models:
- `gemini-1.5-pro` (more capable, higher cost)
- `gemini-1.5-flash` (faster, lower cost)

## 🐛 Troubleshooting

### Common Issues

**"ModuleNotFoundError: No module named 'autogen'"**
```bash
pip install pyautogen autogen-ext[openai]
```

**"Please set your GEMINI_API_KEY"**
- Get API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
- Add to `.env` file: `GEMINI_API_KEY=your-key-here`

**"Error creating Gemini client"**
- Check internet connection
- Verify API key is correct
- Ensure you have API credits

## 📚 Learning Outcomes

By studying this project, you'll learn:

1. **Multi-Agent Systems**: How AI agents communicate and collaborate
2. **AutoGen Framework**: Microsoft's framework for agent orchestration
3. **LLM Integration**: Connecting different AI models to agent systems
4. **Async Programming**: Handling concurrent operations in Python
5. **System Design**: Architecting complex AI applications
6. **Role-Based AI**: Creating specialized AI behaviors

## 🚀 Future Enhancements

Potential additions to explore:
- **Jury System**: Add multiple jury agents that vote
- **Witness Examination**: Create witness agents for testimony
- **Evidence Analysis**: Add forensic expert agents
- **Appeal Process**: Implement appellate court system
- **Web Interface**: Create a web UI to watch proceedings
- **Case Database**: Store and analyze past cases
- **Multiple Case Types**: Civil cases, family court, etc.

## 📄 License

This project is for educational purposes. Feel free to modify and extend!

## 🤝 Contributing

This is a learning project! Feel free to:
- Add new agent types
- Improve legal realism
- Enhance conversation flows
- Add new features

---

**Happy Coding! 🎉**

*Built with ❤️ using Microsoft AutoGen and Google Gemini*
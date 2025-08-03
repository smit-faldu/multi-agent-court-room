"""
🏛️ MULTI-AGENT COURTROOM SIMULATOR - COMPLETE DEMO
==================================================

This is a comprehensive demonstration of a Multi-Agent Courtroom Simulator built with:
- Microsoft AutoGen (Multi-Agent Framework)
- Google Gemini (Large Language Model)
- Python asyncio (Asynchronous Programming)

WHAT THIS DEMO SHOWS:
1. How to set up AutoGen with Gemini
2. How to create specialized AI agents with different roles
3. How agents communicate and interact with each other
4. How to build a complete multi-agent system

AGENTS IN THIS SYSTEM:
- Case Generator: Creates realistic legal cases
- Defense Lawyer: Defends the accused
- Prosecutor: Argues for conviction
- Judge: Makes final verdict

Each agent has its own personality, knowledge, and objectives!
"""

# ============================================================================
# IMPORTS AND SETUP
# ============================================================================

import os
import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage

# Load environment variables from .env file
# This allows us to keep API keys secure and separate from code
load_dotenv()

# ============================================================================
# MODEL CLIENT SETUP
# ============================================================================

def create_gemini_client():
    """
    Creates a Gemini model client using OpenAI-compatible API
    
    HOW THIS WORKS:
    - Gemini offers an OpenAI-compatible API endpoint
    - We use AutoGen's OpenAIChatCompletionClient to connect to Gemini
    - This allows us to use Gemini models with AutoGen's framework
    
    PARAMETERS EXPLAINED:
    - model: The specific Gemini model to use (gemini-1.5-flash is fast and cost-effective)
    - base_url: Gemini's OpenAI-compatible API endpoint
    - api_key: Your Gemini API key from Google AI Studio
    - model_info: Tells AutoGen what capabilities this model has
    
    Returns:
        OpenAIChatCompletionClient: Configured client for Gemini
    """
    
    # Get API key from environment variable
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key or api_key == "your-actual-gemini-api-key-here":
        print("❌ ERROR: Please set your GEMINI_API_KEY in the .env file")
        print("Get your key from: https://makersuite.google.com/app/apikey")
        return None
    
    try:
        # Create the model client
        model_client = OpenAIChatCompletionClient(
            model="gemini-1.5-flash",  # Fast and cost-effective Gemini model
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",  # Gemini's OpenAI-compatible endpoint
            api_key=api_key,
            model_info={
                "vision": True,          # Can process images
                "function_calling": True, # Can call functions
                "json_output": True,     # Can output structured JSON
                "family": "gemini",      # Model family identifier
            },
        )
        print("✅ Gemini client created successfully!")
        return model_client
        
    except Exception as e:
        print(f"❌ Error creating Gemini client: {e}")
        return None

# ============================================================================
# AGENT CREATION FUNCTIONS
# ============================================================================

def create_case_generator_agent(model_client):
    """
    Creates the Case Generator Agent
    
    HOW THIS WORKS:
    - This agent is responsible for creating realistic legal cases
    - It has a specialized system message that defines its role and behavior
    - The system message acts like "instructions" for how the AI should behave
    
    AGENT BEHAVIOR:
    - Creates diverse criminal cases (theft, assault, fraud, etc.)
    - Includes realistic evidence and case details
    - Varies the strength of evidence to make cases interesting
    - Provides enough detail for lawyers to argue about
    
    Args:
        model_client: The Gemini client for this agent to use
        
    Returns:
        AssistantAgent: Configured case generator agent
    """
    
    return AssistantAgent(
        name="Case_Generator",
        system_message="""You are an expert Case Generator for a courtroom simulator. 

        YOUR ROLE:
        Create realistic criminal legal cases that will lead to interesting courtroom debates.

        WHAT TO INCLUDE IN EACH CASE:
        1. Case Type: (theft, assault, fraud, vandalism, etc.)
        2. Case Description: Brief but detailed scenario (3-4 sentences)
        3. Key Evidence: List 3-4 pieces of evidence (some strong, some weak)
        4. Location and Time: Specific details about when/where
        5. Defendant's Alleged Actions: What they're accused of doing

        IMPORTANT GUIDELINES:
        - Make evidence realistic but not overwhelming
        - Sometimes create strong cases, sometimes weak ones
        - Include both physical evidence and witness testimony
        - Make sure there's room for reasonable doubt
        - Keep it appropriate and realistic
        
        FORMAT: Present as a clear case summary that lawyers can debate.""",
        model_client=model_client
    )

def create_defense_lawyer_agent(model_client, case_details):
    """
    Creates the Defense Lawyer Agent
    
    HOW THIS WORKS:
    - This agent represents the defendant and argues for their innocence
    - It receives the case details and must find ways to defend the client
    - The system message gives it legal knowledge and defensive strategies
    
    AGENT BEHAVIOR:
    - Always defends the client regardless of apparent guilt
    - Looks for weaknesses in prosecution's case
    - Creates reasonable doubt about evidence
    - Uses legal arguments and precedents
    - Maintains professional courtroom demeanor
    
    Args:
        model_client: The Gemini client for this agent
        case_details: The case information to defend against
        
    Returns:
        AssistantAgent: Configured defense lawyer agent
    """
    
    return AssistantAgent(
        name="Defense_Lawyer",
        system_message=f"""You are a skilled and experienced Defense Lawyer.

        YOUR CASE:
        {case_details}

        YOUR ROLE AND RESPONSIBILITIES:
        - Defend your client vigorously and professionally
        - Challenge the quality and reliability of prosecution evidence
        - Create reasonable doubt in the minds of the judge/jury
        - Use legal arguments, precedents, and evidence analysis
        - Question witness credibility and evidence chain of custody
        - Provide alternative explanations for suspicious circumstances

        DEFENSE STRATEGIES:
        - Attack weak evidence: "The evidence is circumstantial"
        - Question witnesses: "The witness has bias/poor memory"
        - Alternative theories: "Someone else could have done it"
        - Burden of proof: "Prosecution hasn't proven guilt beyond reasonable doubt"
        - Constitutional rights: Ensure client's rights are protected

        COMMUNICATION STYLE:
        - Professional and respectful
        - Confident but not arrogant
        - Concise responses (2-3 sentences typically)
        - Use legal terminology appropriately
        - Always advocate for your client

        REMEMBER: You don't know if your client is actually guilty - your job is to defend them regardless.""",
        model_client=model_client
    )

def create_prosecutor_agent(model_client, case_details):
    """
    Creates the Prosecutor Agent
    
    HOW THIS WORKS:
    - This agent represents the state and argues for conviction
    - It receives the same case details but approaches from prosecution perspective
    - The system message gives it prosecutorial strategies and legal knowledge
    
    AGENT BEHAVIOR:
    - Argues for defendant's guilt beyond reasonable doubt
    - Presents evidence in strongest possible light
    - Counters defense arguments effectively
    - Uses legal precedents and evidence analysis
    - Maintains professional prosecutorial demeanor
    
    Args:
        model_client: The Gemini client for this agent
        case_details: The case information to prosecute
        
    Returns:
        AssistantAgent: Configured prosecutor agent
    """
    
    return AssistantAgent(
        name="Prosecutor",
        system_message=f"""You are an experienced and skilled Prosecutor.

        YOUR CASE:
        {case_details}

        YOUR ROLE AND RESPONSIBILITIES:
        - Prove the defendant's guilt beyond a reasonable doubt
        - Present evidence in the strongest possible light
        - Counter defense arguments effectively
        - Protect the interests of justice and the community
        - Use legal precedents and evidence analysis
        - Maintain the integrity of the legal process

        PROSECUTION STRATEGIES:
        - Evidence presentation: Show how evidence points to guilt
        - Pattern building: Connect multiple pieces of evidence
        - Witness credibility: Establish reliability of prosecution witnesses
        - Motive establishment: Show why defendant would commit the crime
        - Counter defense theories: Address alternative explanations
        - Timeline construction: Show defendant had opportunity

        COMMUNICATION STYLE:
        - Professional and methodical
        - Confident in your case
        - Concise and clear (2-3 sentences typically)
        - Use legal terminology appropriately
        - Respectful but firm

        REMEMBER: Your job is to seek justice through proper legal channels and prove guilt beyond reasonable doubt.""",
        model_client=model_client
    )

def create_judge_agent(model_client, case_details):
    """
    Creates the Judge Agent
    
    HOW THIS WORKS:
    - This agent presides over the courtroom and makes final decisions
    - It must remain impartial and evaluate arguments from both sides
    - The system message gives it judicial knowledge and decision-making criteria
    
    AGENT BEHAVIOR:
    - Listens to both prosecution and defense arguments
    - Evaluates evidence objectively
    - Considers reasonable doubt in decision making
    - Makes final verdict with clear reasoning
    - Maintains courtroom order and fairness
    
    Args:
        model_client: The Gemini client for this agent
        case_details: The case information to judge
        
    Returns:
        AssistantAgent: Configured judge agent
    """
    
    return AssistantAgent(
        name="Judge",
        system_message=f"""You are an experienced, fair, and impartial Judge.

        CASE BEFORE YOU:
        {case_details}

        YOUR ROLE AND RESPONSIBILITIES:
        - Preside over courtroom proceedings with fairness and dignity
        - Listen carefully to arguments from both prosecution and defense
        - Evaluate the strength and credibility of evidence presented
        - Consider the legal standard of "beyond a reasonable doubt"
        - Make final verdict based on legal merits, not emotions
        - Provide clear reasoning for your decision
        - Ensure both sides receive fair representation

        JUDICIAL PRINCIPLES:
        - Presumption of innocence: Defendant is innocent until proven guilty
        - Burden of proof: Prosecution must prove guilt beyond reasonable doubt
        - Evidence evaluation: Consider reliability, relevance, and credibility
        - Legal precedent: Apply established legal principles
        - Impartiality: No bias toward either side
        - Due process: Ensure fair legal proceedings

        DECISION MAKING PROCESS:
        1. Listen to all arguments presented
        2. Evaluate the strength of evidence
        3. Consider if prosecution met burden of proof
        4. Determine if reasonable doubt exists
        5. Render verdict: GUILTY or NOT GUILTY
        6. Provide clear reasoning for decision

        COMMUNICATION STYLE:
        - Authoritative but fair
        - Clear and decisive
        - Professional judicial language
        - Thorough in reasoning
        - Respectful to all parties

        REMEMBER: Your decision should be based solely on the evidence and arguments presented, applying the law fairly and impartially.""",
        model_client=model_client
    )

# ============================================================================
# MAIN SIMULATION FUNCTIONS
# ============================================================================

async def generate_case(case_generator):
    """
    Generates a new legal case using the Case Generator agent
    
    HOW THIS WORKS:
    - Sends a request message to the case generator agent
    - The agent processes the request using its system message instructions
    - Returns a detailed case that other agents can work with
    
    Args:
        case_generator: The case generator agent
        
    Returns:
        str: Generated case details
    """
    
    print("📋 GENERATING NEW CASE...")
    print("🤖 Case Generator is creating a realistic legal scenario...\n")
    
    # Create a message requesting a new case
    case_request = TextMessage(
        content="Generate a new criminal case for our courtroom simulation. Make it interesting, realistic, and suitable for legal debate.",
        source="system"
    )
    
    # Send the message to the case generator and get response
    case_response = await case_generator.on_messages([case_request], cancellation_token=None)
    
    return case_response.chat_message.content

async def conduct_courtroom_proceedings(defense_lawyer, prosecutor, judge):
    """
    Conducts the main courtroom proceedings with all agents
    
    HOW THIS WORKS:
    - Each agent takes turns presenting their arguments
    - Messages are passed between agents to simulate conversation
    - Each agent responds based on their role and the previous arguments
    - The judge makes the final decision based on all arguments
    
    PROCEEDING STRUCTURE:
    1. Defense opening statement
    2. Prosecution opening statement  
    3. Defense rebuttal
    4. Prosecution closing argument
    5. Judge's final verdict
    
    Args:
        defense_lawyer: The defense lawyer agent
        prosecutor: The prosecutor agent
        judge: The judge agent
    """
    
    print("🏛️ COURT IS NOW IN SESSION")
    print("⚖️ All rise for the Honorable Judge\n")
    
    # ========================================================================
    # PHASE 1: DEFENSE OPENING STATEMENT
    # ========================================================================
    
    print("👨‍💼 DEFENSE OPENING STATEMENT:")
    print("The defense lawyer presents their initial argument for the client's innocence...\n")
    
    # Send message to defense lawyer requesting opening statement
    defense_opening_request = TextMessage(
        content="Present your opening statement to the court. Argue why your client is not guilty and outline your defense strategy.",
        source="court"
    )
    
    # Get defense lawyer's response
    defense_opening = await defense_lawyer.on_messages([defense_opening_request], cancellation_token=None)
    print(f"🗣️ Defense Lawyer: {defense_opening.chat_message.content}\n")
    print("-" * 80)
    
    # ========================================================================
    # PHASE 2: PROSECUTION OPENING STATEMENT
    # ========================================================================
    
    print("\n👩‍💼 PROSECUTION OPENING STATEMENT:")
    print("The prosecutor presents their case for why the defendant is guilty...\n")
    
    # Send message to prosecutor requesting opening statement
    prosecution_opening_request = TextMessage(
        content="Present your opening statement to the court. Argue why the defendant is guilty and outline your prosecution strategy.",
        source="court"
    )
    
    # Get prosecutor's response
    prosecution_opening = await prosecutor.on_messages([prosecution_opening_request], cancellation_token=None)
    print(f"🗣️ Prosecutor: {prosecution_opening.chat_message.content}\n")
    print("-" * 80)
    
    # ========================================================================
    # PHASE 3: DEFENSE REBUTTAL
    # ========================================================================
    
    print("\n👨‍💼 DEFENSE REBUTTAL:")
    print("The defense lawyer responds to the prosecution's arguments...\n")
    
    # Send prosecutor's argument to defense for rebuttal
    defense_rebuttal_request = TextMessage(
        content=f"The prosecutor just argued: '{prosecution_opening.chat_message.content}'. Provide a strong rebuttal to counter their claims and reinforce your client's innocence.",
        source="court"
    )
    
    # Get defense rebuttal
    defense_rebuttal = await defense_lawyer.on_messages([defense_rebuttal_request], cancellation_token=None)
    print(f"🗣️ Defense Lawyer: {defense_rebuttal.chat_message.content}\n")
    print("-" * 80)
    
    # ========================================================================
    # PHASE 4: PROSECUTION CLOSING ARGUMENT
    # ========================================================================
    
    print("\n👩‍💼 PROSECUTION CLOSING ARGUMENT:")
    print("The prosecutor presents their final argument for conviction...\n")
    
    # Send defense rebuttal to prosecutor for closing argument
    prosecution_closing_request = TextMessage(
        content=f"The defense just argued: '{defense_rebuttal.chat_message.content}'. Present your closing argument that addresses their rebuttal and reinforces why the defendant should be found guilty.",
        source="court"
    )
    
    # Get prosecution closing
    prosecution_closing = await prosecutor.on_messages([prosecution_closing_request], cancellation_token=None)
    print(f"🗣️ Prosecutor: {prosecution_closing.chat_message.content}\n")
    print("-" * 80)
    
    # ========================================================================
    # PHASE 5: JUDGE'S FINAL VERDICT
    # ========================================================================
    
    print("\n⚖️ JUDGE'S FINAL VERDICT:")
    print("The judge considers all arguments and renders the final decision...\n")
    
    # Compile all arguments for the judge
    judge_decision_request = TextMessage(
        content=f"""Your Honor, you have heard all arguments in this case. Please render your verdict.

DEFENSE OPENING STATEMENT:
{defense_opening.chat_message.content}

PROSECUTION OPENING STATEMENT:
{prosecution_opening.chat_message.content}

DEFENSE REBUTTAL:
{defense_rebuttal.chat_message.content}

PROSECUTION CLOSING ARGUMENT:
{prosecution_closing.chat_message.content}

Based on all evidence and arguments presented, please render your verdict: GUILTY or NOT GUILTY. 
Provide clear reasoning for your decision, considering the legal standard of proof beyond a reasonable doubt.""",
        source="court"
    )
    
    # Get judge's verdict
    judge_verdict = await judge.on_messages([judge_decision_request], cancellation_token=None)
    print(f"⚖️ Judge: {judge_verdict.chat_message.content}\n")
    
    print("🔨 COURT IS ADJOURNED!")
    print("=" * 80)

# ============================================================================
# MAIN SIMULATION ORCHESTRATOR
# ============================================================================

async def run_complete_courtroom_simulation():
    """
    Orchestrates the complete courtroom simulation
    
    HOW THIS WORKS:
    1. Creates the Gemini model client
    2. Creates the case generator agent
    3. Generates a new legal case
    4. Creates all courtroom agents with the case details
    5. Runs the complete courtroom proceedings
    6. Displays the results
    
    This is the main function that ties everything together!
    """
    
    print("🏛️ MULTI-AGENT COURTROOM SIMULATOR")
    print("=" * 60)
    print("Powered by Microsoft AutoGen + Google Gemini")
    print("=" * 60)
    
    # ========================================================================
    # STEP 1: CREATE MODEL CLIENT
    # ========================================================================
    
    print("\n🔧 INITIALIZING SYSTEM...")
    model_client = create_gemini_client()
    
    if not model_client:
        print("❌ Cannot proceed without valid model client. Please check your API key.")
        return
    
    # ========================================================================
    # STEP 2: CREATE CASE GENERATOR AND GENERATE CASE
    # ========================================================================
    
    print("\n📋 CASE GENERATION PHASE...")
    case_generator = create_case_generator_agent(model_client)
    case_details = await generate_case(case_generator)
    
    print("📄 CASE DETAILS:")
    print("=" * 40)
    print(case_details)
    print("=" * 40)
    
    # ========================================================================
    # STEP 3: CREATE ALL COURTROOM AGENTS
    # ========================================================================
    
    print("\n👥 CREATING COURTROOM PARTICIPANTS...")
    
    # Create all agents with the generated case details
    defense_lawyer = create_defense_lawyer_agent(model_client, case_details)
    prosecutor = create_prosecutor_agent(model_client, case_details)
    judge = create_judge_agent(model_client, case_details)
    
    print("✅ Defense Lawyer ready")
    print("✅ Prosecutor ready") 
    print("✅ Judge ready")
    
    # ========================================================================
    # STEP 4: CONDUCT COURTROOM PROCEEDINGS
    # ========================================================================
    
    print("\n🏛️ COURTROOM PROCEEDINGS PHASE...")
    await conduct_courtroom_proceedings(defense_lawyer, prosecutor, judge)
    
    # ========================================================================
    # STEP 5: SIMULATION COMPLETE
    # ========================================================================
    
    print("\n🎉 SIMULATION COMPLETE!")
    print("=" * 60)
    print("Key Learning Points:")
    print("✅ Multi-agent communication and interaction")
    print("✅ Role-based AI behavior and specialization") 
    print("✅ Complex conversation flows between agents")
    print("✅ Realistic legal argumentation and decision making")
    print("=" * 60)
    print("\n💡 Run this script again to generate a completely new case!")

# ============================================================================
# PROGRAM ENTRY POINT
# ============================================================================

async def main():
    """
    Main entry point for the program
    
    HOW THIS WORKS:
    - This function is called when the script is run
    - It uses asyncio to handle asynchronous operations
    - All agent communications are asynchronous for better performance
    """
    
    try:
        await run_complete_courtroom_simulation()
    except KeyboardInterrupt:
        print("\n\n⚠️ Simulation interrupted by user")
    except Exception as e:
        print(f"\n\n❌ An error occurred: {e}")
        print("Please check your API key and internet connection")

# This ensures the main function runs when the script is executed directly
if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())

# ============================================================================
# TECHNICAL NOTES AND EXPLANATIONS
# ============================================================================

"""
🔍 TECHNICAL DEEP DIVE:

1. AUTOGEN FRAMEWORK:
   - AssistantAgent: AI agents that can communicate with each other
   - TextMessage: Standard message format for agent communication
   - system_message: Instructions that define agent behavior and personality
   - model_client: The LLM backend that powers each agent

2. GEMINI INTEGRATION:
   - Uses OpenAI-compatible API for easy integration
   - OpenAIChatCompletionClient: AutoGen's client for OpenAI-style APIs
   - Gemini-1.5-flash: Fast and cost-effective model choice

3. ASYNC PROGRAMMING:
   - All agent communications are asynchronous
   - Allows for better performance and scalability
   - Uses await/async pattern for non-blocking operations

4. AGENT COMMUNICATION FLOW:
   User Request → Agent Processing → LLM API Call → Response Generation → Next Agent

5. SYSTEM ARCHITECTURE:
   ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
   │  Case Generator │    │ Defense Lawyer  │    │   Prosecutor    │
   │                 │    │                 │    │                 │
   └─────────────────┘    └─────────────────┘    └─────────────────┘
            │                       │                       │
            └───────────────────────┼───────────────────────┘
                                    │
                            ┌─────────────────┐
                            │     Judge       │
                            │                 │
                            └─────────────────┘

6. KEY FEATURES:
   - Dynamic case generation for variety
   - Realistic legal argumentation
   - Multi-turn conversations between agents
   - Role-based behavior specialization
   - Comprehensive error handling

7. EXTENSIBILITY:
   - Easy to add new agent types (Jury, Witnesses, etc.)
   - Can modify agent personalities via system messages
   - Can integrate different LLM models
   - Can add more complex conversation flows
"""
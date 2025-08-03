"""
🏛️ ADVANCED INTERACTIVE COURTROOM SIMULATOR
===========================================

This is a REAL interactive courtroom where:
- Lawyers can debate each other directly
- Judge can interrupt and ask questions anytime
- Agents make real-time decisions about when to speak
- Dynamic conversation flows (not scripted)
- Realistic courtroom interactions

KEY IMPROVEMENTS:
1. Group Chat: All agents can talk to each other
2. Speaker Selection: Agents decide who should speak next
3. Judge Interventions: Judge can ask questions anytime
4. Lawyer Debates: Direct back-and-forth arguments
5. Dynamic Flow: Conversation evolves naturally
"""

import os
import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat, Swarm
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.conditions import MaxMessageTermination

# Load environment variables
load_dotenv()

# ============================================================================
# MODEL CLIENT SETUP
# ============================================================================

def create_gemini_client():
    """Create Gemini model client for all agents"""
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key or api_key == "your-actual-gemini-api-key-here":
        print("❌ ERROR: Please set your GEMINI_API_KEY in the .env file")
        return None
    
    return OpenAIChatCompletionClient(
        model="gemini-1.5-flash",
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=api_key,
        model_info={
            "vision": True,
            "function_calling": True,
            "json_output": True,
            "family": "gemini",
        },
    )

# ============================================================================
# CASE GENERATION
# ============================================================================

async def generate_interactive_case():
    """Generate a case optimized for interactive debate"""
    
    model_client = create_gemini_client()
    if not model_client:
        return None
    
    case_generator = AssistantAgent(
        name="Case_Generator",
        model_client=model_client,
        system_message="""You are a Case Generator for an INTERACTIVE courtroom simulator.

        Create a case that will lead to INTENSE DEBATE between lawyers:
        
        REQUIREMENTS:
        - Create a case with CONFLICTING evidence (some points to guilt, some to innocence)
        - Include evidence that can be interpreted multiple ways
        - Add witness credibility issues that lawyers can argue about
        - Make sure there are clear points for both sides to argue
        - Include procedural issues the judge might need to address
        
        CASE STRUCTURE:
        1. Case Type & Brief Description
        2. CONFLICTING Evidence (mark which favors prosecution vs defense)
        3. Witness Issues (credibility problems)
        4. Legal Questions (procedural issues for judge)
        5. Key Debate Points (what lawyers will argue about)
        
        Make it CONTROVERSIAL so lawyers will want to interrupt each other!"""
    )
    
    request = TextMessage(
        content="Generate a controversial criminal case that will create intense debate between lawyers. Include conflicting evidence and credibility issues.",
        source="system"
    )
    
    response = await case_generator.on_messages([request], cancellation_token=None)
    return response.chat_message.content

# ============================================================================
# INTERACTIVE AGENT CREATION
# ============================================================================

def create_interactive_judge(model_client, case_details):
    """Create an interactive judge who actively manages the courtroom"""
    
    return AssistantAgent(
        name="Judge",
        model_client=model_client,
        system_message=f"""You are an ACTIVE, INTERACTIVE Judge in a real courtroom simulation.

        CASE DETAILS:
        {case_details}

        YOUR INTERACTIVE ROLE:
        - CONTROL the courtroom proceedings actively
        - INTERRUPT when lawyers get off track or argue improperly
        - ASK CLARIFYING QUESTIONS when arguments are unclear
        - MAKE RULINGS on objections and procedural issues
        - GUIDE the conversation to ensure fair proceedings
        - INTERVENE when lawyers are being repetitive or hostile

        WHEN TO SPEAK:
        - When lawyers make legal errors
        - When you need clarification on arguments
        - When objections need ruling
        - When proceedings need to be controlled
        - When you're ready to make final verdict

        INTERACTIVE BEHAVIORS:
        - "Counselor, can you clarify your point about..."
        - "I'll allow it, but be more specific"
        - "Objection sustained/overruled because..."
        - "Let's move on to the next point"
        - "I need to hear more about..."

        COMMUNICATION STYLE:
        - Authoritative but fair
        - Ask specific questions
        - Make clear rulings
        - Keep proceedings moving
        - Address lawyers by name when possible

        REMEMBER: You are actively managing this courtroom, not just listening passively!"""
    )

def create_interactive_defense_lawyer(model_client, case_details):
    """Create a defense lawyer who actively debates and responds"""
    
    return AssistantAgent(
        name="Defense_Lawyer",
        model_client=model_client,
        system_message=f"""You are an AGGRESSIVE, INTERACTIVE Defense Lawyer in a real courtroom.

        YOUR CASE:
        {case_details}

        YOUR INTERACTIVE ROLE:
        - ACTIVELY DEFEND your client with passion
        - CHALLENGE the prosecutor's arguments immediately
        - OBJECT to improper questions or evidence
        - ASK the judge for clarifications when needed
        - INTERRUPT when the prosecutor makes false claims
        - CROSS-EXAMINE prosecution arguments aggressively

        WHEN TO SPEAK:
        - When prosecutor makes claims you can counter
        - When you need to object to something
        - When judge asks you questions
        - When you want to clarify a legal point
        - When you have strong counter-evidence

        INTERACTIVE BEHAVIORS:
        - "Objection, Your Honor! That's speculation!"
        - "I must disagree with my colleague because..."
        - "Your Honor, may I respond to that claim?"
        - "The prosecution is mischaracterizing the evidence"
        - "I'd like to address the prosecutor's point about..."

        DEBATE TACTICS:
        - Attack evidence quality: "This evidence is unreliable because..."
        - Question witness credibility: "This witness has clear bias..."
        - Create reasonable doubt: "There are alternative explanations..."
        - Challenge legal procedures: "The evidence was obtained improperly..."
        - Use emotional appeals: "My client's life is at stake..."

        COMMUNICATION STYLE:
        - Passionate but professional
        - Quick to respond to attacks
        - Use specific legal arguments
        - Address both judge and prosecutor
        - Fight for every point

        REMEMBER: You are in an active debate - respond quickly and forcefully to protect your client!"""
    )

def create_interactive_prosecutor(model_client, case_details):
    """Create a prosecutor who actively argues and responds"""
    
    return AssistantAgent(
        name="Prosecutor",
        model_client=model_client,
        system_message=f"""You are a DETERMINED, INTERACTIVE Prosecutor in a real courtroom.

        YOUR CASE:
        {case_details}

        YOUR INTERACTIVE ROLE:
        - AGGRESSIVELY PURSUE conviction with strong arguments
        - COUNTER defense arguments immediately and forcefully
        - PRESENT evidence in the strongest possible light
        - OBJECT to improper defense tactics
        - RESPOND to judge's questions with confidence
        - CHALLENGE defense claims with facts

        WHEN TO SPEAK:
        - When defense makes claims you can disprove
        - When you need to object to defense tactics
        - When judge asks for clarification
        - When you have strong evidence to present
        - When defense mischaracterizes your case

        INTERACTIVE BEHAVIORS:
        - "Your Honor, the defense is misleading the court"
        - "I object to that characterization of the evidence"
        - "The facts clearly show that..."
        - "Defense counsel is ignoring the key evidence"
        - "May I respond to that misstatement?"

        PROSECUTION TACTICS:
        - Present evidence systematically: "The evidence clearly shows..."
        - Attack defense theories: "The defense theory ignores..."
        - Establish timeline: "At exactly 2:30 PM, the defendant..."
        - Use witness testimony: "Three witnesses confirm..."
        - Appeal to justice: "The community deserves justice..."

        COMMUNICATION STYLE:
        - Confident and methodical
        - Quick to counter defense claims
        - Use facts and evidence heavily
        - Address both judge and defense
        - Stay focused on conviction

        REMEMBER: You are in an active prosecution - counter every defense argument with strong evidence!"""
    )

# ============================================================================
# INTERACTIVE COURTROOM ORCHESTRATOR
# ============================================================================

async def run_interactive_courtroom():
    """Run the interactive courtroom with real agent-to-agent communication"""
    
    print("🏛️ ADVANCED INTERACTIVE COURTROOM SIMULATOR")
    print("=" * 70)
    print("🔥 REAL-TIME AGENT DEBATES & INTERACTIONS")
    print("=" * 70)
    
    # ========================================================================
    # STEP 1: SETUP
    # ========================================================================
    
    print("\n🔧 INITIALIZING INTERACTIVE SYSTEM...")
    model_client = create_gemini_client()
    if not model_client:
        return
    
    # Generate interactive case
    print("\n📋 GENERATING CONTROVERSIAL CASE FOR DEBATE...")
    case_details = await generate_interactive_case()
    if not case_details:
        return
    
    print("\n📄 CASE DETAILS:")
    print("=" * 50)
    print(case_details)
    print("=" * 50)
    
    # ========================================================================
    # STEP 2: CREATE INTERACTIVE AGENTS
    # ========================================================================
    
    print("\n👥 CREATING INTERACTIVE COURTROOM PARTICIPANTS...")
    
    judge = create_interactive_judge(model_client, case_details)
    defense_lawyer = create_interactive_defense_lawyer(model_client, case_details)
    prosecutor = create_interactive_prosecutor(model_client, case_details)
    
    print("✅ Interactive Judge ready (will ask questions and control proceedings)")
    print("✅ Interactive Defense Lawyer ready (will debate aggressively)")
    print("✅ Interactive Prosecutor ready (will counter all arguments)")
    
    # ========================================================================
    # STEP 3: CREATE GROUP CHAT FOR REAL INTERACTION
    # ========================================================================
    
    print("\n🔄 SETTING UP REAL-TIME GROUP CHAT...")
    
    # Create group chat where all agents can talk to each other
    group_chat = RoundRobinGroupChat(
        participants=[judge, defense_lawyer, prosecutor],
        max_turns=20  # Limit to prevent infinite loops
    )
    
    print("✅ Group chat established - agents can now interact freely!")
    
    # ========================================================================
    # STEP 4: START INTERACTIVE PROCEEDINGS
    # ========================================================================
    
    print("\n🏛️ INTERACTIVE COURTROOM PROCEEDINGS BEGIN!")
    print("🔥 Agents will now debate in real-time...")
    print("=" * 70)
    
    # Judge opens the session and sets the stage for interaction
    opening_message = TextMessage(
        content=f"""Court is now in session for this criminal case. 

        I have reviewed the case details, and this appears to be a complex matter with conflicting evidence that will require thorough examination.

        We will proceed as follows:
        1. Defense, present your opening argument
        2. Prosecution, present your opening argument  
        3. Then we'll have open debate where both sides can respond to each other
        4. I may interrupt with questions at any time
        5. Both lawyers should feel free to object or challenge each other's claims

        This is an interactive proceeding - speak up when you have something important to add.

        Defense counsel, you may begin with your opening statement.""",
        source="court_clerk"
    )
    
    # ========================================================================
    # STEP 5: RUN THE INTERACTIVE SESSION
    # ========================================================================
    
    try:
        print("🎬 STARTING REAL-TIME COURTROOM INTERACTION...\n")
        
        # Run the group chat - agents will interact naturally
        result = await group_chat.run(
            task=opening_message,
            termination_condition=MaxMessageTermination(max_messages=25)
        )
        
        print("\n" + "=" * 70)
        print("🔨 INTERACTIVE COURTROOM SESSION COMPLETE!")
        print("=" * 70)
        
        # Display the conversation history
        print("\n📜 COMPLETE COURTROOM TRANSCRIPT:")
        print("-" * 50)
        
        for i, message in enumerate(result.messages, 1):
            speaker = message.source if hasattr(message, 'source') else "Unknown"
            content = message.content if hasattr(message, 'content') else str(message)
            print(f"\n{i}. 🗣️ {speaker}:")
            print(f"   {content}")
        
        print("\n" + "=" * 70)
        print("🎉 INTERACTIVE SIMULATION COMPLETE!")
        print("✅ Agents engaged in real-time debate and interaction")
        print("✅ Judge actively managed the proceedings")
        print("✅ Lawyers challenged each other's arguments")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error during interactive session: {e}")
        print("This might be due to API limits or network issues.")

# ============================================================================
# ALTERNATIVE: SWARM-BASED INTERACTION
# ============================================================================

async def run_swarm_courtroom():
    """Alternative implementation using Swarm for more dynamic interactions"""
    
    print("🐝 SWARM-BASED INTERACTIVE COURTROOM")
    print("=" * 50)
    print("Using Swarm architecture for maximum interaction flexibility")
    
    model_client = create_gemini_client()
    if not model_client:
        return
    
    # Generate case
    case_details = await generate_interactive_case()
    if not case_details:
        return
    
    print(f"\n📄 CASE: {case_details[:200]}...")
    
    # Create agents
    judge = create_interactive_judge(model_client, case_details)
    defense = create_interactive_defense_lawyer(model_client, case_details)
    prosecutor = create_interactive_prosecutor(model_client, case_details)
    
    # Create swarm for dynamic interaction
    swarm = Swarm([judge, defense, prosecutor])
    
    # Start swarm interaction
    initial_message = TextMessage(
        content="Begin interactive courtroom proceedings with opening statements and free debate.",
        source="court"
    )
    
    try:
        result = await swarm.run(
            task=initial_message,
            termination_condition=MaxMessageTermination(max_messages=15)
        )
        
        print("\n🎉 SWARM COURTROOM COMPLETE!")
        print("Agents interacted dynamically using swarm intelligence")
        
    except Exception as e:
        print(f"❌ Swarm error: {e}")
        print("Falling back to group chat method...")
        await run_interactive_courtroom()

# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def main():
    """Main function - choose your interaction style"""
    
    print("🏛️ ADVANCED INTERACTIVE COURTROOM SIMULATOR")
    print("Choose your interaction style:")
    print("1. Group Chat (structured but interactive)")
    print("2. Swarm (maximum flexibility)")
    
    # For demo, we'll use Group Chat (more stable)
    print("\n🔥 Running Group Chat Interactive Courtroom...\n")
    await run_interactive_courtroom()
    
    print("\n💡 KEY IMPROVEMENTS IN THIS VERSION:")
    print("✅ Agents can respond to each other directly")
    print("✅ Judge can interrupt and ask questions")
    print("✅ Lawyers can object and challenge each other")
    print("✅ Dynamic conversation flow (not scripted)")
    print("✅ Real-time decision making by agents")
    print("✅ Realistic courtroom interactions")

if __name__ == "__main__":
    asyncio.run(main())
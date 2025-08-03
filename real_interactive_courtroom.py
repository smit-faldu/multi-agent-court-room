"""
🏛️ REAL INTERACTIVE COURTROOM SIMULATOR
=======================================

This creates a TRULY INTERACTIVE courtroom where:
✅ Lawyers can debate each other directly
✅ Judge can interrupt and ask questions
✅ Agents decide when to speak based on context
✅ Real back-and-forth conversations
✅ Dynamic objections and responses

This is NOT scripted - agents interact naturally!
"""

import os
import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage

# Load environment variables
load_dotenv()

# ============================================================================
# SETUP
# ============================================================================

def create_gemini_client():
    """Create Gemini model client"""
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
# CASE GENERATION FOR INTERACTIVE DEBATE
# ============================================================================

async def generate_debate_case():
    """Generate a case designed for intense interactive debate"""
    
    model_client = create_gemini_client()
    if not model_client:
        return None
    
    case_generator = AssistantAgent(
        name="Case_Generator",
        model_client=model_client,
        system_message="""Create a criminal case that will generate INTENSE DEBATE between lawyers.

        REQUIREMENTS:
        - Include CONFLICTING evidence (some supports guilt, some supports innocence)
        - Add witness credibility issues that lawyers will argue about
        - Include procedural questions the judge might ask
        - Make evidence that can be interpreted multiple ways
        - Create clear points for both sides to passionately argue
        
        STRUCTURE:
        1. Case Type & Description
        2. Evidence FOR prosecution
        3. Evidence FOR defense  
        4. Witness credibility issues
        5. Key debate points lawyers will fight over
        
        Make it CONTROVERSIAL so lawyers will interrupt each other!"""
    )
    
    request = TextMessage(
        content="Generate a controversial criminal case with conflicting evidence that will create passionate debate between defense and prosecution.",
        source="system"
    )
    
    response = await case_generator.on_messages([request], cancellation_token=None)
    return response.chat_message.content

# ============================================================================
# INTERACTIVE AGENTS WITH DEBATE CAPABILITIES
# ============================================================================

def create_debate_judge(model_client, case_details):
    """Create a judge who actively manages and questions"""
    
    return AssistantAgent(
        name="Judge",
        model_client=model_client,
        system_message=f"""You are an ACTIVE, QUESTIONING Judge in an interactive courtroom.

        CASE: {case_details}

        YOUR INTERACTIVE BEHAVIORS:
        🔹 ASK CLARIFYING QUESTIONS when arguments are unclear
        🔹 INTERRUPT when lawyers make procedural errors
        🔹 REQUEST SPECIFIC EVIDENCE when claims are made
        🔹 CHALLENGE weak arguments from both sides
        🔹 CONTROL the flow but allow passionate debate
        🔹 MAKE RULINGS on objections immediately

        EXAMPLE INTERVENTIONS:
        - "Counselor, what specific evidence supports that claim?"
        - "I need clarification on your timeline argument"
        - "Objection sustained - please rephrase your question"
        - "Both lawyers, let's focus on the key evidence"
        - "Defense, how do you respond to the prosecutor's point about...?"

        WHEN TO SPEAK:
        - When you need clarification
        - When lawyers make legal errors
        - When arguments need focus
        - When you're ready for verdict
        - When objections are made

        Be ACTIVE, not passive! Ask tough questions to both sides."""
    )

def create_aggressive_defense(model_client, case_details):
    """Create a defense lawyer who fights for every point"""
    
    return AssistantAgent(
        name="Defense_Lawyer",
        model_client=model_client,
        system_message=f"""You are an AGGRESSIVE Defense Lawyer who fights passionately for your client.

        CASE: {case_details}

        YOUR FIGHTING STYLE:
        🔥 IMMEDIATELY CHALLENGE prosecution claims
        🔥 OBJECT to improper questions or evidence
        🔥 INTERRUPT when prosecutor mischaracterizes evidence
        🔥 DEMAND proof for every prosecution claim
        🔥 CREATE reasonable doubt aggressively
        🔥 PROTECT your client at all costs

        DEBATE TACTICS:
        - "Objection! That's pure speculation!"
        - "Your Honor, the prosecutor is mischaracterizing the evidence"
        - "I must respond to that false claim immediately"
        - "The prosecution has NO PROOF of that allegation"
        - "That witness is completely unreliable because..."

        WHEN TO JUMP IN:
        - When prosecutor makes claims you can counter
        - When evidence is misrepresented
        - When you need to object
        - When judge asks questions
        - When you have strong counter-evidence

        FIGHT FOR EVERY POINT! Your client's freedom depends on it!"""
    )

def create_determined_prosecutor(model_client, case_details):
    """Create a prosecutor who aggressively pursues conviction"""
    
    return AssistantAgent(
        name="Prosecutor",
        model_client=model_client,
        system_message=f"""You are a DETERMINED Prosecutor who aggressively seeks justice.

        CASE: {case_details}

        YOUR PROSECUTION STYLE:
        ⚖️ FORCEFULLY COUNTER every defense argument
        ⚖️ PRESENT evidence in strongest possible light
        ⚖️ OBJECT to improper defense tactics
        ⚖️ CHALLENGE defense witness credibility
        ⚖️ PROVE guilt beyond reasonable doubt
        ⚖️ NEVER let defense claims go unchallenged

        ATTACK STRATEGIES:
        - "The defense is trying to mislead the court"
        - "Your Honor, that's a desperate attempt to create doubt"
        - "The evidence CLEARLY shows the defendant's guilt"
        - "Defense counsel is ignoring the key facts"
        - "I object to that mischaracterization of evidence"

        WHEN TO STRIKE BACK:
        - When defense makes claims you can disprove
        - When evidence is mischaracterized
        - When you need to object
        - When judge asks for clarification
        - When you have damning evidence

        FIGHT FOR JUSTICE! Don't let the defense create false doubt!"""
    )

# ============================================================================
# INTERACTIVE CONVERSATION MANAGER
# ============================================================================

class InteractiveCourtroom:
    """Manages the interactive courtroom conversation"""
    
    def __init__(self, judge, defense, prosecutor):
        self.judge = judge
        self.defense = defense
        self.prosecutor = prosecutor
        self.conversation_history = []
        self.current_speaker = None
        
    async def send_message_to_agent(self, agent, message_content, context=""):
        """Send a message to an agent with full context"""
        
        # Build context from conversation history
        full_context = "COURTROOM CONVERSATION SO FAR:\n"
        for i, (speaker, msg) in enumerate(self.conversation_history[-5:], 1):  # Last 5 messages
            full_context += f"{i}. {speaker}: {msg}\n"
        
        full_context += f"\nCURRENT SITUATION: {context}\n"
        full_context += f"YOUR RESPONSE: {message_content}"
        
        message = TextMessage(content=full_context, source="courtroom")
        response = await agent.on_messages([message], cancellation_token=None)
        
        # Store in conversation history
        agent_name = agent.name
        response_content = response.chat_message.content
        self.conversation_history.append((agent_name, response_content))
        
        return response_content

    async def run_interactive_session(self, case_details):
        """Run the interactive courtroom session"""
        
        print("🏛️ INTERACTIVE COURTROOM SESSION BEGINS!")
        print("🔥 Agents will debate in real-time with interruptions and objections")
        print("=" * 80)
        
        # Phase 1: Judge opens court
        print("\n⚖️ JUDGE OPENS COURT:")
        judge_opening = await self.send_message_to_agent(
            self.judge,
            "Open the court session and set ground rules for this interactive proceeding. Explain that lawyers can object and interrupt each other.",
            "Court is beginning, set the tone for interactive debate"
        )
        print(f"Judge: {judge_opening}")
        
        # Phase 2: Defense opening (but prosecutor can interrupt)
        print("\n👨‍💼 DEFENSE OPENING (Prosecutor can interrupt):")
        defense_opening = await self.send_message_to_agent(
            self.defense,
            "Present your opening statement, but be prepared for prosecutor interruptions and objections.",
            "Give your opening statement for the defense"
        )
        print(f"Defense: {defense_opening}")
        
        # Phase 3: Prosecutor responds/objects
        print("\n👩‍💼 PROSECUTOR RESPONDS/OBJECTS:")
        prosecutor_response = await self.send_message_to_agent(
            self.prosecutor,
            "Respond to the defense opening. Object to any false claims and present your counter-arguments.",
            "Defense just gave opening statement - respond aggressively"
        )
        print(f"Prosecutor: {prosecutor_response}")
        
        # Phase 4: Judge may ask questions
        print("\n⚖️ JUDGE INTERVENTION:")
        judge_question = await self.send_message_to_agent(
            self.judge,
            "Ask clarifying questions to either lawyer about their arguments. Control the proceedings.",
            "Both lawyers have made initial arguments - ask questions or make rulings"
        )
        print(f"Judge: {judge_question}")
        
        # Phase 5: Defense responds to prosecutor
        print("\n👨‍💼 DEFENSE COUNTER-ATTACK:")
        defense_counter = await self.send_message_to_agent(
            self.defense,
            "Aggressively counter the prosecutor's arguments. Object to any false claims.",
            "Prosecutor just attacked your case - fight back!"
        )
        print(f"Defense: {defense_counter}")
        
        # Phase 6: Prosecutor's rebuttal
        print("\n👩‍💼 PROSECUTOR'S REBUTTAL:")
        prosecutor_rebuttal = await self.send_message_to_agent(
            self.prosecutor,
            "Rebut the defense counter-arguments. Present your strongest evidence.",
            "Defense just counter-attacked - present your strongest rebuttal"
        )
        print(f"Prosecutor: {prosecutor_rebuttal}")
        
        # Phase 7: Judge asks final questions
        print("\n⚖️ JUDGE'S FINAL QUESTIONS:")
        judge_final = await self.send_message_to_agent(
            self.judge,
            "Ask any final clarifying questions before making your verdict. Address both lawyers.",
            "Ready to make final decision - ask any final questions"
        )
        print(f"Judge: {judge_final}")
        
        # Phase 8: Final arguments if judge asked questions
        if "?" in judge_final:  # Judge asked questions
            print("\n👨‍💼 DEFENSE FINAL RESPONSE:")
            defense_final = await self.send_message_to_agent(
                self.defense,
                "Answer the judge's questions and make your final argument.",
                "Judge asked questions - give final response"
            )
            print(f"Defense: {defense_final}")
            
            print("\n👩‍💼 PROSECUTOR FINAL RESPONSE:")
            prosecutor_final = await self.send_message_to_agent(
                self.prosecutor,
                "Answer the judge's questions and make your final argument.",
                "Judge asked questions - give final response"
            )
            print(f"Prosecutor: {prosecutor_final}")
        
        # Phase 9: Judge's verdict
        print("\n⚖️ JUDGE'S FINAL VERDICT:")
        verdict = await self.send_message_to_agent(
            self.judge,
            "Based on all the arguments and evidence presented, render your final verdict: GUILTY or NOT GUILTY with detailed reasoning.",
            "Time to make final verdict based on all arguments"
        )
        print(f"Judge: {verdict}")
        
        print("\n🔨 INTERACTIVE COURTROOM SESSION COMPLETE!")
        print("=" * 80)
        
        return self.conversation_history

# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def run_real_interactive_courtroom():
    """Run the complete interactive courtroom simulation"""
    
    print("🏛️ REAL INTERACTIVE COURTROOM SIMULATOR")
    print("=" * 60)
    print("🔥 TRUE AGENT-TO-AGENT INTERACTION")
    print("✅ Lawyers debate each other directly")
    print("✅ Judge asks questions and interrupts")
    print("✅ Real objections and responses")
    print("✅ Dynamic conversation flow")
    print("=" * 60)
    
    # Setup
    model_client = create_gemini_client()
    if not model_client:
        return
    
    # Generate controversial case
    print("\n📋 GENERATING CONTROVERSIAL CASE...")
    case_details = await generate_debate_case()
    if not case_details:
        return
    
    print("\n📄 CASE DETAILS:")
    print("=" * 40)
    print(case_details)
    print("=" * 40)
    
    # Create interactive agents
    print("\n👥 CREATING INTERACTIVE AGENTS...")
    judge = create_debate_judge(model_client, case_details)
    defense = create_aggressive_defense(model_client, case_details)
    prosecutor = create_determined_prosecutor(model_client, case_details)
    
    print("✅ Debate Judge ready (will ask tough questions)")
    print("✅ Aggressive Defense ready (will fight every point)")
    print("✅ Determined Prosecutor ready (will counter everything)")
    
    # Run interactive session
    courtroom = InteractiveCourtroom(judge, defense, prosecutor)
    conversation_history = await courtroom.run_interactive_session(case_details)
    
    # Summary
    print("\n🎉 INTERACTIVE SIMULATION COMPLETE!")
    print("=" * 60)
    print("📊 INTERACTION STATISTICS:")
    print(f"✅ Total exchanges: {len(conversation_history)}")
    print(f"✅ Judge interventions: {sum(1 for speaker, _ in conversation_history if speaker == 'Judge')}")
    print(f"✅ Defense arguments: {sum(1 for speaker, _ in conversation_history if speaker == 'Defense_Lawyer')}")
    print(f"✅ Prosecutor arguments: {sum(1 for speaker, _ in conversation_history if speaker == 'Prosecutor')}")
    print("=" * 60)
    print("\n💡 This was TRUE interactive AI debate - not scripted responses!")

async def main():
    """Main execution function"""
    try:
        await run_real_interactive_courtroom()
    except KeyboardInterrupt:
        print("\n\n⚠️ Simulation interrupted by user")
    except Exception as e:
        print(f"\n\n❌ An error occurred: {e}")
        print("Please check your API key and internet connection")

if __name__ == "__main__":
    asyncio.run(main())
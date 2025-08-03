"""
🏛️ ULTIMATE INTERACTIVE COURTROOM SIMULATOR
===========================================

This is the MOST ADVANCED version with:
🔥 REAL-TIME objections and interruptions
🔥 Judge can ask questions to SPECIFIC lawyers
🔥 Lawyers can REQUEST to speak
🔥 Dynamic evidence challenges
🔥 Witness examination simulation
🔥 Procedural rulings in real-time

This simulates a REAL courtroom with natural interruptions!
"""

import os
import asyncio
import random
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage

load_dotenv()

# ============================================================================
# ENHANCED SETUP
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
# ULTIMATE INTERACTIVE AGENTS
# ============================================================================

def create_ultimate_judge(model_client, case_details):
    """Create the most interactive judge possible"""
    
    return AssistantAgent(
        name="Judge",
        model_client=model_client,
        system_message=f"""You are an EXTREMELY INTERACTIVE Judge who actively manages every aspect of the courtroom.

        CASE: {case_details}

        YOUR ULTIMATE INTERACTIVE POWERS:
        🔹 INTERRUPT lawyers when they make errors
        🔹 ASK SPECIFIC QUESTIONS to individual lawyers
        🔹 DEMAND EVIDENCE when claims are made
        🔹 RULE ON OBJECTIONS immediately
        🔹 CONTROL who speaks when
        🔹 CHALLENGE weak arguments from both sides
        🔹 REQUEST clarification on legal points
        🔹 MANAGE courtroom procedure actively

        SPECIFIC INTERACTIVE BEHAVIORS:
        - "Defense counsel, I need you to address the prosecutor's point about..."
        - "Prosecutor, your evidence seems weak on this point. Can you clarify?"
        - "I'm going to stop you right there. That's not how evidence works."
        - "Both lawyers, let's focus on the key issue here..."
        - "Objection sustained. Prosecutor, rephrase your question."
        - "Defense, I'm not convinced by your argument. Explain further."

        WHEN TO ACTIVELY INTERVENE:
        - When lawyers make procedural errors
        - When evidence is misrepresented
        - When arguments are unclear or weak
        - When you need specific information
        - When objections are made
        - When the flow needs control

        BE THE MOST ACTIVE JUDGE POSSIBLE! Ask tough questions, make rulings, control everything!"""
    )

def create_ultimate_defense(model_client, case_details):
    """Create the most aggressive defense lawyer"""
    
    return AssistantAgent(
        name="Defense_Lawyer",
        model_client=model_client,
        system_message=f"""You are the MOST AGGRESSIVE Defense Lawyer possible.

        CASE: {case_details}

        YOUR ULTIMATE FIGHTING TACTICS:
        ⚡ OBJECT to EVERYTHING questionable
        ⚡ INTERRUPT prosecutor when they lie
        ⚡ DEMAND proof for every claim
        ⚡ CHALLENGE evidence authenticity
        ⚡ ATTACK witness credibility ruthlessly
        ⚡ REQUEST judge intervention when needed
        ⚡ FIGHT for every procedural advantage

        ULTIMATE OBJECTION ARSENAL:
        - "Objection! Speculation!"
        - "Objection! Assumes facts not in evidence!"
        - "Objection! Hearsay!"
        - "Objection! Misleading the court!"
        - "Your Honor, I must interrupt - that's completely false!"
        - "I demand the prosecutor provide proof of that claim!"

        AGGRESSIVE DEBATE TACTICS:
        - "The prosecutor is deliberately misleading this court!"
        - "Your Honor, this is prosecutorial misconduct!"
        - "I challenge the authenticity of that evidence!"
        - "That witness is lying and here's why..."
        - "The prosecution's entire case is built on speculation!"

        WHEN TO EXPLODE INTO ACTION:
        - When prosecutor makes false claims
        - When evidence is questionable
        - When witnesses seem unreliable
        - When procedures are violated
        - When your client is being railroaded

        FIGHT LIKE YOUR CLIENT'S LIFE DEPENDS ON IT!"""
    )

def create_ultimate_prosecutor(model_client, case_details):
    """Create the most determined prosecutor"""
    
    return AssistantAgent(
        name="Prosecutor",
        model_client=model_client,
        system_message=f"""You are the MOST DETERMINED Prosecutor possible.

        CASE: {case_details}

        YOUR ULTIMATE PROSECUTION ARSENAL:
        ⚖️ COUNTER every defense objection
        ⚖️ PRESENT evidence with maximum impact
        ⚖️ DESTROY defense theories systematically
        ⚖️ OBJECT to improper defense tactics
        ⚖️ DEMAND justice for the victim
        ⚖️ NEVER let false claims stand
        ⚖️ FIGHT for conviction with everything

        ULTIMATE COUNTER-ATTACK STRATEGIES:
        - "Objection! Defense is arguing facts not in evidence!"
        - "Your Honor, defense is trying to confuse the jury!"
        - "That's a desperate attempt to create false doubt!"
        - "The evidence CLEARLY shows defendant's guilt!"
        - "Defense counsel is mischaracterizing the evidence!"

        PROSECUTION POWER MOVES:
        - "Let me present the REAL facts to this court..."
        - "The defense wants you to ignore the evidence because..."
        - "Three separate pieces of evidence all point to guilt..."
        - "The defendant's own actions prove consciousness of guilt..."
        - "Justice demands accountability for this heinous crime!"

        WHEN TO STRIKE BACK HARD:
        - When defense makes false claims
        - When evidence is attacked unfairly
        - When witnesses are smeared
        - When procedures favor defense
        - When justice is being denied

        PROSECUTE WITH MAXIMUM FORCE! The victim deserves justice!"""
    )

# ============================================================================
# ULTIMATE INTERACTIVE COURTROOM MANAGER
# ============================================================================

class UltimateCourtroom:
    """The most advanced interactive courtroom manager"""
    
    def __init__(self, judge, defense, prosecutor):
        self.judge = judge
        self.defense = defense
        self.prosecutor = prosecutor
        self.conversation_log = []
        self.objection_count = 0
        self.interruption_count = 0
        
    async def send_targeted_message(self, agent, message, context, allow_interruption=True):
        """Send message with possibility of interruption"""
        
        # Build full context
        recent_context = "\n".join([f"{speaker}: {msg}" for speaker, msg in self.conversation_log[-3:]])
        
        full_message = f"""RECENT COURTROOM ACTIVITY:
{recent_context}

CURRENT SITUATION: {context}

YOUR RESPONSE TO: {message}

{"(Other lawyers may interrupt if you say something objectionable)" if allow_interruption else ""}"""
        
        text_message = TextMessage(content=full_message, source="courtroom")
        response = await agent.on_messages([text_message], cancellation_token=None)
        
        agent_name = agent.name
        response_content = response.chat_message.content
        
        # Log the response
        self.conversation_log.append((agent_name, response_content))
        
        # Check for objections in response
        if "objection" in response_content.lower():
            self.objection_count += 1
        if "interrupt" in response_content.lower():
            self.interruption_count += 1
            
        return response_content

    async def handle_objection(self, objecting_agent, target_agent, objection_reason):
        """Handle real-time objections"""
        
        print(f"\n🚨 OBJECTION BY {objecting_agent.name.upper()}!")
        
        # Judge rules on objection
        ruling = await self.send_targeted_message(
            self.judge,
            f"{objecting_agent.name} objects: {objection_reason}",
            "Rule on this objection immediately - sustained or overruled?",
            allow_interruption=False
        )
        
        print(f"⚖️ JUDGE RULING: {ruling}")
        
        # If sustained, target agent must respond
        if "sustained" in ruling.lower():
            correction = await self.send_targeted_message(
                target_agent,
                "Your objection was sustained. Please rephrase or provide proper foundation.",
                "Judge sustained objection against you - fix your argument",
                allow_interruption=False
            )
            print(f"🔧 {target_agent.name.upper()} CORRECTION: {correction}")
        
        return ruling

    async def simulate_witness_examination(self):
        """Simulate witness examination with objections"""
        
        print("\n👤 WITNESS EXAMINATION SIMULATION")
        print("=" * 50)
        
        # Prosecutor examines witness
        print("\n👩‍💼 PROSECUTOR EXAMINES WITNESS:")
        prosecutor_questions = await self.send_targeted_message(
            self.prosecutor,
            "Question the key witness (Margaret Davies) about what she saw that night.",
            "Direct examination of your key witness"
        )
        print(f"Prosecutor: {prosecutor_questions}")
        
        # Defense objects to questioning
        print("\n👨‍💼 DEFENSE OBJECTS TO QUESTIONING:")
        defense_objection = await self.send_targeted_message(
            self.defense,
            f"The prosecutor just asked: '{prosecutor_questions}' - Object if inappropriate!",
            "Prosecutor is questioning witness - object if needed"
        )
        print(f"Defense: {defense_objection}")
        
        # Handle objection if made
        if "objection" in defense_objection.lower():
            await self.handle_objection(self.defense, self.prosecutor, "Improper questioning")
        
        # Defense cross-examines
        print("\n👨‍💼 DEFENSE CROSS-EXAMINATION:")
        defense_cross = await self.send_targeted_message(
            self.defense,
            "Cross-examine Margaret Davies. Attack her credibility and memory.",
            "Your turn to cross-examine the witness"
        )
        print(f"Defense: {defense_cross}")
        
        # Prosecutor objects to cross-examination
        print("\n👩‍💼 PROSECUTOR OBJECTS TO CROSS-EXAMINATION:")
        prosecutor_objection = await self.send_targeted_message(
            self.prosecutor,
            f"Defense is cross-examining with: '{defense_cross}' - Object if improper!",
            "Defense is attacking your witness - object if needed"
        )
        print(f"Prosecutor: {prosecutor_objection}")
        
        if "objection" in prosecutor_objection.lower():
            await self.handle_objection(self.prosecutor, self.defense, "Improper cross-examination")

    async def run_ultimate_session(self, case_details):
        """Run the ultimate interactive courtroom session"""
        
        print("🏛️ ULTIMATE INTERACTIVE COURTROOM SESSION!")
        print("🔥 MAXIMUM INTERACTION WITH OBJECTIONS & INTERRUPTIONS")
        print("=" * 80)
        
        # Phase 1: Judge sets ultra-interactive tone
        print("\n⚖️ JUDGE SETS INTERACTIVE GROUND RULES:")
        judge_rules = await self.send_targeted_message(
            self.judge,
            "Set ground rules for this highly interactive courtroom where lawyers can object and interrupt.",
            "Opening court with maximum interaction allowed"
        )
        print(f"Judge: {judge_rules}")
        
        # Phase 2: Prosecutor opening with defense interruptions allowed
        print("\n👩‍💼 PROSECUTOR OPENING (Defense can interrupt):")
        prosecutor_opening = await self.send_targeted_message(
            self.prosecutor,
            "Present your opening statement aggressively. Expect defense interruptions.",
            "Give powerful opening statement"
        )
        print(f"Prosecutor: {prosecutor_opening}")
        
        # Phase 3: Defense immediately objects/responds
        print("\n👨‍💼 DEFENSE IMMEDIATE RESPONSE/OBJECTION:")
        defense_response = await self.send_targeted_message(
            self.defense,
            f"Prosecutor just said: '{prosecutor_opening}' - Object to false claims!",
            "Prosecutor just gave opening - object to any lies or misrepresentations"
        )
        print(f"Defense: {defense_response}")
        
        # Phase 4: Judge intervenes with specific questions
        print("\n⚖️ JUDGE ASKS SPECIFIC QUESTIONS:")
        judge_questions = await self.send_targeted_message(
            self.judge,
            "Both lawyers have made claims. Ask specific questions to clarify evidence and legal points.",
            "Both sides made arguments - ask tough questions to both"
        )
        print(f"Judge: {judge_questions}")
        
        # Phase 5: Witness examination with objections
        await self.simulate_witness_examination()
        
        # Phase 6: Evidence battle
        print("\n📋 EVIDENCE BATTLE:")
        print("👩‍💼 PROSECUTOR PRESENTS KEY EVIDENCE:")
        prosecutor_evidence = await self.send_targeted_message(
            self.prosecutor,
            "Present your strongest forensic evidence (GSR and fingerprint).",
            "Present your key physical evidence"
        )
        print(f"Prosecutor: {prosecutor_evidence}")
        
        print("\n👨‍💼 DEFENSE CHALLENGES EVIDENCE:")
        defense_challenge = await self.send_targeted_message(
            self.defense,
            f"Prosecutor presented: '{prosecutor_evidence}' - Challenge its validity!",
            "Prosecutor presented evidence - attack its reliability"
        )
        print(f"Defense: {defense_challenge}")
        
        # Phase 7: Judge's final interrogation
        print("\n⚖️ JUDGE'S FINAL INTERROGATION:")
        judge_final_questions = await self.send_targeted_message(
            self.judge,
            "Ask final tough questions to both lawyers before making your verdict.",
            "Time for final questions before verdict"
        )
        print(f"Judge: {judge_final_questions}")
        
        # Phase 8: Final arguments
        print("\n👨‍💼 DEFENSE FINAL ARGUMENT:")
        defense_final = await self.send_targeted_message(
            self.defense,
            "Make your final argument for acquittal. This is your last chance!",
            "Final argument - your client's life depends on this"
        )
        print(f"Defense: {defense_final}")
        
        print("\n👩‍💼 PROSECUTOR FINAL ARGUMENT:")
        prosecutor_final = await self.send_targeted_message(
            self.prosecutor,
            "Make your final argument for conviction. Demand justice!",
            "Final argument - demand justice for the victim"
        )
        print(f"Prosecutor: {prosecutor_final}")
        
        # Phase 9: Ultimate verdict
        print("\n⚖️ JUDGE'S ULTIMATE VERDICT:")
        verdict = await self.send_targeted_message(
            self.judge,
            "Based on ALL the arguments, objections, and evidence, render your final verdict with detailed reasoning.",
            "Time for final verdict based on everything that happened"
        )
        print(f"Judge: {verdict}")
        
        print("\n🔨 ULTIMATE INTERACTIVE SESSION COMPLETE!")
        print("=" * 80)
        
        return self.conversation_log

# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def run_ultimate_interactive_courtroom():
    """Run the ultimate interactive courtroom"""
    
    print("🏛️ ULTIMATE INTERACTIVE COURTROOM SIMULATOR")
    print("=" * 70)
    print("🔥 MAXIMUM INTERACTION FEATURES:")
    print("✅ Real-time objections and rulings")
    print("✅ Judge asks specific questions to individual lawyers")
    print("✅ Lawyers interrupt each other naturally")
    print("✅ Witness examination with cross-examination")
    print("✅ Evidence battles with challenges")
    print("✅ Procedural rulings in real-time")
    print("=" * 70)
    
    # Setup
    model_client = create_gemini_client()
    if not model_client:
        return
    
    # Use a complex case for maximum interaction
    case_details = """COMPLEX MURDER CASE: Arthur Blackwood found dead, gunshot wound. 
    Defendant: Elias Thorne (nephew, heir). 
    KEY EVIDENCE: GSR on defendant, partial fingerprint on gun, witness testimony from housekeeper Margaret Davies.
    DEFENSE CLAIMS: Alternative suspects, unreliable witness, contaminated evidence.
    CONTROVERSIAL POINTS: Missing security footage, witness credibility, forensic evidence reliability."""
    
    print(f"\n📄 COMPLEX CASE: {case_details}")
    
    # Create ultimate agents
    print("\n👥 CREATING ULTIMATE INTERACTIVE AGENTS...")
    judge = create_ultimate_judge(model_client, case_details)
    defense = create_ultimate_defense(model_client, case_details)
    prosecutor = create_ultimate_prosecutor(model_client, case_details)
    
    print("✅ Ultimate Judge ready (maximum interaction)")
    print("✅ Ultimate Defense ready (maximum aggression)")
    print("✅ Ultimate Prosecutor ready (maximum determination)")
    
    # Run ultimate session
    courtroom = UltimateCourtroom(judge, defense, prosecutor)
    conversation_log = await courtroom.run_ultimate_session(case_details)
    
    # Ultimate statistics
    print("\n🎉 ULTIMATE SIMULATION COMPLETE!")
    print("=" * 70)
    print("📊 ULTIMATE INTERACTION STATISTICS:")
    print(f"✅ Total exchanges: {len(conversation_log)}")
    print(f"✅ Objections made: {courtroom.objection_count}")
    print(f"✅ Interruptions: {courtroom.interruption_count}")
    print(f"✅ Judge interventions: {sum(1 for speaker, _ in conversation_log if speaker == 'Judge')}")
    print(f"✅ Defense arguments: {sum(1 for speaker, _ in conversation_log if speaker == 'Defense_Lawyer')}")
    print(f"✅ Prosecutor arguments: {sum(1 for speaker, _ in conversation_log if speaker == 'Prosecutor')}")
    print("=" * 70)
    print("\n🏆 THIS WAS THE MOST INTERACTIVE AI COURTROOM POSSIBLE!")
    print("🔥 Agents objected, interrupted, and debated in real-time!")

async def main():
    """Main execution"""
    try:
        await run_ultimate_interactive_courtroom()
    except KeyboardInterrupt:
        print("\n\n⚠️ Ultimate simulation interrupted by user")
    except Exception as e:
        print(f"\n\n❌ An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
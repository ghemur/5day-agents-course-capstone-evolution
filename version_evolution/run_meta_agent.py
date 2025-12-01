"""
Script to run the Meta-Agent System for improving the Research Proposal Agentic System.

This meta-agent will:
1. Analyze the current research_proposal_v1 system
2. Propose improvements for quality and efficiency
3. Generate an improved research_proposal_v2 system
4. Evaluate the improvements
"""

import asyncio
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# Import the meta-agent
from agents.meta_agent import meta_agent, V1_PATH, V2_PATH

# Load environment variables
load_dotenv()

async def run_meta_agent_system():
    """
    Run the complete meta-agent system to improve the research proposal system.
    """
    # Initialize session service
    session_service = InMemorySessionService()
    app_name = "MetaAgentSystem"
    user_id = "system_architect"
    session_id = "meta_evolution_session"
    
    # Create runner
    runner = Runner(
        agent=meta_agent,
        app_name=app_name,
        session_service=session_service,
    )
    
    # Create a session
    session = await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id,
    )
    
    print("=" * 80)
    print("🤖 Meta-Agent System for Research Proposal System Evolution")
    print("=" * 80)
    print("\nThis meta-agent will:")
    print("1. 📊 Analyze the current research_proposal_v1 system")
    print("2. 💡 Propose improvements for quality and efficiency")
    print("3. 🏗️  Generate an improved research_proposal_v2 system")
    print("4. ✅ Evaluate the improvements")
    print("\n" + "=" * 80)
    print(f"\n📁 V1 Path: {V1_PATH}")
    print(f"📁 V2 Path: {V2_PATH}")
    print("=" * 80 + "\n")
    
    # User query
    user_query = """Analyze the research_proposal_v1 system and generate an improved 
    research_proposal_v2 system that:
    - Produces better quality research proposals (better alignment with goals, more effective evaluation)
    - Is more efficient (faster execution, lower costs, fewer unnecessary agent calls)
    - Maintains the same goals: proposing topics for high school science competitions that are
      accessible, of interest to society/research community, and meet competition criteria."""
    
    print(f"📝 Task:\n{user_query}\n")
    print("=" * 80)
    print("🚀 Starting meta-agent workflow...\n")
    
    # Convert query to Content format
    user_content = types.Content(
        role="user",
        parts=[types.Part(text=user_query)]
    )
    
    # Run the meta-agent
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session.id,
        new_message=user_content,
    ):
        # Process events if needed
        pass
    
    # Get the final session to access state
    final_session = await session_service.get_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id,
    )
    
    # Display results
    print("\n" + "=" * 80)
    print("✅ Meta-Agent Workflow Complete!")
    print("=" * 80)
    
    # Extract and display key outputs from session state
    state = final_session.state
    
    print("\n📊 Meta-Agent Outputs:\n")
    
    if "system_analysis" in state:
        print("1️⃣  SYSTEM ANALYSIS:")
        print("-" * 80)
        analysis = state["system_analysis"]
        # Truncate if too long
        if len(analysis) > 2000:
            print(analysis[:2000] + "\n... (truncated)")
        else:
            print(analysis)
        print()
    
    if "improvement_proposal" in state:
        print("2️⃣  IMPROVEMENT PROPOSAL:")
        print("-" * 80)
        proposal = state["improvement_proposal"]
        if len(proposal) > 2000:
            print(proposal[:2000] + "\n... (truncated)")
        else:
            print(proposal)
        print()
    
    if "generation_report" in state:
        print("3️⃣  GENERATION REPORT:")
        print("-" * 80)
        report = state["generation_report"]
        if len(report) > 2000:
            print(report[:2000] + "\n... (truncated)")
        else:
            print(report)
        print()
    
    if "evaluation_report" in state:
        print("4️⃣  EVALUATION REPORT:")
        print("-" * 80)
        eval_report = state["evaluation_report"]
        if len(eval_report) > 2000:
            print(eval_report[:2000] + "\n... (truncated)")
        else:
            print(eval_report)
        print()
    
    # Check if v2 was created
    if V2_PATH.exists():
        print("=" * 80)
        print("✨ research_proposal_v2 has been generated!")
        print(f"📁 Location: {V2_PATH}")
        print("=" * 80)
        
        # List generated files
        print("\n📄 Generated files:")
        for file_path in V2_PATH.rglob("*.py"):
            if file_path.is_file():
                print(f"  - {file_path.relative_to(V2_PATH.parent)}")
        for file_path in V2_PATH.rglob("*.md"):
            if file_path.is_file():
                print(f"  - {file_path.relative_to(V2_PATH.parent)}")
        for file_path in V2_PATH.rglob("*.txt"):
            if file_path.is_file():
                print(f"  - {file_path.relative_to(V2_PATH.parent)}")
    else:
        print("⚠️  Note: V2 directory was not created. Check the generation report for details.")
    
    print("\n" + "=" * 80)
    print("✨ Meta-Agent Process Complete!")
    print("=" * 80)
    
    return final_session


if __name__ == "__main__":
    # Check for API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Warning: GOOGLE_API_KEY not found in environment variables.")
        print("Please set it in your .env file or environment.")
        print("Example: export GOOGLE_API_KEY='your-api-key-here'")
        sys.exit(1)
    
    # Check if v1 exists
    if not V1_PATH.exists():
        print(f"❌ Error: V1 system not found at {V1_PATH}")
        print("Please ensure research_proposal_v1 exists.")
        sys.exit(1)
    
    # Run the async function
    asyncio.run(run_meta_agent_system())


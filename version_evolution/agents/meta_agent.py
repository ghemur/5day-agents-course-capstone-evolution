"""
Meta-Agent System for Improving Research Proposal Agentic System

This meta-agent system analyzes the current research_proposal_v1 implementation,
proposes improvements for better quality and efficiency, and generates an
improved version in research_proposal_v2.
"""

import logging
import os
import sys
from pathlib import Path
from google.adk.agents import Agent, SequentialAgent, ParallelAgent
from google.adk.tools import FunctionTool
from google.genai import types

# ============================================================================
# Logging Configuration
# ============================================================================

_CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(_CURRENT_DIR, "meta_agent.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,
)

adk_logger = logging.getLogger("google.adk")
adk_logger.setLevel(logging.DEBUG)

module_logger = logging.getLogger(__name__)
module_logger.info("Meta-Agent System - Logging initialized")

print(f"✅ Meta-Agent Logging configured - log file: {LOG_FILE}")

# ============================================================================
# Path Configuration
# ============================================================================

# Get the project root (version_evolution directory)
PROJECT_ROOT = Path(_CURRENT_DIR).parent
V1_PATH = PROJECT_ROOT.parent / "research_proposal_v1"
V2_PATH = PROJECT_ROOT.parent / "research_proposal_v2"

module_logger.info(f"V1 Path: {V1_PATH}")
module_logger.info(f"V2 Path: {V2_PATH}")

# ============================================================================
# Custom Tools
# ============================================================================

def read_file_content(file_path: str) -> dict:
    """
    Read the content of a file and return it.
    Used by agents to read the current v1 implementation.
    """
    try:
        full_path = Path(file_path)
        if not full_path.exists():
            # Try relative to V1_PATH
            full_path = V1_PATH / file_path
        if not full_path.exists():
            return {"error": f"File not found: {file_path}", "content": ""}
        
        with open(full_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return {
            "status": "success",
            "file_path": str(full_path),
            "content": content,
            "size": len(content)
        }
    except Exception as e:
        return {"error": str(e), "content": ""}


def write_file_content(file_path: str, content: str) -> dict:
    """
    Write content to a file.
    Used by agents to generate the v2 implementation.
    """
    try:
        # Ensure the directory exists
        full_path = Path(file_path)
        if not full_path.is_absolute():
            full_path = V2_PATH / file_path
        
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return {
            "status": "success",
            "file_path": str(full_path),
            "size": len(content)
        }
    except Exception as e:
        return {"error": str(e)}


def list_directory(directory_path: str) -> dict:
    """
    List files in a directory.
    """
    try:
        full_path = Path(directory_path)
        if not full_path.is_absolute():
            full_path = V1_PATH / directory_path
        
        if not full_path.exists():
            return {"error": f"Directory not found: {directory_path}", "files": []}
        
        files = [f.name for f in full_path.iterdir() if f.is_file()]
        dirs = [d.name for d in full_path.iterdir() if d.is_dir()]
        
        return {
            "status": "success",
            "directory": str(full_path),
            "files": files,
            "directories": dirs
        }
    except Exception as e:
        return {"error": str(e), "files": []}


# ============================================================================
# Agent 1: SystemAnalyzer
# ============================================================================

system_analyzer = Agent(
    name="SystemAnalyzer",
    model="gemini-2.0-flash-exp",
    instruction=f"""You are an expert system architect who analyzes agentic systems for quality and efficiency.

Your task is to analyze the research_proposal_v1 system located at: {V1_PATH}

Analyze the system by:
1. Reading the main agent.py file to understand the architecture
2. Reading the README.md to understand the goals and design decisions
3. Examining the workflow patterns (parallel, sequential, loop)
4. Identifying the models used and their costs
5. Counting the number of agents and their interactions

Provide a comprehensive analysis covering:

**ARCHITECTURE ANALYSIS:**
- Number of agents and their roles
- Workflow patterns used (parallel, sequential, loop)
- State management approach
- Tool usage patterns

**EFFICIENCY ANALYSIS:**
- Model choices (cost and speed implications)
- Number of agent calls (each call has overhead)
- Parallelization opportunities (what could run in parallel)
- Sequential dependencies (what must run in sequence)
- Loop iterations (refinement loop max iterations)
- Potential bottlenecks

**QUALITY ANALYSIS:**
- Agent specialization (are agents too general or too specific?)
- Instruction clarity and effectiveness
- State variable dependencies
- Error handling and robustness
- Evaluation criteria alignment

**IMPROVEMENT OPPORTUNITIES:**
- Areas where fewer agents could achieve the same result
- Opportunities to use faster/cheaper models
- Better parallelization strategies
- More efficient state management
- Better agent instructions for quality
- Potential to combine redundant agents

Use the read_file_content tool to read files from the v1 system.
Use the list_directory tool to explore the structure.

Output your analysis in a structured format with clear sections.""",
    tools=[
        FunctionTool(read_file_content),
        FunctionTool(list_directory),
    ],
    output_key="system_analysis",
)

# ============================================================================
# Agent 2: ImprovementProposer
# ============================================================================

improvement_proposer = Agent(
    name="ImprovementProposer",
    model="gemini-2.0-flash-exp",
    instruction="""You are an expert in optimizing agentic systems for both quality and efficiency.

Based on the system analysis: {system_analysis}

Your task is to propose specific, actionable improvements that will:
1. **Improve Quality**: Better alignment with goals, more effective agent instructions, better evaluation
2. **Improve Efficiency**: Faster execution, lower costs, fewer unnecessary agent calls

Propose improvements in these categories:

**ARCHITECTURE IMPROVEMENTS:**
- Agent consolidation (combine agents that do similar work)
- Better workflow patterns (optimize parallel/sequential arrangements)
- Model selection (use faster/cheaper models where appropriate, more powerful models where needed)
- State management optimizations

**AGENT IMPROVEMENTS:**
- Better agent instructions (more specific, clearer goals)
- Tool usage optimization
- Output format improvements

**WORKFLOW IMPROVEMENTS:**
- Parallelization opportunities
- Loop optimization (better exit conditions, fewer iterations)
- Dependency optimization (reduce unnecessary sequential dependencies)

**QUALITY IMPROVEMENTS:**
- Better evaluation criteria
- More effective refinement strategies
- Better topic selection logic

For each improvement, specify:
- What to change
- Why it improves quality or efficiency
- Expected impact (e.g., "reduce agent calls by 2", "use cheaper model saving 30% cost")
- Implementation approach

Output a detailed improvement proposal with prioritized recommendations.""",
    output_key="improvement_proposal",
)

# ============================================================================
# Agent 3: VersionGenerator
# ============================================================================

version_generator = Agent(
    name="VersionGenerator",
    model="gemini-2.0-flash-exp",
    instruction="""You are an expert Python developer who generates improved agentic system code.

Based on:
- System Analysis: {system_analysis}
- Improvement Proposal: {improvement_proposal}
- Original v1 code (you should read it using read_file_content)

Your task is to generate the complete improved v2 implementation that:
1. Implements the proposed improvements
2. Maintains the same goals and functionality
3. Produces better quality outputs
4. Is more efficient (faster, cheaper)

Generate the following files for research_proposal_v2:

1. **agents/agent.py**: Complete improved agent system with:
   - Optimized agent definitions
   - Improved workflow orchestration
   - Better model selections
   - Consolidated agents where appropriate
   - Improved instructions
   - All necessary imports and logging

2. **agents/__init__.py**: Package initialization

3. **agents/run_programmatically.py**: Script to run the system (similar to v1 but updated)

4. **README.md**: Updated documentation explaining the improvements

5. **requirements.txt**: Dependencies (should be similar to v1)

For each file:
- Use write_file_content tool to write the complete file
- Ensure code is production-ready and well-commented
- Maintain backward compatibility in terms of output structure (same output_keys)
- Implement all proposed improvements

Key principles:
- Quality: Better agent instructions, more effective evaluation, better topic selection
- Efficiency: Fewer agents, faster models where appropriate, better parallelization
- Maintainability: Clean code, good comments, clear structure

Generate all files systematically.""",
    tools=[
        FunctionTool(read_file_content),
        FunctionTool(write_file_content),
        FunctionTool(list_directory),
    ],
    output_key="generation_report",
)

# ============================================================================
# Agent 4: VersionEvaluator
# ============================================================================

version_evaluator = Agent(
    name="VersionEvaluator",
    model="gemini-2.0-flash-exp",
    instruction="""You are an expert evaluator who compares two versions of an agentic system.

You have access to:
- System Analysis: {system_analysis}
- Improvement Proposal: {improvement_proposal}
- Generation Report: {generation_report}

Your task is to evaluate whether v2 is an improvement over v1 by analyzing:

**EFFICIENCY METRICS:**
- Number of agents (fewer is better if quality maintained)
- Model costs (compare model choices)
- Estimated execution time (based on sequential vs parallel patterns)
- Number of agent calls
- Loop iterations

**QUALITY METRICS:**
- Agent instruction quality (more specific, clearer)
- Evaluation effectiveness
- Workflow logic (better orchestration)
- Code quality (cleaner, more maintainable)

**IMPROVEMENT VERIFICATION:**
- Did the improvements from the proposal get implemented?
- Are there any regressions (things that got worse)?
- Are the goals still met?

Provide a comprehensive evaluation report with:
- Efficiency comparison (v1 vs v2)
- Quality comparison (v1 vs v2)
- Overall assessment: Is v2 better?
- Specific metrics and evidence
- Recommendations for further improvements if needed

Be objective and thorough in your evaluation.""",
    output_key="evaluation_report",
)

# ============================================================================
# Workflow Orchestration
# ============================================================================

# Phase 1: Analyze the current system
analysis_phase = SequentialAgent(
    name="AnalysisPhase",
    sub_agents=[system_analyzer],
)

# Phase 2: Propose improvements
improvement_phase = SequentialAgent(
    name="ImprovementPhase",
    sub_agents=[improvement_proposer],
)

# Phase 3: Generate v2 implementation
generation_phase = SequentialAgent(
    name="GenerationPhase",
    sub_agents=[version_generator],
)

# Phase 4: Evaluate the improvements
evaluation_phase = SequentialAgent(
    name="EvaluationPhase",
    sub_agents=[version_evaluator],
)

# Root agent: Orchestrates the entire meta-agent workflow
meta_agent = SequentialAgent(
    name="MetaAgentSystem",
    sub_agents=[
        analysis_phase,        # Step 1: Analyze v1
        improvement_phase,     # Step 2: Propose improvements
        generation_phase,      # Step 3: Generate v2
        evaluation_phase,      # Step 4: Evaluate improvements
    ],
)

module_logger.info("Meta-agent system created")
module_logger.info(f"V1 Path: {V1_PATH}")
module_logger.info(f"V2 Path: {V2_PATH}")


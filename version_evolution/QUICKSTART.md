# Quick Start Guide

## What This Meta-Agent Does

This meta-agent system automatically improves the `research_proposal_v1` system by:
1. Analyzing its architecture, efficiency, and quality
2. Proposing specific improvements
3. Generating an improved `research_proposal_v2` implementation
4. Evaluating the improvements

## Quick Run

```bash
# 1. Navigate to the version_evolution directory
cd version_evolution

# 2. Install dependencies (if not already installed)
pip install -r requirements.txt

# 3. Set your API key (if not already set)
export GOOGLE_API_KEY='your-api-key-here'
# OR create a .env file with: GOOGLE_API_KEY=your-api-key-here

# 4. Run the meta-agent
python run_meta_agent.py
```

## What Happens

The meta-agent will:
- Read and analyze `research_proposal_v1/agents/agent.py`
- Analyze the architecture, efficiency, and quality
- Propose improvements (fewer agents, better models, better orchestration)
- Generate `research_proposal_v2` with all improvements implemented
- Evaluate whether v2 is better than v1

## Output

After running, you'll find:
- **Analysis report**: Detailed analysis of v1
- **Improvement proposal**: Specific improvements suggested
- **Generation report**: What was generated
- **Evaluation report**: Comparison of v1 vs v2
- **research_proposal_v2/**: Complete improved system

## Expected Improvements

The meta-agent typically proposes:
- **Fewer agents**: Consolidating similar agents
- **Better models**: Using faster/cheaper models where appropriate
- **Better parallelization**: Running more things in parallel
- **Improved instructions**: More specific and effective agent instructions
- **Better evaluation**: More effective proposal evaluation

## Next Steps

After v2 is generated:
1. Review the generated code in `research_proposal_v2/`
2. Test it: `cd research_proposal_v2/agents && python run_programmatically.py`
3. Compare results with v1
4. Run the meta-agent again to create v3 (if desired)

## Troubleshooting

- **"V1 not found"**: Make sure `research_proposal_v1` exists in the parent directory
- **"API key error"**: Set `GOOGLE_API_KEY` in environment or `.env` file
- **"Import errors"**: Run `pip install -r requirements.txt`


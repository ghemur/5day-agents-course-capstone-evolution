# Meta-Agent System for Research Proposal System Evolution

This meta-agent system automatically analyzes, improves, and generates new versions of the research proposal agentic system. It creates an improved `research_proposal_v2` based on analysis of `research_proposal_v1`.

## 🎯 Purpose

The meta-agent system:
1. **Analyzes** the current `research_proposal_v1` architecture
2. **Proposes** improvements for better quality and efficiency
3. **Generates** an improved `research_proposal_v2` implementation
4. **Evaluates** the improvements to verify they're beneficial

## 🏗️ Architecture

The meta-agent consists of 4 specialized agents:

1. **SystemAnalyzer**: Analyzes the v1 system architecture, efficiency, and quality
2. **ImprovementProposer**: Proposes specific improvements for quality and efficiency
3. **VersionGenerator**: Generates the complete v2 implementation code
4. **VersionEvaluator**: Evaluates whether v2 is an improvement over v1

### Workflow

```
┌─────────────────────────────────────────────────────────────┐
│              Meta-Agent System                              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────┐
        │  Analysis Phase                   │
        │  └─ SystemAnalyzer                │
        └───────────────────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────┐
        │  Improvement Phase                │
        │  └─ ImprovementProposer           │
        └───────────────────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────┐
        │  Generation Phase                 │
        │  └─ VersionGenerator              │
        └───────────────────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────┐
        │  Evaluation Phase                 │
        │  └─ VersionEvaluator              │
        └───────────────────────────────────┘
```

## 📋 Prerequisites

1. **Python 3.8+**
2. **Google API Key** - You need a Google API key with access to Gemini models
3. **research_proposal_v1** - The v1 system must exist in the parent directory
4. **Required packages** (install via `pip install -r requirements.txt`)

## 🚀 Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up your API key:**
   
   Create a `.env` file in this directory:
   ```bash
   echo "GOOGLE_API_KEY=your-api-key-here" > .env
   ```
   
   Or set it as an environment variable:
   ```bash
   export GOOGLE_API_KEY='your-api-key-here'
   ```

3. **Ensure v1 exists:**
   The system expects `research_proposal_v1` to exist in the parent directory:
   ```
   Capstone-Project/
   ├── research_proposal_v1/    (must exist)
   └── version_evolution/       (this directory)
   ```

## 💻 Usage

Run the meta-agent system:

```bash
# From the version_evolution directory
python run_meta_agent.py
```

This will:
1. Analyze the current `research_proposal_v1` system
2. Propose improvements
3. Generate `research_proposal_v2` with improvements
4. Evaluate the improvements

The generated `research_proposal_v2` will be created in the parent directory alongside `research_proposal_v1`.

## 📁 File Structure

```
version_evolution/
├── agents/
│   ├── __init__.py             # Package initialization
│   └── meta_agent.py           # Meta-agent definitions and workflow
├── run_meta_agent.py           # Script to run the meta-agent
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔧 Agent Details

### SystemAnalyzer
- **Role**: System architect and analyst
- **Tools**: `read_file_content`, `list_directory`
- **Output**: Comprehensive analysis of v1 architecture, efficiency, and quality
- **Model**: `gemini-2.0-flash-exp` (powerful for analysis)

### ImprovementProposer
- **Role**: Optimization strategist
- **Input**: System analysis
- **Output**: Prioritized improvement proposals
- **Model**: `gemini-2.0-flash-exp`

### VersionGenerator
- **Role**: Code generator
- **Tools**: `read_file_content`, `write_file_content`, `list_directory`
- **Input**: System analysis + Improvement proposal
- **Output**: Complete v2 implementation (agent.py, README.md, etc.)
- **Model**: `gemini-2.0-flash-exp`

### VersionEvaluator
- **Role**: Quality assurance evaluator
- **Input**: All previous outputs
- **Output**: Evaluation report comparing v1 vs v2
- **Model**: `gemini-2.0-flash-exp`

## 🎯 Improvement Goals

The meta-agent focuses on two main improvement areas:

### Quality Improvements
- Better alignment with system goals
- More effective agent instructions
- Better evaluation criteria
- Improved topic selection logic
- More robust error handling

### Efficiency Improvements
- Fewer agent calls (consolidate where possible)
- Faster/cheaper models where appropriate
- Better parallelization
- Optimized loop iterations
- Reduced sequential dependencies

## 📊 Output

The meta-agent produces:

1. **System Analysis**: Detailed analysis of v1 architecture
2. **Improvement Proposal**: Prioritized list of improvements
3. **Generation Report**: Summary of what was generated
4. **Evaluation Report**: Comparison of v1 vs v2

The `research_proposal_v2` directory will contain:
- `agents/agent.py` - Improved agent system
- `agents/__init__.py` - Package initialization
- `agents/run_programmatically.py` - Run script
- `README.md` - Documentation
- `requirements.txt` - Dependencies

## 🔍 Custom Tools

The meta-agent uses custom tools:

- **read_file_content**: Reads files from v1 system
- **write_file_content**: Writes files to v2 system
- **list_directory**: Lists directory contents

These tools allow agents to read the current implementation and generate the improved version.

## ⚙️ Configuration

You can customize:
- **Model**: Change model in agent definitions (currently `gemini-2.0-flash-exp`)
- **Paths**: Modify `V1_PATH` and `V2_PATH` in `meta_agent.py`
- **Agent instructions**: Modify instructions for different analysis focuses

## 🐛 Troubleshooting

1. **API Key Error**: Make sure `GOOGLE_API_KEY` is set in `.env` or environment
2. **V1 Not Found**: Ensure `research_proposal_v1` exists in the parent directory
3. **Import Errors**: Install dependencies: `pip install -r requirements.txt`
4. **Permission Errors**: Ensure write permissions for creating v2 directory

## 📚 Related Projects

- **research_proposal_v1**: The original system being improved
- **research_proposal_v2**: The improved system (generated by this meta-agent)

## 🎓 Key Features

- **Automated Analysis**: Automatically analyzes existing system architecture
- **Intelligent Proposals**: Proposes specific, actionable improvements
- **Code Generation**: Generates complete improved implementation
- **Quality Assurance**: Evaluates improvements before finalizing
- **Self-Evolving**: Can be run multiple times to create v3, v4, etc.

## 📄 License

This project is part of the 5-day intensive course on agentic systems.


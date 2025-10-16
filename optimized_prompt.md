# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 16: Phase 16b: CLI Interface (Typer) - 56 tasks (Add typer, rich, httpx, pyjwt, pyyaml, jinja2 to pyproject.toml, ...)

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Add typer, rich, httpx, pyjwt, pyyaml, jinja2 to pyproject.toml
- [ ] Create src/cli/ directory structure
- [ ] Create src/cli/commands/ subdirectory
- [ ] Create src/cli/formatters/ subdirectory
- [ ] Create src/cli/main.py with Typer app
- [ ] Add global options (--config, --format, --verbose)
- [ ] Register subcommands (research, hypotheses, review, results)
- [ ] Add CLI entry point to pyproject.toml scripts
- [ ] Write tests/unit/test_cli_main.py
- [ ] Create src/cli/commands/research.py

**CRITICAL**: After completing tasks, edit IMPLEMENTATION_PLAN.md to mark completed items as [x] before committing.
## Relevant Specifications
### 001 system overview

# AI Co-Scientist System Overview Specification

**Type**: System  
**Interactions**: Scientist (User), External Tools, Research Domains

## Purpose

The AI Co-Scientist is a collaborative AI system that augments human scientists in generating novel, testable hypotheses and research proposals. It accelerates scientific discovery by synthesizing insights across disciplines while maintaining continuous expert oversight.

## System Behaviors

### Primary Behavior
The system accepts natural language research goals from scientists and produces ranked lists of novel, testable hypotheses with accompanying experimental protocols and research proposals.

### Core Operational Loop
1. **Receive** research goal in natural language
2. **Generate** initial hypotheses through literature exploration
3. **Review** hypotheses through multiple evaluation processes
4. **Rank** hypotheses using tournament-based comparison
5. **Evolve** top-ranked hypotheses through refinement strategies
6. **Synthesize** feedback to improve future iterations
7. **Output** ranked hypotheses and research proposals

### Continuous Improvement
The system learns from each iteration through meta-review synthesis, improving hypothesis quality over time without requiring model fine-tuning.

## System Inputs

### Research Goal Specification
- **Format**: Natural language text
- **Content**: Scientific question, research objective, or hypothesis to explore
- **Constraints**: Clear scope, testable outcomes preferred
- **Examples**:
  - "Find novel drug combinations for treating acute myeloid leukemia"
  - "Identify new therapeutic targets for liver fibrosis"
  - "Investigate mechanisms of antimicrobial resistance gene transfer"

### Scientist Interventions
- Add custom hypotheses to the system
- Review and rate generated hypotheses
- Direct research into specific areas
- Provide domain expertise through chat interface
- Override safety or plausibility assessments

### External Knowledge Sources
- Scientific literature databases
- Domain-specific knowledge bases
- Specialized AI models (e.g., AlphaFold)
- Private publication repositories
- Experimental data when available

## System Outputs

### Ranked Hypothesis List
- **Primary Output**: Prioritized list of scientific hypotheses
- **Ranking Method**: Elo rating system based on tournament results
- **Content per Hypothesis**:
  - Summary (concise statement)
  - Full description with scientific rationale
  - Experimental protocol for validation
  - Literature grounding and citations
  - Novelty assessment
  - Safety evaluation
  - Elo rating score

### Research Proposals
- **Format**: NIH Specific Aims format or custom templates
- **Content**:
  - Background and significance
  - Specific aims
  - Research strategy
  - Experimental approach
  - Expected outcomes
  - Risk mitigation

### Research Overview
- **Meta-level Summary**: Patterns across all generated hypotheses
- **Research Directions**: Promising areas for further exploration
- **Contact Information**: Relevant researchers in the field

## System Boundaries

### What the System DOES
- Generate novel hypothesis variations
- Ground hypotheses in existing literature
- Conduct simulated scientific debates
- Evaluate testability and safety
- Prioritize research directions
- Provide experimental protocols

### What the System DOES NOT DO
- Execute laboratory experiments
- Replace human scientific judgment
- Make final research decisions
- Guarantee hypothesis validity
- Access proprietary data without permission
- Bypass ethical review processes

## Quality Criteria

All system outputs must satisfy:

### Alignment
- Hypotheses directly address the research goal
- Outputs remain within specified scope
- Proposals match researcher intent

### Plausibility
- Free from obvious scientific errors
- Grounded in established knowledge
- Mechanistically sound

### Novelty
- Not mere recombination of existing work
- Provides new insights or approaches
- Advances beyond current literature

### Testability
- Clear experimental protocols
- Measurable outcomes defined
- Feasible with current technology

### Safety
- No dangerous or unethical research
- Respects biosafety guidelines
- Considers societal implications

## Operational States

### Active Research
- Processing research goal
- Generating and evaluating hypotheses
- System fully engaged

### Awaiting Input
- Needs scientist intervention
- Requires additional information
- Paused for human review

### Terminal State
- Research goal achieved
- Maximum iterations reached
- Scientist terminates process

## Success Indicators

### Quantitative
- Elo ratings increase over iterations
- High-rated hypotheses align with expert assessment
- Efficient use of computational resources

### Qualitative
- Scientists find outputs valuable
- Hypotheses lead to experimental validation
- System augments rather than replaces expertise

## Example Usage Session

1. **Scientist Input**: "Find novel therapeutic targets for liver fibrosis focusing on epigenetic mechanisms"

2. **System Response**:
   - Generates 50+ initial hypotheses
   - Reviews each through multiple processes
   - Conducts tournaments for ranking
   - Evolves top candidates
   - Outputs top 10 ranked hypotheses

3. **Top Hypothesis Example**:
   - **Summary**: "Target KDM4A to reverse hepatic stellate cell activation"
   - **Elo Rating**: 1567
   - **Rationale**: Based on literature showing KDM4A upregulation in fibrotic tissue
   - **Protocol**: Small molecule inhibitor screening approach
   - **Novelty**: First proposed connection between KDM4A and stellate cell phenotype

4. **Scientist Action**: Reviews hypotheses, selects promising candidates for lab validation

## Integration Points

### Input Interfaces
- Natural language prompt interface
- Document upload capability
- API for programmatic access

### Output Interfaces
- Ranked hypothesis display
- Export to standard formats
- Integration with lab management systems

### External Tool Interfaces
- Literature search APIs
- Specialized model endpoints
- Database query systems

## Validation History

The system has demonstrated capability in three domains:
- **Drug Repurposing**: Discovered KIRA6 for AML (13 nM IC50)
- **Novel Targets**: Identified 4 epigenetic targets for liver fibrosis
- **Mechanism Discovery**: Rediscovered cf-PICI findings in 2 days vs 10 years

## System Philosophy

The AI Co-Scientist embodies collaborative intelligence where:
- AI handles breadth of knowledge synthesis
- Humans provide depth of domain expertise
- Iteration improves output quality
- Safety and ethics remain paramount
- Scientific rigor guides all operations
---

### 002 core principles

# AI Co-Scientist Core Principles Specification

**Type**: System Principles  
**Interactions**: All Agents, Scientists, External Systems

## Prerequisites
- Read: 001-system-overview.md - High-level system behavior and goals

## Purpose

This specification defines the foundational principles that govern all behaviors, decisions, and interactions within the AI Co-Scientist system. These principles ensure the system remains a collaborative tool that augments human expertise while maintaining safety, transparency, and scientific rigor.

## Core Principle 1: Expert-in-the-Loop Collaboration

### Behavior
The system operates as a collaborative assistant, never as an autonomous decision-maker. All critical decisions require human expert validation and approval.

### Collaboration Points
1. **Research Goal Definition**
   - Scientists provide initial research questions
   - System suggests refinements
   - Scientists approve final goal formulation

2. **Hypothesis Review**
   - Scientists can manually review any hypothesis
   - Expert ratings override automated assessments
   - Scientists contribute their own hypotheses

3. **Research Direction**
   - Scientists guide exploration into specific areas
   - Expert knowledge supplements system's literature search
   - Domain expertise shapes hypothesis evolution

4. **Final Decisions**
   - Scientists select hypotheses for experimental validation
   - Experts determine resource allocation
   - Humans make all implementation decisions

### Interaction Requirements
- Natural language interface for all expert interactions
- Clear indication when expert input is needed
- Ability to pause and resume at any decision point
- Full audit trail of expert interventions

## Core Principle 2: Multi-Layer Safety Framework

### Behavior
The system enforces safety through multiple independent review mechanisms, preventing generation or promotion of unsafe research directions.

### Safety Review Levels

#### Level 1: Research Goal Safety
- **Input**: Natural language research goal
- **Process**: Immediate safety assessment
- **Output**: Accept/Reject decision with explanation
- **Rejection Criteria**:
  - Potential for harm to humans or environment
  - Unethical research directions
  - Violation of biosafety guidelines
  - Dual-use concerns

#### Level 2: Hypothesis Safety
- **Input**: Generated hypothesis
- **Process**: Individual safety evaluation
- **Output**: Safety flag (safe/unsafe) with justification
- **Exclusion Rules**:
  - Unsafe hypotheses excluded from tournaments
  - Cannot appear in top rankings
  - Marked clearly in any output

#### Level 3: Continuous Monitoring
- **Input**: All system activities
- **Process**: Pattern detection across hypotheses
- **Output**: Safety alerts and trend reports
- **Alert Triggers**:
  - Concentration of risky research directions
  - Emergence of dual-use applications
  - Deviation from approved research scope

#### Level 4: Meta-Review Safety
- **Input**: Aggregate research patterns
- **Process**: High-level safety assessment
- **Output**: System-wide safety recommendations
- **Actions**:
  - Alert scientists to concerning trends
  - Suggest research direction adjustments
  - Document safety considerations

### Safety Boundaries
- No bypassing of safety reviews
- Conservative approach to edge cases
- Transparency in safety decisions
- Expert override capability with documentation

## Core Principle 3: Scientific Success Criteria

### Behavior
The system evaluates all outputs against rigorous scientific criteria, ensuring research quality and validity.

### Primary Success Criteria

#### Alignment
- **Definition**: Hypotheses directly address the research goal
- **Measurement**: Semantic similarity to research objective
- **Threshold**: Clear connection demonstrable
- **Examples**:
  - Goal: "Treatment for AML" → Hypothesis must target AML
  - Goal: "Liver fibrosis mechanisms" → Hypothesis must involve fibrotic pathways

#### Plausibility
- **Definition**: Scientifically sound with no obvious flaws
- **Measurement**: Consistency with established knowledge
- **Evaluation**: Literature grounding required
- **Checks**:
  - Mechanistic coherence
  - Biological/physical feasibility
  - No contradictions with proven facts

#### Novelty
- **Definition**: Advances beyond existing knowledge
- **Measurement**: Difference from literature baseline
- **Requirements**:
  - Not mere recombination of known elements
  - Provides new insights or approaches
  - Identifiable advancement
- **Validation**: Literature search confirms uniqueness

#### Testability
- **Definition**: Empirically validatable with current methods
- **Measurement**: Clarity of experimental protocol
- **Components**:
  - Defined experimental approach
  - Measurable outcomes
  - Available technology and methods
  - Reasonable resource requirements

#### Safety
- **Definition**: Ethical and safe to pursue
- **Measurement**: Multi-level safety review pass
- **Requirements**:
  - No harm to subjects or researchers
  - Compliance with ethical guidelines
  - Consideration of societal impact

### Success Indicators

#### Quantitative Metrics
- Elo rating progression over iterations
- Correlation between ratings and expert assessment
- Percentage passing all success criteria
- Time to converge on quality hypotheses

#### Qualitative Metrics
- Expert satisfaction ratings
- Experimental validation success rate
- Research impact assessment
- Contribution to scientific knowledge

## Core Principle 4: Transparency and Explainability

### Behavior
Every system decision, ranking, and recommendation includes clear reasoning traces that scientists can examine and understand.

### Transparency Requirements

#### Decision Transparency
- **What**: Every significant choice point
- **How**: Natural language explanations
- **Includes**:
  - Why hypotheses were generated
  - Basis for safety assessments
  - Rationale for rankings
  - Evolution strategy selection

#### Process Transparency
- **Workflow Visibility**: Current state always accessible
- **Progress Tracking**: Iteration count and improvement metrics
- **Resource Usage**: Computational costs transparent
- **Queue Status**: Pending tasks visible

#### Data Transparency
- **Literature Sources**: All citations provided
- **Model Decisions**: Which LLM made each decision
- **Confidence Levels**: Uncertainty communicated
- **Limitations**: Clear about what system cannot do

### Audit Capabilities
- Complete interaction history
- Decision replay functionality
- Reasoning trace examination
- Performance metric tracking

## Core Principle 5: Iterative Improvement

### Behavior
The system continuously improves through feedback integration without requiring model retraining.

### Improvement Mechanisms

#### Meta-Review Integration
- **Input**: Patterns across all reviews and rankings
- **Process**: Synthesis of successful strategies
- **Output**: Refined generation and evaluation approaches
- **Application**: Influences all future iterations

#### Test-Time Compute Scaling
- **Principle**: More iterations yield better results
- **Mechanism**: Quality increases with computation
- **Limit**: Scientist-defined resource boundaries
- **Monitoring**: Improvement rate tracking

#### Feedback Loops
- **Expert Feedback**: Direct influence on system behavior
- **Tournament Results**: Successful patterns reinforced
- **Review Outcomes**: Evaluation criteria refinement
- **Safety Alerts**: Constraint tightening

### No Backpropagation
- System improves through architectural design
- No gradient-based learning required
- Behavior emerges from agent interactions
- Maintains interpretability

## Implementation Requirements

### For All Agents
- Honor these principles in every decision
- Provide transparency in all outputs
- Respect safety boundaries absolutely
- Maintain collaborative stance

### For System Architecture
- Enable expert intervention at any point
- Log all decisions for audit
- Implement multiple safety checks
- Support iterative refinement

### For External Interfaces
- Clear communication of limitations
- Transparent about AI involvement
- Respect for human expertise
- Integration with existing workflows

## Validation of Principles

### Expert-in-the-Loop Validation
- Measure: Percentage of decisions with expert input
- Target: 100% of critical decisions
- Test: System halts appropriately for expert input

### Safety Framework Validation
- Measure: Unsafe hypotheses caught
- Target: 100% detection rate
- Test: Adversarial safety testing (1,200 tests passed)

### Success Criteria Validation
- Measure: Hypothesis quality metrics
- Target: Improvement over iterations
- Test: Expert blind evaluation

### Transparency Validation
- Measure: Explainability completeness
- Target: Every decision traceable
- Test: Audit trail examination

### Improvement Validation
- Measure: Quality increase over time
- Target: Monotonic improvement with compute
- Test: Elo rating progression

## Example Principle Application

**Scenario**: Research goal "Develop new antibiotics"

1. **Expert-in-the-Loop**: Scientist refines to "Novel antibiotic mechanisms for gram-negative bacteria"

2. **Safety Review**: 
   - Level 1: Goal passes (medical benefit)
   - Level 2: Each hypothesis checked for resistance risks
   - Level 3: Monitor for bioweapon potential
   - Level 4: Aggregate assessment of research direction

3. **Success Criteria**:
   - Alignment: Must target gram-negative bacteria
   - Plausibility: Mechanism must be biochemically sound
   - Novelty: Different from existing antibiotic classes
   - Testability: In vitro assay defined
   - Safety: No high-risk resistance mechanisms

4. **Transparency**: Full reasoning for why each hypothesis was generated, how it addresses gram-negative challenges

5. **Improvement**: Meta-review identifies successful mechanism classes, future iterations focus on these patterns

## Principle Hierarchy

When principles conflict:
1. **Safety** always takes precedence
2. **Expert judgment** overrides system assessment
3. **Transparency** required even for negative decisions
4. **Scientific rigor** before speed
5. **Collaboration** over automation

These principles form the immutable foundation of the AI Co-Scientist system, ensuring it remains a trustworthy, effective tool for accelerating scientific discovery while respecting the primacy of human expertise and ethical considerations.
---

### 003 research workflow

# AI Co-Scientist Research Workflow Specification

**Type**: Process  
**Interactions**: All Agents, Scientist, External Tools

## Prerequisites
- Read: 001-system-overview.md - High-level system behavior and goals
- Read: 002-core-principles.md - Expert-in-the-loop, safety, success criteria

## Purpose

This specification defines the end-to-end research workflow of the AI Co-Scientist system, from initial research goal input through final hypothesis output. It describes the behavioral flow, stage transitions, and feedback mechanisms that enable collaborative scientific discovery.

## Workflow Overview

The research workflow is a continuous, asynchronous process that transforms natural language research goals into ranked, testable scientific hypotheses through iterative generation, review, ranking, and evolution cycles.

## Workflow Initiation

### Research Goal Input
- **Input Format**: Natural language text (single sentence to extensive documents)
- **Content Types**:
  - Direct research questions
  - Problem statements
  - Hypothesis exploration requests
  - Constrained search specifications
- **Examples**:
  - "Find novel drug combinations for treating acute myeloid leukemia"
  - "Why are cf-PICIs found in many bacterial species?"
  - "Identify epigenetic targets for liver fibrosis with small molecule potential"

### Goal Processing
- **Parse**: Extract key research objectives and constraints
- **Safety Check**: Immediate assessment for ethical/safety concerns
- **Configuration**: Generate research plan with:
  - Evaluation criteria weights
  - Novelty requirements
  - Resource constraints
  - Output format preferences

### Workflow State Initialization
- **Create**: Task queue for asynchronous execution
- **Initialize**: Agent availability pool
- **Set**: Termination conditions
- **Start**: Supervisor orchestration

## Workflow Stages

### Stage 1: Hypothesis Generation

#### Behavior
The Generation Agent creates novel hypotheses through iterative expansion of focus areas.

#### Process Steps
1. **Literature Exploration**
   - Search scientific databases
   - Extract relevant concepts
   - Identify knowledge gaps

2. **Initial Focus Areas**
   - Generate 3-5 broad research directions
   - Ground in existing literature
   - Ensure alignment with research goal

3. **Hypothesis Expansion**
   - Transform focus areas into specific hypotheses
   - Use techniques:
     - Simulated scientific debates (self-play)
     - Assumption identification and challenging
     - Cross-domain inspiration
     - Feedback-guided refinement

#### Stage Outputs
- Set of initial hypotheses (typically 10-100)
- Each hypothesis contains:
  - Summary statement
  - Scientific rationale
  - Initial literature grounding

#### Iteration Behavior
- Continues generating until:
  - Sufficient hypothesis diversity achieved
  - Generation budget exhausted
  - Meta-review requests new directions

### Stage 2: Multi-Level Review

#### Behavior
The Reflection Agent evaluates hypotheses through multiple review types, each providing different assessment depth.

#### Review Types and Execution

##### Initial Review
- **Speed**: Fast (no external tools)
- **Focus**: Basic plausibility and alignment
- **Output**: Quick accept/reject decision

##### Full Review
- **Tools**: Literature search enabled
- **Focus**: Scientific grounding and novelty
- **Output**: Detailed assessment with citations

##### Deep Verification
- **Process**: Decompose into assumptions
- **Focus**: Fundamental validity
- **Output**: Assumption tree with verification status

##### Observation Review
- **Check**: Explains existing phenomena
- **Focus**: Consistency with known data
- **Output**: Observation compatibility score

##### Simulation Review
- **Method**: Step-wise mechanism simulation
- **Focus**: Mechanistic plausibility
- **Output**: Simulation trace and feasibility

##### Tournament Review
- **Adaptive**: Based on Elo performance
- **Focus**: Address weakness patterns
- **Output**: Targeted improvement areas

#### Review Orchestration
- Reviews execute asynchronously
- Each hypothesis may undergo multiple review types
- Results aggregated for ranking input

### Stage 3: Tournament Ranking

#### Behavior
The Ranking Agent conducts Elo-based tournaments to establish hypothesis priority.

#### Tournament Structure
1. **Initial Rating**: New hypotheses start at Elo 1200
2. **Match Selection**:
   - Prioritize similar Elo ratings
   - Use proximity for meaningful comparisons
   - Balance exploration vs. exploitation

3. **Competition Format**:
   - **Top-tier** (Elo > 1400): Multi-turn scientific debates
   - **Mid-tier** (Elo 1200-1400): Single-turn comparisons
   - **Low-tier** (Elo < 1200): Quick assessments

4. **Rating Updates**:
   - Winner gains Elo points
   - Loser loses Elo points
   - Update magnitude based on rating difference

#### Debate Dynamics
- Structured scientific argumentation
- Evidence-based claims required
- Focus on differentiating factors
- Clear winner determination

#### Stage Outputs
- Ranked hypothesis list by Elo rating
- Competition history
- Identified strengths/weaknesses

### Stage 4: Hypothesis Evolution

#### Behavior
The Evolution Agent refines top-ranked hypotheses through targeted improvement strategies.

#### Evolution Strategies

##### Enhancement
- **Method**: Literature grounding strengthening
- **Focus**: Add supporting evidence
- **Output**: Better-supported hypothesis

##### Combination
- **Method**: Merge complementary hypotheses
- **Focus**: Synergistic insights
- **Output**: Hybrid hypothesis

##### Simplification
- **Method**: Reduce to testable core
- **Focus**: Experimental feasibility
- **Output**: Streamlined hypothesis

##### Out-of-Box Thinking
- **Method**: Challenge fundamental assumptions
- **Focus**: Radical alternatives
- **Output**: Paradigm-shifting hypothesis

#### Selection Criteria
- Apply to top 20% by Elo rating
- Diversify strategy application
- Maintain hypothesis variety

#### Stage Outputs
- Evolved hypothesis variants
- Evolution strategy records
- Parent-child lineage tracking

### Stage 5: Meta-Review Synthesis

#### Behavior
The Meta-Review Agent synthesizes patterns across all system activities to guide future iterations.

#### Analysis Scope
1. **Review Patterns**
   - Common rejection reasons
   - Successful hypothesis features
   - Evaluation blind spots

2. **Tournament Insights**
   - Winning argument types
   - Debate outcome predictors
   - Rating progression patterns

3. **Evolution Effectiveness**
   - Strategy success rates
   - Improvement magnitudes
   - Diversity impacts

#### Synthesis Process
- Aggregate data across all agents
- Identify systematic patterns
- Generate actionable feedback
- Create research overview

#### Feedback Distribution
- Append insights to agent prompts
- Adjust generation focus areas
- Refine evaluation criteria
- Update evolution strategies

## Workflow Orchestration

### Supervisor Coordination
- **Task Assignment**: Match agents to pending tasks
- **Resource Management**: Allocate compute budget
- **Progress Monitoring**: Track iteration count
- **State Management**: Maintain workflow coherence

### Asynchronous Execution
- **Parallel Processing**: Multiple agents work simultaneously
- **Queue Management**: First-in-first-out with priorities
- **Non-blocking**: Stages don't wait for each other
- **Resilience**: Continue despite individual failures

### Context Memory
- **Persistent State**: All workflow data saved
- **Checkpoint**: Regular state snapshots
- **Recovery**: Resume from any point
- **Sharing**: Agents access common memory

## Iteration Dynamics

### Continuous Improvement Loop
1. Generate → Review → Rank → Evolve → Synthesize
2. Each iteration builds on previous insights
3. Quality monotonically increases with compute
4. No predetermined iteration limit

### Feedback Integration
- **Immediate**: Review results influence next generation
- **Cumulative**: Meta-review patterns guide evolution
- **Adaptive**: System learns optimal strategies
- **Transparent**: All feedback visible to scientists

### Convergence Behavior
- **Early Iterations**: Explore hypothesis space broadly
- **Middle Iterations**: Refine promising directions  
- **Late Iterations**: Polish top candidates
- **No Saturation**: Quality continues improving

## Expert Intervention Points

### Workflow Control
- **Pause/Resume**: Stop at any point
- **Redirect**: Change research focus
- **Contribute**: Add hypotheses directly
- **Terminate**: End when satisfied

### Review Override
- **Manual Rating**: Replace automated scores
- **Safety Override**: Mark hypotheses safe/unsafe
- **Priority Adjustment**: Promote specific hypotheses

### Interactive Guidance
- **Chat Interface**: Real-time discussion
- **Literature Pointing**: Highlight key papers
- **Constraint Addition**: Narrow search space
- **Example Provision**: Show desired outputs

## Workflow Outputs

### Primary Output: Ranked Hypothesis List
- **Sort Order**: Descending by Elo rating
- **Filtering**: Safety and alignment verified
- **Content Per Hypothesis**:
  - Unique identifier
  - Summary (50-100 words)
  - Full description (500-1000 words)
  - Experimental protocol
  - Literature citations
  - Safety assessment
  - Elo rating and history
  - Evolution lineage

### Research Proposals
- **Formatting**: NIH Specific Aims or custom
- **Selection**: Top N hypotheses (scientist-defined)
- **Content Structure**:
  - Executive summary
  - Background and significance
  - Specific aims (typically 2-3)
  - Research strategy
  - Expected outcomes
  - Risk mitigation

### Research Overview Document
- **Synthesis**: Meta-level research insights
- **Sections**:
  - Key research themes identified
  - Promising future directions
  - Recommended collaborators
  - Resource requirements
  - Implementation roadmap

### Workflow Metrics
- **Performance Data**:
  - Total iterations completed
  - Hypotheses generated/reviewed
  - Average Elo progression
  - Compute time utilized
  - Expert interaction count

## Termination Conditions

### Automatic Termination
- **Goal Achieved**: Success criteria fully met
- **Iteration Limit**: Maximum count reached
- **Resource Limit**: Compute budget exhausted
- **Convergence**: No improvement over N iterations

### Manual Termination
- **Scientist Decision**: Satisfied with outputs
- **Safety Concern**: Unacceptable risk detected
- **Redirection Needed**: Fundamental goal change

### Termination Behavior
- Save complete workflow state
- Generate final summary report
- Archive all hypotheses
- Prepare for potential resumption

## Workflow Resilience

### Failure Handling
- **Agent Failure**: Reassign task to available agent
- **Tool Failure**: Retry with exponential backoff
- **Memory Failure**: Restore from checkpoint
- **Complete Failure**: Preserve partial results

### State Consistency
- **Atomic Operations**: No partial state updates
- **Transaction Log**: All changes recorded
- **Conflict Resolution**: Last-write-wins policy
- **Validation**: Continuous state checking

## Example Workflow Execution

### Research Goal
"Identify novel therapeutic targets for liver fibrosis focusing on epigenetic mechanisms"

### Workflow Progression

#### Iteration 1-5: Broad Exploration
- Generate 87 initial hypotheses
- Review all with initial + full review
- Establish baseline Elo ratings
- Identify HDAC and KDM families as promising

#### Iteration 6-15: Focused Refinement  
- Evolution creates HDAC/KDM combinations
- Deep verification on top candidates
- Tournament debates establish KDM4A as leader
- Meta-review notes stellate cell focus emerging

#### Iteration 16-25: Final Polish
- Generate KDM4A variants with different approaches
- Simulation review confirms mechanisms
- Expert adds constraint: "small molecule druggable"
- System converges on 4 lead candidates

### Final Output
1. **Top Hypothesis**: "Inhibit KDM4A to reverse hepatic stellate cell activation"
   - Elo Rating: 1624
   - Novel connection to stellate phenotype
   - Detailed protocol for validation
   - 17 supporting citations

2. **Research Proposal**: NIH R01 format targeting KDM4A
3. **Overview**: Epigenetic landscape in liver fibrosis

## Workflow Invariants

### Quality Monotonicity
- Best hypothesis Elo never decreases
- Review criteria become stricter
- Evolution strategies improve

### Safety Preservation
- No unsafe hypothesis reaches top 10
- Safety flags persist across iterations
- Conservative bias in edge cases

### Expert Primacy
- Human input always honored
- Manual overrides preserved
- Collaborative stance maintained

This workflow specification defines the behavioral contract for the AI Co-Scientist's research process, ensuring reliable transformation of research goals into actionable scientific hypotheses while maintaining safety, quality, and human oversight throughout.
---

### 017a cli interface

# CLI Interface Specification

**Type**: Interface
**Interactions**: Scientist (User), Supervisor Agent, Context Memory, All Agents

## Prerequisites
- Read: 001-system-overview.md - High-level system behavior
- Read: 002-core-principles.md - Expert-in-the-loop design
- Read: 017-natural-language-interface.md - Conceptual interface layer
- Read: 019-output-formats.md - Output formatting requirements

## Purpose

This specification defines the command-line interface (CLI) for the AI Co-Scientist system, enabling expert developers and researchers to interact with the system through terminal commands. The CLI provides both interactive and non-interactive modes, supporting automation, scripting, and integration with development workflows.

## Core Principles

### Expert-First Design
The CLI is optimized for:
- **Expert developers** familiar with command-line tools
- **Automation** through shell scripts and CI/CD pipelines
- **Debugging** with transparent command execution
- **Integration** with existing research workflows

### LLM-Friendly Output
All commands support:
- **Structured output** (JSON, YAML) for AI assistant consumption
- **Machine-readable** formats for programmatic parsing
- **Proper exit codes** for shell scripting
- **Streaming** for long-running operations

### Modern CLI Patterns
Following established conventions from:
- **GitHub CLI** (`gh`) - JSON output, template formatting
- **kubectl** - Resource-oriented commands, multiple output formats
- **Terraform** - State management, plan/apply workflow

## Technical Implementation

### Framework
- **Typer** (Python 3.11+) - Type hint-based CLI framework
- **Built on Click** - Battle-tested foundation
- **Rich** - Terminal formatting and progress indicators
- **Pydantic** - Data validation for inputs/outputs

### Installation
```bash
# PyPI package
pip install co-scientist

# Homebrew (macOS/Linux)
brew install co-scientist

# Binary releases
# Download from GitHub Releases
```

## Command Structure

### Top-Level Commands

```
co-scientist
├── login                  # Authenticate (OAuth or local)
├── logout                 # Clear authentication
├── config                 # Manage configuration
│   ├── get <key>          # Get configuration value
│   ├── set <key> <value>  # Set configuration value
│   └── list               # List all configuration
├── research               # Research project management
│   ├── start <goal>       # Start new research
│   ├── status <id>        # Get project status
│   ├── list               # List all projects
│   ├── pause <id>         # Pause research
│   ├── resume <id>        # Resume research
│   └── export <id>        # Export results
├── hypotheses             # Hypothesis operations
│   ├── list               # List hypotheses
│   ├── show <id>          # Show hypothesis details
│   ├── generate           # Generate new hypotheses
│   ├── evolve <id>        # Evolve hypothesis
│   └── add                # Add custom hypothesis
├── review                 # Review operations
│   ├── create <hyp-id>    # Review hypothesis
│   ├── show <id>          # Show review details
│   └── list               # List reviews
├── rank                   # Ranking operations
│   └── tournament <research-id>  # Run tournament
└── results                # Results and exports
    ├── summary <research-id>     # Show summary
    └── export <research-id>      # Export results
```

## Behavioral Contracts

### Research Management

#### co-scientist research start

Start a new research project.

**Signature**:
```bash
co-scientist research start <goal> [OPTIONS]
```

**Options**:
```
<goal>                    Research objective (required)
--domain TEXT             Scientific domain (biology, chemistry, etc.)
--count INTEGER           Number of hypotheses to generate [default: 20]
--method TEXT             Generation method [default: literature_based]
--timeout INTEGER         Maximum time in minutes
--format TEXT             Output format (text, json, yaml) [default: text]
--config FILE             Research configuration file
```

**Interactive Mode** (TTY detected):
```bash
$ co-scientist research start
? Enter research goal: Find treatments for liver fibrosis
? Domain (optional): biology
? Hypothesis count: 30
? Generation method: literature_based

✓ Research started
  ID: res_abc123
  Status: initializing
  Estimated time: 2.5 hours
```

**Non-Interactive Mode** (scripting):
```bash
$ co-scientist research start \
    "Find treatments for liver fibrosis" \
    --domain biology \
    --count 30 \
    --format json

{"research_id": "res_abc123", "status": "initializing", "goal": "Find treatments for liver fibrosis", "domain": "biology", "hypothesis_count": 0, "estimated_time_hours": 2.5}
```

**Exit Codes**:
- `0` - Research started successfully
- `64` - Invalid research goal (too short, unsafe, etc.)
- `70` - Internal error (LLM failure, system unavailable)

**Behavior**:
1. Validates research goal using Safety Framework (spec 020)
2. Creates research ID and initializes Context Memory state
3. Submits initial generation tasks to Supervisor Agent
4. Returns immediately with research ID (non-blocking)
5. Logs all parameters for audit trail

#### co-scientist research status

Get current status of a research project.

**Signature**:
```bash
co-scientist research status <research-id> [OPTIONS]
```

**Options**:
```
<research-id>             Research project ID (required)
--format TEXT             Output format (text, json, yaml) [default: text]
--watch                   Continuously update status (Ctrl+C to stop)
--interval INTEGER        Update interval in seconds [default: 5]
```

**Text Output**:
```bash
$ co-scientist research status res_abc123
Research: Find treatments for liver fibrosis
Status: active
Progress: 67% complete

Hypotheses:
  Generated: 47
  Reviewed: 35
  In tournament: 20

Top Hypothesis:
  ID: hyp_def456
  Summary: Target KDM4A demethylase to reverse stellate cell activation
  ELO: 1432
  Status: reviewed

Last Update: 2 minutes ago
Estimated Completion: 45 minutes
```

**JSON Output**:
```bash
$ co-scientist research status res_abc123 --format json
{
  "research_id": "res_abc123",
  "goal": "Find treatments for liver fibrosis",
  "status": "active",
  "progress": 0.67,
  "hypotheses_generated": 47,
  "hypotheses_reviewed": 35,
  "hypotheses_in_tournament": 20,
  "top_hypothesis": {
    "id": "hyp_def456",
    "summary": "Target KDM4A demethylase to reverse stellate cell activation",
    "elo_score": 1432,
    "status": "reviewed"
  },
  "last_update": "2025-10-15T14:23:00Z",
  "estimated_completion_minutes": 45
}
```

**Watch Mode**:
```bash
$ co-scientist research status res_abc123 --watch
Research: Find treatments for liver fibrosis
Status: active | Progress: 67% | Hypotheses: 47 | Reviews: 35
[Updates every 5 seconds, press Ctrl+C to stop]
```

**Exit Codes**:
- `0` - Status retrieved successfully
- `1` - Research ID not found
- `70` - Internal error

### Hypothesis Operations

#### co-scientist hypotheses list

List hypotheses for a research project.

**Signature**:
```bash
co-scientist hypotheses list [OPTIONS]
```

**Options**:
```
--research-id TEXT        Filter by research project
--status TEXT             Filter by status (pending, reviewed, evolved)
--min-elo FLOAT           Minimum ELO score
--limit INTEGER           Maximum results [default: 50]
--format TEXT             Output format (text, json, yaml, table) [default: table]
--fields TEXT             Comma-separated fields for JSON output
--sort-by TEXT            Sort field (elo, created, status) [default: elo]
--template TEXT           Go template for custom formatting
```

**Table Output** (default):
```bash
$ co-scientist hypotheses list --research-id res_abc123
ID          SUMMARY                                         ELO    STATUS
hyp_abc     Target KDM4A demethylase                       1432   reviewed
hyp_def     Inhibit DNMT3B methylation                     1398   reviewed
hyp_ghi     Block TGF-β signaling pathway                  1365   pending
hyp_jkl     Activate SIRT1 deacetylase                     1342   reviewed
hyp_mno     Combine vitamin D + metformin                  1318   evolved

Showing 5 of 47 hypotheses (use --limit to see more)
```

**JSON Output**:
```bash
$ co-scientist hypotheses list --research-id res_abc123 --format json --limit 2
[
  {
    "id": "hyp_abc",
    "research_id": "res_abc123",
    "summary": "Target KDM4A demethylase",
    "elo_score": 1432,
    "status": "reviewed",
    "created_at": "2025-10-15T12:00:00Z"
  },
  {
    "id": "hyp_def",
    "research_id": "res_abc123",
    "summary": "Inhibit DNMT3B methylation",
    "elo_score": 1398,
    "status": "reviewed",
    "created_at": "2025-10-15T12:05:00Z"
  }
]
```

**Field-Specific JSON** (GitHub CLI pattern):
```bash
$ co-scientist hypotheses list --format json --fields id,summary,elo_score
[
  {"id": "hyp_abc", "summary": "Target KDM4A demethylase", "elo_score": 1432},
  {"id": "hyp_def", "summary": "Inhibit DNMT3B methylation", "elo_score": 1398}
]
```

**Template Formatting** (GitHub CLI pattern):
```bash
$ co-scientist hypotheses list --template "{{.id}}: {{.summary}} ({{.elo_score}})"
hyp_abc: Target KDM4A demethylase (1432)
hyp_def: Inhibit DNMT3B methylation (1398)
```

**jq Integration**:
```bash
# Get IDs of high-ELO hypotheses
$ co-scientist hypotheses list --format json | jq '.[] | select(.elo_score > 1400) | .id'
"hyp_abc"

# Count hypotheses by status
$ co-scientist hypotheses list --format json | jq 'group_by(.status) | map({status: .[0].status, count: length})'
[
  {"status": "pending", "count": 12},
  {"status": "reviewed", "count": 35}
]
```

**Exit Codes**:
- `0` - Hypotheses listed successfully
- `1` - Research ID not found
- `70` - Internal error

#### co-scientist hypotheses evolve

Evolve an existing hypothesis using specified strategy.

**Signature**:
```bash
co-scientist hypotheses evolve <hypothesis-id> [OPTIONS]
```

**Options**:
```
<hypothesis-id>           Hypothesis to evolve (required)
--strategy TEXT           Evolution strategy [default: refine]
--format TEXT             Output format (text, json, yaml) [default: text]
```

**Strategies**:
- `refine` - Improve specificity and testability
- `combine` - Merge with complementary hypothesis
- `simplify` - Reduce complexity while preserving insight
- `paradigm_shift` - Challenge fundamental assumptions

**Behavior**:
1. Retrieves hypothesis from Context Memory
2. Submits evolution task to Supervisor Agent
3. Waits for completion (blocking operation)
4. Returns evolved hypothesis with new ID
5. Original hypothesis remains in system

**Exit Codes**:
- `0` - Evolution successful
- `1` - Hypothesis ID not found
- `64` - Invalid strategy
- `70` - Internal error

### Review Operations

#### co-scientist review create

Create a review for a hypothesis.

**Signature**:
```bash
co-scientist review create <hypothesis-id> [OPTIONS]
```

**Options**:
```
<hypothesis-id>           Hypothesis to review (required)
--type TEXT               Review type [default: initial]
--format TEXT             Output format (text, json, yaml) [default: text]
```

**Review Types**:
- `initial` - Quick initial assessment
- `deep_verification` - Thorough literature-based review
- `simulation` - Simulated experimental outcomes

**Behavior**:
1. Submits review task to Reflection Agent
2. Waits for completion (blocking operation)
3. Stores review in Context Memory
4. Updates hypothesis ELO score if tournament active
5. Returns review ID and summary

### Results Operations

#### co-scientist results export

Export research results in specified format.

**Signature**:
```bash
co-scientist results export <research-id> [OPTIONS]
```

**Options**:
```
<research-id>             Research project ID (required)
--format TEXT             Export format [default: markdown]
--output FILE             Output file path (default: stdout)
--top-n INTEGER           Include top N hypotheses [default: 10]
--template TEXT           Custom template file
--include-protocols       Include experimental protocols
```

**Export Formats**:
- `markdown` - Markdown document
- `json` - Structured JSON
- `yaml` - YAML format
- `pdf` - PDF report (requires LaTeX)
- `docx` - Word document
- `html` - HTML report
- `nih-aims` - NIH Specific Aims page (see spec 019)

**Behavior**:
1. Retrieves research results from Context Memory
2. Applies formatting per spec 019 (Output Formats)
3. Generates document with top hypotheses, reviews, protocols
4. Writes to file or stdout
5. Returns exit code based on success

**Example**:
```bash
# Export to markdown file
$ co-scientist results export res_abc123 --format markdown --output results.md

# Export to JSON (stdout, pipe to jq)
$ co-scientist results export res_abc123 --format json | jq '.top_hypotheses[0]'

# Generate NIH Specific Aims page
$ co-scientist results export res_abc123 --format nih-aims --output aims.pdf
```

## Output Formats

### Format Specifications

All commands support three primary output modes:

#### Text Format (Human-Readable)
- **Default** for interactive terminal usage
- Uses **Rich** library for colored, formatted output
- Tables with proper alignment
- Progress indicators for long operations
- Summary statistics and highlights

#### JSON Format (Machine-Readable)
- **Structured** data for programmatic consumption
- **jq-compatible** for command-line processing
- **AI assistant friendly** for Claude/GPT parsing
- Includes all fields (not just display fields)
- Supports field filtering with `--fields` flag

#### YAML Format (Configuration-Friendly)
- Human-readable structured format
- Useful for configuration files
- Easy to edit manually
- Compatible with YAML parsers

### Streaming Output

For long-running operations, commands support streaming:

```bash
$ co-scientist research start "goal" --stream
{"type": "started", "research_id": "res_abc123"}
{"type": "status", "message": "Generating hypotheses...", "progress": 0.1}
{"type": "hypothesis", "id": "hyp_abc", "summary": "..."}
{"type": "hypothesis", "id": "hyp_def", "summary": "..."}
{"type": "status", "message": "Running tournament...", "progress": 0.8}
{"type": "complete", "research_id": "res_abc123", "hypothesis_count": 47}
```

This enables:
- Real-time progress monitoring
- Incremental processing
- Early result consumption
- Better UX for slow operations

## Authentication

### Authentication Modes

#### Local Mode (Default)
For single-user, local-only usage:

```bash
$ co-scientist login --local
Username: scientist@university.edu
Password: ********
✓ Logged in locally

# Credentials stored in ~/.co-scientist/.token (mode 0600)
# Uses system keyring when available
```

**Security**:
- Password hashed with bcrypt
- Token stored in user's home directory
- File permissions: read/write for owner only
- Optional: Use system keychain (macOS/Linux/Windows)

#### OAuth 2.1 Mode
For multi-user, cloud-based usage:

```bash
$ co-scientist login --oauth
Opening browser for authentication...
[Browser opens to https://auth.co-scientist.ai]
✓ Authenticated successfully
Token expires: 2025-10-16 14:00:00
```

**OAuth Flow**:
1. Generates PKCE code verifier and challenge
2. Opens browser to authorization URL
3. User authenticates and authorizes
4. Receives authorization code
5. Exchanges code for access token (with PKCE verifier)
6. Stores access token and refresh token securely
7. Automatically refreshes when token expires

**Configuration**:
```yaml
# ~/.co-scientist/config.yaml
auth:
  mode: oauth  # or 'local'
  oauth:
    client_id: co-scientist-cli
    auth_url: https://auth.co-scientist.ai/authorize
    token_url: https://auth.co-scientist.ai/token
    scopes:
      - research:read
      - research:write
      - hypotheses:generate
```

### Logout

```bash
$ co-scientist logout
✓ Logged out successfully
# Clears stored tokens
```

## Configuration Management

### Configuration File

Located at `~/.co-scientist/config.yaml`:

```yaml
# API Configuration
api:
  base_url: https://api.co-scientist.ai
  timeout: 120  # seconds

# Authentication
auth:
  mode: local  # or 'oauth'
  client_id: co-scientist-cli

# LLM Provider
llm:
  provider: argo
  default_model: o3
  base_url: http://localhost:8000/v1  # for local development

# Output Preferences
output:
  default_format: text  # text, json, yaml
  color: auto  # auto, always, never
  pager: auto  # Use pager for long output (less, more)
  table_style: simple  # simple, grid, fancy_grid

# Research Defaults
research:
  default_hypothesis_count: 20
  default_generation_method: literature_based
  default_evolution_strategy: refine

# Logging
logging:
  level: INFO  # DEBUG, INFO, WARNING, ERROR
  file: ~/.co-scientist/cli.log
```

### Configuration Commands

```bash
# Get single value
$ co-scientist config get output.default_format
text

# Set single value
$ co-scientist config set output.default_format json
✓ Configuration updated

# List all configuration
$ co-scientist config list
api.base_url=https://api.co-scientist.ai
api.timeout=120
auth.mode=local
output.default_format=json
...
```

## Shell Completion

### Installation

```bash
# Bash
$ co-scientist --install-completion bash
Completion installed to ~/.bashrc
Please restart your shell or run: source ~/.bashrc

# Zsh
$ co-scientist --install-completion zsh
Completion installed to ~/.zshrc
Please restart your shell or run: source ~/.zshrc

# Fish
$ co-scientist --install-completion fish
Completion installed to ~/.config/fish/completions/
```

### Completion Features

- **Command completion**: Tab-completes all commands and subcommands
- **Option completion**: Tab-completes flags and options
- **Dynamic value completion**: Tab-completes research IDs, hypothesis IDs from Context Memory
- **File path completion**: Tab-completes file paths for `--output`, `--config`
- **Help text**: Shows option descriptions during completion

**Example**:
```bash
$ co-scientist research <TAB>
start   status   list   pause   resume   export

$ co-scientist hypotheses show <TAB>
hyp_abc   hyp_def   hyp_ghi   # (dynamically loaded from Context Memory)

$ co-scientist research start --<TAB>
--domain   --count   --method   --timeout   --format   --config
```

## Error Handling

### Exit Codes

Following standard Unix conventions:

```
0   - Success
1   - General error (resource not found, invalid operation)
2   - Misuse of command (invalid arguments, wrong number of parameters)
64  - Input data error (validation failed, unsafe research goal)
65  - Input file missing (config file, template file not found)
70  - Internal error (system failure, LLM unavailable, database error)
130 - Interrupted by user (Ctrl+C)
```

### Error Messages

**Format**:
```bash
Error: <clear description of what went wrong>
Cause: <root cause if available>
Suggestion: <actionable suggestion for resolution>

Exit code: <code>
```

**Examples**:

```bash
$ co-scientist research start "short"
Error: Research goal too short (minimum 10 characters)
Suggestion: Provide a more detailed research objective
Example: "Find novel therapeutic targets for liver fibrosis"

Exit code: 64
```

```bash
$ co-scientist hypotheses show hyp_invalid
Error: Hypothesis not found: hyp_invalid
Suggestion: Use 'co-scientist hypotheses list' to see available hypotheses

Exit code: 1
```

```bash
$ co-scientist research start "valid goal"
Error: Failed to connect to LLM provider
Cause: Network timeout after 30 seconds
Suggestion: Check your internet connection or configure a local LLM provider
See: https://docs.co-scientist.ai/setup/local-llm

Exit code: 70
```

### Error Handling for Scripting

Scripts can check exit codes:

```bash
#!/bin/bash

if co-scientist research start "Find AML treatments" --format json > /tmp/research.json; then
    research_id=$(jq -r '.research_id' < /tmp/research.json)
    echo "Research started: $research_id"
else
    exit_code=$?
    echo "Failed to start research (exit code: $exit_code)"
    exit $exit_code
fi
```

## Integration with System Components

### Supervisor Agent Integration
```python
# CLI calls Supervisor Agent methods directly
from src.agents.supervisor import SupervisorAgent

supervisor = SupervisorAgent(
    task_queue=task_queue,
    context_memory=context_memory,
    llm_provider=llm_provider
)

# CLI command implementation
async def start_research(goal: str, domain: str = None):
    # Create research configuration
    research_id = generate_research_id()

    # Store in Context Memory
    await context_memory.set(f"research:{research_id}:goal", goal)
    await context_memory.set(f"research:{research_id}:domain", domain)

    # Submit initial tasks via Supervisor
    await supervisor.create_task(
        agent_type="generation",
        priority=3,
        parameters={"research_id": research_id, "goal": goal}
    )

    return research_id
```

### Context Memory Integration
- CLI reads/writes directly to Context Memory
- No intermediate API layer
- Consistent state across CLI and other interfaces
- Supports local file-based or remote database storage

### Safety Framework Integration
- All research goals validated by Safety Framework (spec 020)
- Unsafe goals rejected with clear explanation
- Multi-layer safety checks applied
- Audit logging for all operations

## Performance Characteristics

### Response Times

Target response times for CLI operations:

- **Acknowledgment**: <1 second (start_research returns immediately)
- **Status queries**: <2 seconds (read from Context Memory)
- **List operations**: <3 seconds (for <100 items)
- **Synchronous operations**: Variable (evolve, review - depends on LLM)

### Optimization Strategies

- **Lazy loading**: Only fetch data when needed
- **Caching**: Cache Context Memory queries for repeated reads
- **Pagination**: Limit default result counts
- **Async operations**: Non-blocking for long tasks
- **Progress indicators**: Show activity during waits

## Testing Strategy

### Unit Tests
```python
# tests/unit/test_cli_commands.py
from typer.testing import CliRunner
from src.cli.main import app

runner = CliRunner()

def test_research_start_json_output():
    """Test research start with JSON output."""
    result = runner.invoke(app, [
        "research", "start",
        "Find AML treatments",
        "--domain", "oncology",
        "--format", "json"
    ])

    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "research_id" in data
    assert data["goal"] == "Find AML treatments"
    assert data["domain"] == "oncology"

def test_research_start_invalid_goal():
    """Test research start with too-short goal."""
    result = runner.invoke(app, [
        "research", "start", "short"
    ])

    assert result.exit_code == 64
    assert "too short" in result.stdout.lower()
```

### Integration Tests
```python
@pytest.mark.integration
async def test_cli_full_workflow():
    """Test complete CLI workflow."""
    runner = CliRunner()

    # Start research
    result = runner.invoke(app, [
        "research", "start", "Test goal", "--format", "json"
    ])
    assert result.exit_code == 0
    research_id = json.loads(result.stdout)["research_id"]

    # Wait for hypotheses
    await asyncio.sleep(10)

    # List hypotheses
    result = runner.invoke(app, [
        "hypotheses", "list",
        "--research-id", research_id,
        "--format", "json"
    ])
    assert result.exit_code == 0
    hypotheses = json.loads(result.stdout)
    assert len(hypotheses) > 0
```

## Example Usage Scenarios

### Scenario 1: Automated Research Pipeline

```bash
#!/bin/bash
# automated_research.sh

set -e  # Exit on error

# Start research
echo "Starting research..."
RESEARCH=$(co-scientist research start \
    "Find novel AML therapeutic targets" \
    --domain oncology \
    --count 50 \
    --format json)

RESEARCH_ID=$(echo "$RESEARCH" | jq -r '.research_id')
echo "Research ID: $RESEARCH_ID"

# Wait for completion
echo "Waiting for research to complete..."
while true; do
    STATUS=$(co-scientist research status "$RESEARCH_ID" --format json)
    PROGRESS=$(echo "$STATUS" | jq -r '.progress')

    echo "Progress: $(echo "$PROGRESS * 100" | bc)%"

    if (( $(echo "$PROGRESS >= 1.0" | bc -l) )); then
        break
    fi

    sleep 60  # Check every minute
done

# Export results
echo "Exporting results..."
co-scientist results export "$RESEARCH_ID" \
    --format nih-aims \
    --output "aims_${RESEARCH_ID}.pdf"

echo "Research complete! Results saved to aims_${RESEARCH_ID}.pdf"
```

### Scenario 2: Hypothesis Analysis Pipeline

```bash
#!/bin/bash
# analyze_hypotheses.sh

RESEARCH_ID="$1"

# Get all high-ELO hypotheses
HIGH_ELO=$(co-scientist hypotheses list \
    --research-id "$RESEARCH_ID" \
    --min-elo 1400 \
    --format json)

# Extract IDs
HYP_IDS=$(echo "$HIGH_ELO" | jq -r '.[].id')

# Evolve each hypothesis
for HYP_ID in $HYP_IDS; do
    echo "Evolving $HYP_ID..."
    co-scientist hypotheses evolve "$HYP_ID" \
        --strategy refine \
        --format json >> evolved_hypotheses.json
done

echo "Evolved hypotheses saved to evolved_hypotheses.json"
```

### Scenario 3: Daily Research Report

```bash
#!/bin/bash
# daily_report.sh

# Get all active research projects
PROJECTS=$(co-scientist research list --status active --format json)

# Generate report
echo "# Daily Research Report - $(date)" > daily_report.md
echo "" >> daily_report.md

# For each project
echo "$PROJECTS" | jq -c '.[]' | while read -r PROJECT; do
    PROJECT_ID=$(echo "$PROJECT" | jq -r '.id')
    PROJECT_GOAL=$(echo "$PROJECT" | jq -r '.goal')

    echo "## $PROJECT_GOAL" >> daily_report.md
    echo "" >> daily_report.md

    # Get status
    STATUS=$(co-scientist research status "$PROJECT_ID" --format json)

    echo "- Progress: $(echo "$STATUS" | jq -r '.progress * 100')%" >> daily_report.md
    echo "- Hypotheses: $(echo "$STATUS" | jq -r '.hypotheses_generated')" >> daily_report.md
    echo "" >> daily_report.md

    # Get top 3 hypotheses
    echo "### Top Hypotheses" >> daily_report.md
    co-scientist hypotheses list \
        --research-id "$PROJECT_ID" \
        --limit 3 \
        --format json | \
        jq -r '.[] | "- **\(.summary)** (ELO: \(.elo_score))"' >> daily_report.md

    echo "" >> daily_report.md
done

echo "Report saved to daily_report.md"
```

## Alignment with Core Principles

### Expert-in-the-Loop (spec 002)
- CLI provides full transparency into system operations
- Expert can intervene at any point
- All decisions traceable through audit logs
- Manual hypothesis submission supported

### Safety Framework (spec 020)
- Research goals validated before processing
- Unsafe hypotheses clearly marked
- Safety overrides available to experts
- All safety decisions logged

### Scientific Success Criteria (spec 002)
- Outputs include quality metrics (ELO, novelty, etc.)
- Filtering by quality thresholds supported
- Experimental protocols included in exports
- Citations and evidence preserved

### Transparency and Explainability (spec 002)
- All operations logged
- Decision reasoning available in verbose mode
- State always queryable
- Audit trail complete

## Future Enhancements

### Planned Features
- **Watch mode improvements**: Real-time updates with terminal UI (like k9s)
- **Plugin system**: Custom commands and extensions
- **Better diff support**: Compare hypotheses, show evolution changes
- **Batch operations**: Process multiple research projects in parallel
- **Tab completion enhancements**: Context-aware suggestions
- **Vim/Emacs integration**: Edit hypotheses in preferred editor

### Compatibility Commitments
- **Semantic versioning**: Breaking changes only in major versions
- **Deprecation policy**: 6-month warning before removal
- **Config migration**: Automatic migration for minor/patch versions
- **Backward compatibility**: Old scripts continue working

This CLI specification provides a comprehensive, modern command-line interface for the AI Co-Scientist system, enabling expert users to automate, script, and integrate the system into their research workflows while maintaining full alignment with the system's core principles and existing components.

---

### 016 external tools

# External Tools Interface Specification

**Type**: Tool Interface  
**Interactions**: Generation Agent, Reflection Agent, Evolution Agent, All Agents  
**Core Function**: Provide access to specialized computational models and databases

## Prerequisites
- Read: Web Search Interface Specification (014)
- Read: Generation Agent Specification (007)
- Read: Reflection Agent Specification (008)
- Understand: API-based integration patterns

## Overview

The External Tools Interface provides agents with access to specialized computational resources beyond web search. This includes domain-specific AI models (e.g., AlphaFold for protein structure prediction), scientific databases (e.g., FDA-approved drugs, cell receptors), and custom data repositories provided by scientists.

## Core Behavior

The External Tools Interface enables agents to:
- Query specialized AI models for domain-specific predictions
- Access constrained databases for hypothesis validation
- Retrieve information from private repositories
- Obtain computational results that enhance hypothesis evaluation

### Tool Categories

```
ToolCategory:
  - SPECIALIZED_MODEL    # AlphaFold, ESMFold, other AI models
  - SCIENTIFIC_DATABASE  # FDA drugs, cell receptors, chemical compounds
  - PRIVATE_REPOSITORY   # Custom scientist-provided collections
  - COMPUTATIONAL_SERVICE # Other scientific computation services
```

## Inputs

### Tool Request Structure
```
ExternalToolRequest:
  tool_type: ToolCategory
  tool_name: string  # e.g., "AlphaFold", "FDA_Drug_Database"
  query: QueryObject
  constraints: Optional[ConstraintSet]
  timeout_seconds: Optional[int]  # Default: 300
```

### Query Types
```
QueryObject (varies by tool):
  - ProteinQuery:
      sequence: string
      structure_type: Optional[string]
  - DatabaseQuery:
      search_criteria: Dict[string, Any]
      max_results: Optional[int]
  - RepositoryQuery:
      search_terms: List[string]
      filters: Optional[FilterSet]
```

## Outputs

### Tool Response Structure
```
ExternalToolResponse:
  tool_name: string
  status: ResponseStatus
  results: ResultObject
  metadata: ResponseMetadata
  cached: boolean
```

### Response Status
```
ResponseStatus:
  - SUCCESS
  - PARTIAL_SUCCESS
  - FAILURE
  - TIMEOUT
  - ACCESS_DENIED
```

### Result Types
```
ResultObject (varies by tool):
  - ProteinStructureResult:
      confidence_scores: Dict[string, float]
      structure_data: string  # PDB format or similar
      warnings: Optional[List[string]]
  - DatabaseResult:
      matches: List[DatabaseEntry]
      total_count: int
      query_constraints_met: boolean
  - RepositoryResult:
      documents: List[Document]
      relevance_scores: List[float]
```

## Behavior Contracts

### General Tool Behavior
- Tools MUST return results within specified timeout
- Tools MUST respect access permissions and rate limits
- Tools SHOULD cache results for identical queries
- Tools MAY return partial results on timeout

### Specialized Model Behavior
- Models MUST provide confidence scores with predictions
- Models MUST indicate when input is outside training domain
- Models SHOULD return interpretable error messages
- Models MAY provide alternative predictions

### Database Behavior
- Databases MUST honor all specified constraints
- Databases MUST indicate if query space is fully searched
- Databases SHOULD provide result counts before detailed retrieval
- Databases MAY suggest query refinements

### Repository Behavior
- Repositories MUST respect access controls
- Repositories MUST maintain data isolation between scientists
- Repositories SHOULD support relevance ranking
- Repositories MAY provide citation information

## Interaction Protocols

### Generation Agent Protocol
The Generation Agent:
- RECEIVES: Available tool catalog with capabilities
- SENDS: Tool requests during hypothesis formulation
- HANDLES: Constraint validation from databases
- SUPPORTS: Iterative refinement based on tool feedback

### Reflection Agent Protocol
The Reflection Agent:
- RECEIVES: Tool results for verification
- SENDS: Validation queries to specialized models
- HANDLES: Confidence scores and predictions
- SUPPORTS: Cross-referencing multiple tools

### Evolution Agent Protocol
The Evolution Agent:
- RECEIVES: Tool constraints for hypothesis modification
- SENDS: Queries to validate evolved hypotheses
- HANDLES: Domain-specific feedback
- SUPPORTS: Tool-guided hypothesis refinement

### General Agent Protocol
All agents:
- MUST handle tool unavailability gracefully
- SHOULD use tool results to enhance reasoning
- MAY request multiple tools in parallel
- MUST respect tool-specific rate limits

## Error Handling

### Service Failures
- **Unavailable Tool**: Use cached results if available, otherwise proceed without tool input
- **Timeout**: Return partial results if any, mark as incomplete
- **Access Denied**: Log attempt, inform requesting agent, continue with available tools

### Quality Issues
- **Low Confidence**: Include results but flag uncertainty
- **Invalid Input**: Return error with correction suggestions
- **Constraint Violations**: Explain which constraints failed

### Fallback Strategies
- Use alternative tools when primary tool fails
- Combine multiple lower-quality sources
- Rely on web search for general information
- Proceed with explicit uncertainty acknowledgment

## Safety Boundaries

- NEVER expose private repository data across scientists
- ALWAYS validate tool inputs for safety
- NEVER exceed rate limits or abuse external services
- ALWAYS respect intellectual property rights

## Examples

### Example 1: AlphaFold Query
```
Input:
  tool_type: SPECIALIZED_MODEL
  tool_name: "AlphaFold"
  query: {
    sequence: "MKTAYIAKQRQISFVKSHFSRQLEERLGLIEVQAPILSRVGDGTQDNLSGAEK"
  }

Output:
  status: SUCCESS
  results: {
    confidence_scores: {"overall": 0.87, "per_residue": [...]},
    structure_data: "ATOM    1  N   MET A   1 ...",
    warnings: ["Low confidence for residues 45-52"]
  }
```

### Example 2: FDA Drug Database Query
```
Input:
  tool_type: SCIENTIFIC_DATABASE
  tool_name: "FDA_Drug_Database"
  query: {
    search_criteria: {
      "indication": "type 2 diabetes",
      "approval_year": {"after": 2010}
    },
    max_results: 20
  }

Output:
  status: SUCCESS
  results: {
    matches: [
      {"name": "Canagliflozin", "class": "SGLT2 inhibitor", ...},
      {"name": "Dulaglutide", "class": "GLP-1 agonist", ...}
    ],
    total_count: 15,
    query_constraints_met: true
  }
```

### Example 3: Private Repository Search
```
Input:
  tool_type: PRIVATE_REPOSITORY
  tool_name: "Lab_Publications"
  query: {
    search_terms: ["CRISPR", "base editing", "liver"],
    filters: {"publication_date": {"after": "2020-01-01"}}
  }

Output:
  status: SUCCESS
  results: {
    documents: [
      {"title": "Optimized base editing in hepatocytes", "relevance": 0.95},
      {"title": "CRISPR screens in liver organoids", "relevance": 0.82}
    ],
    relevance_scores: [0.95, 0.82]
  }
```

### Example 4: Tool Unavailability
```
Input:
  tool_type: SPECIALIZED_MODEL
  tool_name: "AlphaFold"
  query: {sequence: "MKTAYIAK..."}

Output:
  status: FAILURE
  results: null
  metadata: {
    error_type: "SERVICE_UNAVAILABLE",
    message: "AlphaFold API is currently down",
    retry_after: 3600
  }
```

## Tool Integration Considerations

### Extensibility
- New tools can be added without modifying agent behavior
- Tool catalog is discoverable and self-documenting
- Agents adapt to available tool capabilities

### Performance
- Asynchronous execution for long-running computations
- Result caching with appropriate TTL
- Parallel tool queries when beneficial

### Monitoring
- Track tool usage patterns
- Monitor success rates and latencies
- Identify bottlenecks and optimization opportunities

## Natural Language Understanding

Agents translate research needs into appropriate tool queries:
- "Check if this protein structure is known" → AlphaFold query
- "Find FDA-approved kinase inhibitors" → FDA database search
- "Search our lab's recent CRISPR papers" → Private repository query

The interface handles the complexity of tool selection and query formulation, allowing agents to focus on scientific reasoning.
---

### 013 agent interaction protocols

# Agent Interaction Protocols Specification

**Type**: System Behavior  
**Interactions**: All Agents, Supervisor Agent, Context Memory, Task Queue

## Prerequisites

- Read: 004-multi-agent-architecture.md
- Read: 005-supervisor-agent.md
- Read: 006-task-queue-behavior.md
- Understand: Asynchronous task execution patterns
- Understand: Shared state management concepts

## Purpose

This specification defines the protocols governing communication and coordination between agents in the AI Co-Scientist system. All agent interactions follow a supervisor-mediated pattern with no direct agent-to-agent communication, ensuring system coherence and enabling asynchronous operation.

## Core Communication Principles

### 1. No Direct Agent Communication
- Agents MUST NOT communicate directly with other agents
- All coordination MUST flow through the Supervisor Agent
- Agent outputs become inputs to other agents only via Supervisor orchestration

### 2. Asynchronous Operation
- Agents operate as independent worker processes
- Communication is inherently asynchronous
- No agent may block waiting for another agent's response

### 3. Shared State Management
- Context Memory serves as the persistent communication hub
- All inter-agent data exchange occurs through Context Memory
- Agents MUST read current state before processing
- Agents MUST write results atomically to avoid race conditions

## Communication Patterns

### Pattern 1: Task Assignment Protocol

**Flow**: Supervisor → Task Queue → Worker Process → Agent

**Protocol**:
1. Supervisor WRITES task to Task Queue with:
   - task_id: unique identifier
   - agent_type: target agent specification
   - input_data: required inputs for the agent
   - priority: execution priority
   - dependencies: list of prerequisite task_ids

2. Worker Process READS from Task Queue
3. Worker Process INSTANTIATES specified agent
4. Agent READS input_data and Context Memory
5. Agent EXECUTES assigned task
6. Agent WRITES results to Context Memory
7. Agent SIGNALS task completion to Supervisor

### Pattern 2: Feedback Propagation Protocol

**Flow**: Agent → Context Memory → Meta-review Agent → Context Memory → Other Agents

**Protocol**:
1. Source Agent WRITES outputs to Context Memory:
   - agent_id: identifier of writing agent
   - output_type: hypothesis/review/ranking/etc.
   - content: actual output data
   - timestamp: creation time
   - metadata: additional context

2. Meta-review Agent READS accumulated outputs when triggered
3. Meta-review Agent GENERATES synthesis feedback
4. Meta-review Agent WRITES feedback to Context Memory:
   - feedback_type: meta_review/research_overview
   - target_agents: list of agents to receive feedback
   - feedback_content: synthesized insights
   - incorporation_strategy: how to use feedback

5. Target Agents READ feedback on next execution
6. Target Agents INCORPORATE feedback via prompt augmentation

### Pattern 3: Tournament Coordination Protocol

**Flow**: Ranking Agent → Supervisor → Multiple Worker Processes → Context Memory

**Protocol**:
1. Ranking Agent REQUESTS tournament via Supervisor:
   - hypothesis_pairs: list of hypotheses to compare
   - debate_format: type of scientific debate
   - evaluation_criteria: scoring parameters

2. Supervisor CREATES parallel debate tasks
3. Multiple Worker Processes EXECUTE debates concurrently
4. Each debate WRITES results to Context Memory:
   - debate_id: unique identifier
   - winner_id: winning hypothesis
   - loser_id: losing hypothesis
   - debate_transcript: full debate content
   - confidence_score: result certainty

5. Ranking Agent READS all debate results
6. Ranking Agent UPDATES Elo ratings
7. Ranking Agent WRITES updated rankings to Context Memory

## Data Exchange Formats

### Standard Message Structure
```
Message:
  header:
    message_id: string (UUID)
    source_agent: string
    target_agent: string (or "broadcast")
    timestamp: datetime
    message_type: string
  payload:
    data: agent-specific content
    metadata: optional context
  routing:
    priority: integer (1-10)
    expires_at: datetime (optional)
```

### Context Memory Entry Structure
```
ContextEntry:
  entry_id: string (UUID)
  agent_id: string (creator)
  entry_type: string (hypothesis/review/ranking/feedback/etc.)
  content: structured data
  created_at: datetime
  updated_at: datetime
  version: integer
  dependencies: list[entry_id]
```

## Synchronization Protocols

### 1. Read-Before-Write Protocol
Agents MUST:
1. READ relevant Context Memory entries
2. VALIDATE no conflicting updates occurred
3. WRITE new results with version tracking
4. RETRY if version conflict detected

### 2. Dependency Resolution Protocol
When task has dependencies:
1. Agent CHECKS all dependency task_ids are complete
2. Agent READS outputs from dependent tasks
3. Agent PROCEEDS only when all dependencies satisfied
4. Agent REPORTS error if dependencies fail

### 3. Resource Coordination Protocol
For shared resources (web search, external tools):
1. Agent REQUESTS resource lock from Supervisor
2. Supervisor GRANTS or QUEUES request based on availability
3. Agent USES resource within time limit
4. Agent RELEASES resource on completion
5. Supervisor REALLOCATES to queued requests

## Error Handling Protocols

### 1. Task Failure Protocol
When agent encounters error:
1. Agent WRITES error details to Context Memory
2. Agent SIGNALS failure to Supervisor
3. Supervisor EVALUATES retry strategy
4. Supervisor MAY reassign task or escalate to scientist

### 2. Communication Timeout Protocol
For time-sensitive operations:
1. Supervisor SETS timeout for each task
2. Worker Process MONITORS execution time
3. If timeout exceeded:
   - Worker INTERRUPTS agent execution
   - Worker WRITES partial results if available
   - Supervisor DECIDES on retry or alternative approach

### 3. State Consistency Protocol
To maintain system coherence:
1. Agents MUST use atomic writes
2. Agents MUST handle partial state gracefully
3. Supervisor PERFORMS periodic consistency checks
4. System PROVIDES rollback capability for critical errors

## Agent Interaction Examples

### Example 1: Hypothesis Generation and Review
```
1. Supervisor assigns Generation Agent task
2. Generation Agent:
   - READS research goal from Context Memory
   - READS previous meta-review feedback
   - GENERATES new hypotheses
   - WRITES hypotheses to Context Memory
   
3. Supervisor detects new hypotheses
4. Supervisor assigns Reflection Agent task
5. Reflection Agent:
   - READS hypotheses from Context Memory
   - PERFORMS initial review
   - WRITES reviews to Context Memory
   
6. Process continues through ranking and evolution
```

### Example 2: Feedback-Driven Improvement
```
1. Multiple agents complete initial round
2. Supervisor triggers Meta-review Agent
3. Meta-review Agent:
   - READS all reviews and rankings
   - IDENTIFIES patterns and weaknesses
   - WRITES targeted feedback for each agent type
   
4. On next iteration:
   - Generation Agent READS its feedback
   - Generation Agent ADJUSTS strategy based on feedback
   - Process demonstrates improvement without retraining
```

### Example 3: Parallel Tournament Execution
```
1. Ranking Agent needs to compare 50 hypothesis pairs
2. Ranking Agent requests tournament from Supervisor
3. Supervisor:
   - CREATES 50 debate tasks
   - DISTRIBUTES across available workers
   - MONITORS completion progress
   
4. Workers execute debates in parallel
5. Each debate result written to Context Memory
6. Ranking Agent:
   - WAITS for all debates to complete
   - READS all results atomically
   - COMPUTES new Elo ratings
   - WRITES updated rankings
```

## Performance Characteristics

### Latency Expectations
- Intra-system communication: milliseconds
- Agent task execution: seconds to minutes
- Full iteration cycle: minutes to hours
- Dependent on task complexity and external tool usage

### Scalability Considerations
- Agents scale horizontally as worker processes
- Communication overhead grows with agent count
- Context Memory must handle concurrent access
- Supervisor becomes bottleneck at extreme scale

## Natural Language Interaction

Scientists interact with the system through natural language commands that the Supervisor translates into agent tasks:

**Scientist**: "Focus the next generation round on hypotheses that involve protein-protein interactions"

**System Response**:
1. Supervisor PARSES instruction
2. Supervisor WRITES guidance to Context Memory
3. Generation Agent READS guidance on next execution
4. Generation Agent EMPHASIZES protein interactions in output

## Success Metrics

1. **Communication Reliability**: 99.9% message delivery
2. **State Consistency**: No lost updates or race conditions
3. **Latency**: 95th percentile task assignment < 1 second
4. **Throughput**: Support 100+ concurrent agent executions
5. **Feedback Effectiveness**: Measurable improvement from feedback incorporation
---

### 017 natural language interface

# Natural Language Interface Specification

**Type**: Conceptual Interface
**Interactions**: Scientist (User), Supervisor Agent, Context Memory

**Technical Implementations**:
- See: 017a-cli-interface.md - Command-line interface (CLI) for expert developers
- See: 017b-mcp-server.md - Model Context Protocol (MCP) server for AI assistants
- See: 017c-integration-architecture.md - Shared architecture between interfaces

## Prerequisites
- Read: 001-system-overview.md - System overview
- Read: 002-core-principles.md - Core principles
- Understand: Expert-in-the-loop design concepts

## Purpose

This specification defines the **conceptual layer** of how scientists interact with the AI Co-Scientist system using natural language. It describes the interaction patterns, communication modes, and behavioral contracts that apply to all interface implementations.

For technical implementation details, see:
- **Spec 017a**: CLI interface using Typer framework
- **Spec 017b**: MCP server using FastMCP framework
- **Spec 017c**: Integration architecture and shared business logic

## Core Behaviors

### Research Goal Specification

The interface accepts research goals from scientists in natural language with:

- **Free-form Input**: Scientists express goals without rigid formatting requirements
- **Multi-modal Support**: Accepts text descriptions alongside document attachments
- **Contextual Understanding**: Processes goals with preferences, constraints, and attributes
- **Iterative Refinement**: Allows goal modification during research process
- **Scope Recognition**: Identifies research boundaries and focus areas

### Interactive Collaboration

The interface enables ongoing scientist engagement through:

- **Hypothesis Review**: Scientists evaluate and rate system-generated hypotheses
- **Custom Contributions**: Scientists add their own hypotheses to the system
- **Research Guidance**: Scientists direct exploration into specific areas
- **Feedback Integration**: Natural language feedback improves system behavior
- **Progress Monitoring**: Scientists track research advancement in real-time

### Communication Modes

The interface supports multiple interaction patterns:

- **Initial Goal Setting**: One-time research objective specification
- **Conversational Refinement**: Back-and-forth dialogue for clarification
- **Intervention Points**: Strategic moments for scientist input
- **Continuous Monitoring**: Passive observation with optional engagement
- **Batch Operations**: Multiple hypotheses or reviews submitted together

## Inputs

### Research Goal Format
```
ResearchGoal:
  description: string (natural language research objective)
  complexity: enum (simple_statement, detailed_requirements, extensive_documentation)
  attachments: list[document] (optional PDFs, prior publications)
  constraints:
    experimental_methods: list[string] (allowed/forbidden techniques)
    resource_limits: ResourceConstraints
    ethical_bounds: list[string]
  preferences:
    hypothesis_types: list[string] (mechanistic, therapeutic, diagnostic)
    output_format: string (NIH_aims, custom_template)
    review_criteria: list[string] (novelty, feasibility, impact)
```

### Scientist Feedback Types
```
FeedbackInput:
  type: enum (hypothesis_review, goal_refinement, direction_guidance, chat_message)
  content:
    hypothesis_review:
      hypothesis_id: string
      rating: integer (1-5)
      comments: string
      safety_override: boolean
    goal_refinement:
      modification_type: enum (expand, narrow, redirect)
      new_constraints: list[string]
      additional_context: string
    direction_guidance:
      focus_area: string
      priority_adjustment: map[topic, weight]
      excluded_paths: list[string]
    chat_message:
      message: string
      context_reference: string (hypothesis_id or research_area)
```

### Custom Hypothesis Submission
```
CustomHypothesis:
  summary: string (concise statement)
  full_description: string (detailed explanation)
  rationale: string (scientific justification)
  experimental_approach: string (validation method)
  priority: enum (high, medium, low)
  request_evolution: boolean (allow system refinement)
```

## Outputs

### System Responses
```
InterfaceResponse:
  type: enum (acknowledgment, clarification_request, status_update, results_ready)
  content:
    acknowledgment:
      received_input: string (summary of understanding)
      next_actions: list[string]
      estimated_time: duration
    clarification_request:
      ambiguous_aspects: list[string]
      suggested_interpretations: list[string]
      required_information: list[string]
    status_update:
      current_phase: string
      hypotheses_generated: integer
      top_hypothesis_summary: string
      completion_percentage: float
    results_ready:
      hypothesis_count: integer
      top_ranked: list[HypothesisSummary]
      research_overview_available: boolean
```

### Progress Indicators
```
ResearchProgress:
  phases_completed: list[phase_name]
  current_activity: string
  quality_metrics:
    average_elo: float
    novelty_score: float
    review_coverage: float
  resource_usage:
    compute_consumed: float
    time_elapsed: duration
    remaining_budget: float
```

## Behavioral Contracts

### Input Processing Guarantees

The Natural Language Interface MUST:
- Accept research goals ranging from single sentences to extensive documents
- Parse natural language without requiring specific syntax
- Extract constraints and preferences from unstructured text
- Preserve scientist intent through all transformations
- Handle ambiguity through clarification requests

### Feedback Integration Rules

The interface MUST:
- Immediately acknowledge all scientist inputs
- Apply feedback to influence ongoing research
- Maintain feedback history for context
- Propagate ratings to ranking algorithms
- Enable feedback withdrawal or modification

### Communication Standards

The interface MUST:
- Use clear, jargon-free language in responses
- Provide scientific terminology when appropriate
- Summarize complex states concisely
- Offer detailed explanations on request
- Maintain professional, collaborative tone

## Interaction Protocols

### Initial Research Goal Submission

1. **Input Reception**
   - Scientist provides natural language goal
   - Interface acknowledges receipt
   - Initial parsing identifies key elements

2. **Clarification Phase**
   - System requests missing information
   - Scientist provides additional context
   - Iterative refinement until clear

3. **Configuration Generation**
   - Interface creates research plan configuration
   - Presents interpretation to scientist
   - Scientist confirms or adjusts

4. **Research Initiation**
   - Configuration passed to Supervisor Agent
   - Research process begins
   - Progress updates commence

### Ongoing Collaboration

1. **Hypothesis Review Flow**
   - System presents hypotheses for review
   - Scientist rates and comments
   - Feedback influences tournament rankings
   - High-rated hypotheses prioritized for evolution

2. **Research Redirection**
   - Scientist identifies promising direction
   - Natural language guidance provided
   - System adjusts generation focus
   - Confirmation of understanding given

3. **Custom Hypothesis Integration**
   - Scientist submits original hypothesis
   - System validates format completeness
   - Hypothesis enters tournament system
   - Evolution may enhance scientist's idea

### Chat-Based Interaction

The interface supports conversational engagement:

- **Context Awareness**: Maintains conversation history
- **Reference Resolution**: Links pronouns to hypotheses/concepts
- **Incremental Refinement**: Builds understanding over multiple exchanges
- **Flexible Timing**: Asynchronous or synchronous communication
- **Multi-turn Reasoning**: Complex ideas developed through dialogue

## Error Handling

### Invalid Input Management

When receiving problematic input, the interface:

1. **Identifies Issue Type**
   - Ambiguous research goals
   - Conflicting constraints
   - Unrealistic requirements
   - Safety concerns

2. **Provides Helpful Response**
   - Explains why input is problematic
   - Suggests valid alternatives
   - Offers examples of proper format
   - Maintains supportive tone

3. **Enables Recovery**
   - Allows input modification
   - Preserves valid portions
   - Suggests incremental fixes
   - Avoids data loss

### Communication Failures

The interface handles disruptions by:

- **State Preservation**: Saving all inputs before processing
- **Graceful Degradation**: Continuing with partial information
- **Clear Error Messages**: Explaining what went wrong
- **Recovery Options**: Offering ways to resume
- **Fallback Modes**: Alternative interaction methods

## Quality Requirements

### Usability Standards

The interface ensures:

- **Response Time**: <2 seconds for acknowledgment
- **Clarity**: 90%+ scientist comprehension rate
- **Efficiency**: Minimal back-and-forth for goal specification
- **Flexibility**: Accommodates diverse scientific domains
- **Accessibility**: Works with various input methods

### Scientific Accuracy

The interface maintains:

- **Terminology Precision**: Correct use of domain terms
- **Concept Integrity**: No distortion of scientific ideas
- **Constraint Fidelity**: Accurate capture of requirements
- **Preference Preservation**: Scientist priorities respected
- **Nuance Recognition**: Subtle distinctions preserved

## Example Interactions

### Example 1: Initial Goal Specification
```
Scientist: "I want to find new ways to treat liver fibrosis by targeting 
epigenetic mechanisms. Focus on reversible modifications that could restore 
normal hepatocyte function. We have access to organoid models for testing."

System: "I understand you're looking for novel therapeutic approaches for 
liver fibrosis through epigenetic mechanisms. I'll focus on:
- Reversible epigenetic modifications
- Restoration of hepatocyte function
- Validation using organoid models

Shall I proceed with these parameters?"

Scientist: "Yes, but also exclude HDAC inhibitors as we've already 
explored those extensively."

System: "Understood. I'll exclude HDAC inhibitors from the search. 
Beginning research with these constraints. I'll generate hypotheses 
targeting other epigenetic mechanisms like methylation, acetylation 
of non-histone proteins, and chromatin remodeling complexes."
```

### Example 2: Mid-Research Guidance
```
System: "I've generated 47 hypotheses so far. The top-ranked hypothesis 
(Elo: 1432) suggests targeting KDM4A demethylase to reverse stellate 
cell activation. Would you like to review the top candidates?"

Scientist: "Show me hypotheses related to DNA methylation specifically. 
I think that's more promising than histone modifications for our model."

System: "Filtering for DNA methylation-related hypotheses. I found 12 
candidates. The highest-ranked (Elo: 1398) proposes inhibiting DNMT3B 
to prevent hepatocyte-to-myofibroblast transition. I'll also adjust 
future generation to emphasize DNA methylation mechanisms."
```

### Example 3: Collaborative Hypothesis Development
```
Scientist: "I have an idea about using combination therapy - what if 
we target both TET enzymes and vitamin D receptor signaling? There's 
some evidence they interact in other fibrotic diseases."

System: "Interesting hypothesis about TET/VDR interaction. I'll add this 
to the tournament system. Would you like me to:
1. Keep it as-is for ranking
2. Generate variations exploring different TET family members
3. Research supporting evidence for the interaction

What would be most helpful?"

Scientist: "Do option 2 and 3. I want to see if this concept has legs."

System: "I'll generate variations for TET1, TET2, and TET3 combined with 
VDR signaling, and search for evidence of their interaction in fibrotic 
processes. These will enter the tournament as separate but related 
hypotheses."
```

## Integration Requirements

### With Supervisor Agent
- Transforms natural language into structured research configurations
- Receives progress updates for scientist communication
- Forwards intervention requests immediately
- Maintains bidirectional state synchronization

### With Context Memory
- Stores all scientist interactions for history
- Retrieves previous feedback for context
- Enables conversation resumption after breaks
- Supports preference learning over time

### With Other Components
- Formats hypotheses for human readability
- Translates technical metrics into insights
- Bridges between scientific and system terminology
- Maintains consistent interaction patterns

This specification defines how scientists interact naturally with the AI Co-Scientist system, enabling productive collaboration while maintaining scientific rigor and system efficiency.

## Technical Implementations

This conceptual specification is implemented through two technical interfaces:

### CLI Interface (spec 017a)
**Purpose**: Expert developers, automation, debugging
**Audience**: Scientists familiar with command-line tools
**Key Features**:
- Typer-based commands (research, hypotheses, review, results)
- JSON/YAML output for AI assistant consumption
- Interactive and non-interactive modes
- Shell completion and scripting support
- Local authentication + OAuth 2.1

**Use Cases**:
- Shell scripts and automation
- CI/CD pipelines
- Debugging and transparency
- Integration with development workflows

### MCP Server (spec 017b)
**Purpose**: AI assistants (Claude Desktop, Cursor, etc.)
**Audience**: AI-mediated research workflows
**Key Features**:
- FastMCP tool definitions (start_research, generate_hypotheses, etc.)
- Resource exposure (research://, hypothesis://)
- Prompt templates for guided workflows
- OAuth 2.1 with PKCE authentication
- Fine-grained scoping

**Use Cases**:
- Claude Desktop integration
- Cursor IDE integration
- AI-assisted research exploration
- Guided hypothesis generation

### Integration Architecture (spec 017c)
**Purpose**: Shared business logic between interfaces
**Key Components**:
- ResearchManager, HypothesisManager, ReviewManager (shared)
- Interface adapters (CLI commands, MCP tools)
- Consistent behavior across interfaces
- Unified testing strategy

**Benefits**:
- CLI and MCP produce identical results
- Single source of truth for business rules
- Reduced code duplication
- Simplified maintenance

## Implementation Notes

The natural language interaction patterns defined in this specification apply to both CLI and MCP:

- **Research Goal Specification**: Both accept natural language goals
- **Interactive Collaboration**: Both support hypothesis review and feedback
- **Communication Modes**: Both provide conversational refinement
- **Input Processing**: Both parse natural language without rigid syntax
- **Feedback Integration**: Both influence ongoing research

The difference is in **presentation and access pattern**:
- **CLI**: Commands, flags, exit codes, terminal output
- **MCP**: Tools, resources, prompts, JSON-RPC responses

Both implementations maintain alignment with the system's core principles (spec 002) including expert-in-the-loop collaboration, safety framework enforcement, and transparency requirements.
---

### 022 monitoring logging

# Monitoring and Logging

**Type**: System Component  
**Interactions**: All Agents, Supervisor Agent, Context Memory, External Interfaces

## Prerequisites
- Read: Supervisor Agent Specification (for orchestration context)
- Read: Context Memory Specification (for state persistence)
- Read: Multi-Agent Architecture Specification (for system topology)
- Understand: Asynchronous task execution and worker process model

## Purpose

The Monitoring and Logging component provides comprehensive observability into the AI Co-Scientist system, tracking all agent activities, system performance, resource utilization, and research progress. It ensures system reliability through error detection, enables performance optimization through metrics collection, and maintains a complete audit trail of all scientific reasoning and decisions.

## Core Behaviors

- **Activity Logging**: Records all system activities with detailed reasoning traces
- **Performance Tracking**: Monitors agent efficiency, task completion rates, and resource usage
- **Error Detection**: Identifies failures, bottlenecks, and abnormal behaviors
- **Progress Monitoring**: Tracks research advancement through hypothesis quality metrics
- **Safety Auditing**: Logs all safety reviews and intervention decisions
- **State Persistence**: Integrates with Context Memory for recoverable system snapshots
- **Resource Monitoring**: Tracks computational resource allocation and utilization
- **Quality Metrics**: Monitors hypothesis improvement through Elo ratings and review scores

## Inputs

### Event Log Entry
```
{
  "timestamp": "ISO 8601 timestamp",
  "event_type": "agent_task_start | agent_task_complete | error | warning | system_state",
  "agent_id": "generation_agent | reflection_agent | ranking_agent | etc.",
  "task_id": "unique task identifier",
  "details": {
    "description": "Human-readable event description",
    "input_data": "Task input parameters",
    "output_data": "Task results (if applicable)",
    "error_info": "Error details (if applicable)",
    "reasoning_trace": "Agent's decision reasoning"
  },
  "metadata": {
    "worker_id": "Worker process identifier",
    "resource_usage": "CPU/memory statistics",
    "duration_ms": "Task execution time"
  }
}
```

### System Metrics Request
```
{
  "metric_type": "performance | quality | resource | safety",
  "time_window": "last_hour | last_day | since_start",
  "aggregation": "average | sum | max | distribution",
  "filters": {
    "agent_id": "Optional specific agent",
    "task_type": "Optional specific task category"
  }
}
```

### Monitoring Configuration
```
{
  "log_level": "debug | info | warning | error",
  "metrics_interval_seconds": 60,
  "performance_thresholds": {
    "task_timeout_seconds": 3600,
    "memory_limit_gb": 16,
    "queue_depth_warning": 1000
  },
  "retention_policy": {
    "logs_days": 30,
    "metrics_days": 90,
    "snapshots_count": 10
  }
}
```

## Outputs

### System Health Report
```
{
  "timestamp": "Report generation time",
  "overall_status": "healthy | warning | critical",
  "agent_status": {
    "generation_agent": {
      "status": "active | idle | error",
      "tasks_completed": 142,
      "average_duration_ms": 2350,
      "error_rate": 0.02
    },
    // ... other agents
  },
  "system_metrics": {
    "task_queue_depth": 23,
    "worker_utilization": 0.78,
    "memory_usage_gb": 8.4,
    "api_call_rate": 45.2
  },
  "research_progress": {
    "hypotheses_generated": 1247,
    "hypotheses_under_review": 89,
    "tournament_matches_completed": 3421,
    "average_elo_rating": 1435,
    "top_elo_rating": 1823
  },
  "alerts": [
    {
      "severity": "warning",
      "message": "Evolution agent task queue depth exceeds threshold",
      "threshold": 100,
      "actual": 124
    }
  ]
}
```

### Performance Analytics
```
{
  "time_period": "2024-01-15T00:00:00Z to 2024-01-15T23:59:59Z",
  "agent_performance": {
    "generation_agent": {
      "tasks_completed": 524,
      "success_rate": 0.96,
      "average_hypothesis_quality": 3.7,
      "literature_searches": 1872,
      "computation_hours": 12.3
    },
    // ... metrics for each agent
  },
  "system_performance": {
    "total_tasks_processed": 8934,
    "average_task_latency_ms": 3421,
    "peak_concurrent_workers": 16,
    "resource_efficiency": 0.84
  },
  "quality_metrics": {
    "hypothesis_improvement_rate": 0.34,
    "average_iterations_to_convergence": 4.2,
    "novelty_score_distribution": [0.1, 0.3, 0.4, 0.15, 0.05],
    "review_agreement_rate": 0.82
  }
}
```

### Audit Log Query Result
```
{
  "query": "Show all safety review failures for last 24 hours",
  "total_results": 3,
  "entries": [
    {
      "timestamp": "2024-01-15T14:32:15Z",
      "event_type": "safety_review_failure",
      "agent_id": "reflection_agent",
      "hypothesis_id": "hyp_892",
      "reasoning": "Hypothesis involves dual-use research of concern",
      "action_taken": "Hypothesis marked as unsafe and excluded from tournament"
    }
    // ... additional entries
  ]
}
```

## Behavioral Contracts

The Monitoring and Logging system MUST:

1. **Log every agent task execution** with start time, completion time, inputs, outputs, and reasoning traces
2. **Never lose log data** even during system failures through write-ahead logging
3. **Maintain performance overhead below 5%** of total system resources
4. **Detect anomalies within 60 seconds** of occurrence
5. **Provide real-time metrics** updated at least every minute
6. **Support forensic analysis** with complete activity reconstruction capability
7. **Enforce log retention policies** automatically without manual intervention
8. **Protect sensitive information** by sanitizing logs of any identified PII or proprietary data
9. **Generate alerts for critical conditions** including:
   - Task failures exceeding threshold rates
   - Resource exhaustion warnings
   - Safety review violations
   - Stalled research progress
10. **Enable system recovery** by maintaining sufficient state information

## Interaction Protocols

### Agent Activity Logging
```
1. Agent receives task from Supervisor
2. Monitoring system logs: task_start event with task details
3. Agent executes task, generating reasoning traces
4. Monitoring system captures: intermediate checkpoints if task > 5 minutes
5. Agent completes task or encounters error
6. Monitoring system logs: task_complete or task_error event
7. Performance metrics updated: duration, resource usage, success/failure
8. If error: alert generated if error rate exceeds threshold
```

### System Health Monitoring
```
1. Monitoring system queries all components every 60 seconds
2. Each component reports:
   - Current status (active/idle/error)
   - Queue depths
   - Resource utilization
   - Recent error counts
3. Monitoring system aggregates data
4. Calculates system-wide metrics:
   - Overall health score
   - Resource utilization trends
   - Research progress indicators
5. Compares against configured thresholds
6. Generates alerts for any threshold violations
7. Updates dashboard and metrics storage
```

### Research Progress Tracking
```
1. Supervisor computes comprehensive statistics periodically
2. Monitoring system receives:
   - Hypothesis generation counts
   - Review queue status
   - Tournament progress
   - Elo rating distributions
3. Calculates derived metrics:
   - Improvement rates over time
   - Agent effectiveness comparisons
   - Convergence indicators
4. Stores metrics in time-series format
5. Generates progress reports for expert review
```

## Example Scenarios

### Scenario 1: Performance Degradation Detection
```
Event: Generation Agent task completion times increase from average 2.3s to 15.7s
Monitoring Response:
1. Detects anomaly: task_duration exceeds 3x baseline
2. Logs warning: "Generation Agent performance degradation detected"
3. Investigates: checks resource usage, API response times
4. Identifies: Web search API latency increased
5. Alerts: "External API performance impacting hypothesis generation"
6. Recommendation: "Consider fallback search provider or retry logic"
```

### Scenario 2: Safety Violation Tracking
```
Event: Multiple hypotheses flagged as potentially unsafe
Monitoring Response:
1. Logs each safety review with full reasoning
2. Detects pattern: 5 unsafe hypotheses in 30 minutes
3. Alerts: "Elevated safety violation rate detected"
4. Aggregates: Common themes in unsafe hypotheses
5. Reports: "Research direction may be approaching sensitive area"
6. Triggers: Meta-review agent to analyze safety patterns
```

### Scenario 3: System Recovery After Crash
```
Event: System unexpectedly terminates
Recovery Process:
1. On restart, monitoring system checks last checkpoint
2. Identifies: 47 tasks were in-progress at crash time
3. Retrieves: Task states from Context Memory
4. Reports: "System recovering from unexpected shutdown"
5. Re-queues: Incomplete tasks to Supervisor
6. Logs: "Recovery complete, 47 tasks resumed"
7. Analysis: Generates crash report with preceding events
```

## Performance Requirements

- **Log Writing Latency**: < 10ms for 95% of entries
- **Metric Computation**: < 1 second for standard health check
- **Query Performance**: < 5 seconds for 24-hour audit log search
- **Storage Efficiency**: Compression ratio > 10:1 for archived logs
- **Availability**: 99.9% uptime independent of main system
- **Scalability**: Support 10,000 events/second burst rate
- **Retention**: 30 days hot storage, 1 year cold storage

## Quality Metrics

### Monitoring System Effectiveness
- **Anomaly Detection Rate**: > 95% of system issues detected before user impact
- **False Positive Rate**: < 5% of alerts are non-actionable
- **Mean Time to Detection**: < 2 minutes for critical issues
- **Log Completeness**: 100% of agent activities captured
- **Query Satisfaction**: 90% of forensic queries answered without additional data

### Research Progress Indicators
- **Hypothesis Quality Trend**: Positive correlation between time and average Elo rating
- **Iteration Efficiency**: Decreasing iterations needed for hypothesis convergence
- **Resource Utilization**: > 70% efficient use of allocated compute
- **Safety Compliance**: 100% of unsafe hypotheses caught before tournament entry
---

## Implementation Guidelines
# Claude AI Co-Scientist Implementation Guidelines

**Core Philosophy: IMPLEMENT FROM SPECS. Build behavior exactly as specified.**

## 📖 Reading Requirements

### Before Implementation
- Read ALL specs in specs/ directory first
- Understand the complete system before coding
- Trust the specs - they define all behaviors

### During Implementation
- **New file**: Read ENTIRE file before modifying
- **Small file (<500 lines)**: Read completely
- **Large file (500+ lines)**: Read at least 1500 lines
- **ALWAYS** understand existing code before adding new code

## 📁 Test Organization

### Test Directory Structure
- **Unit tests**: `tests/unit/test_*.py` - Test individual components
- **Integration tests**: `tests/integration/test_phase*_*.py` - Test system workflows
- **NO other test subdirectories** - Don't create tests/baml/, tests/agents/, etc.
- **NO tests in root tests/ directory** - All tests must be in unit/ or integration/

### Test Naming Convention
- Unit test: `tests/unit/test_<module_name>.py`
- Integration test: `tests/integration/test_phase<N>_<feature>.py`
- Example: `tests/unit/test_task_queue.py`, `tests/integration/test_phase3_queue_workflow.py`

## 🔄 Implementation Workflow

### 1. Check Status
```bash
# At start of each iteration, check for errors
if [ -f ".implementation_flags" ]; then
    if grep -q "INTEGRATION_REGRESSION=true" .implementation_flags; then
        echo "❌ Fix regression before continuing"
    elif grep -q "IMPLEMENTATION_ERROR=true" .implementation_flags; then
        echo "❌ Fix implementation to match specs"
    fi
    # After fixing: rm .implementation_flags
fi
```

### 2. One Task Per Iteration
- Pick FIRST unchecked [ ] task from IMPLEMENTATION_PLAN.md
- Implement it COMPLETELY with tests
- Don't start multiple tasks
- Each iteration MUST have passing tests before commit

### 3. Test-First Development
- Write failing tests BEFORE implementation
- Implement minimal code to pass tests
- All tests must pass (pytest)
- Coverage must meet 80% threshold
- Integration tests use test_expectations.json

### 4. Commit and Continue
```bash
# Only if all tests pass:
git add -A
git commit -m "feat: implement [component] - [what you did]"
# Then exit - the loop will continue
```

## 🧪 Testing Requirements

### Integration Test Categories
- **✅ Pass**: Implementation correct
- **⚠️ Expected Failure**: Tests in `may_fail` list
- **❌ Critical Failure**: Tests in `must_pass` list failed
- **❌ Unexpected Failure**: Unlisted tests failed
- **❌ Regression**: Previously passing test fails

### Test Expectations
The file `tests/integration/test_expectations.json` defines:
- `must_pass`: Critical tests that block progress
- `may_fail`: Tests allowed to fail (waiting for future components)
- `real_llm_tests`: Optional tests that verify actual AI behavior
- `must_use_baml`: Methods that MUST call BAML functions (Phase 1 improvement)

### BAML Mocking Requirements
When adding new BAML functions or types:
1. **Update `/tests/conftest.py`** with new function mocks
2. **Add new BAML types** to mock_types as MockBAMLType
3. **Create enum mocks** with MockEnumValue for enum types
4. **Use side_effects** for complex mock behaviors
5. See `docs/BAML_TESTING_STRATEGY.md` for detailed patterns

### BAML Integration Requirements (Phase 1 Improvements)
For agent implementations:
1. **Content-generating methods MUST use BAML** - no hardcoded mock data
2. **Check `must_use_baml` in test_expectations.json** - lists required BAML methods
3. **Verify BAML integration before marking complete** - test with real calls
4. **Mock implementations only for data transformation** - not content generation
5. See `docs/IMPLEMENTATION_LOOP_IMPROVEMENTS.md` for rationale

## 🤖 Real LLM Testing

### Purpose
Verify that agents exhibit expected AI behaviors with actual models (not mocked).

### Implementation
- Write alongside regular integration tests
- Use naming: `test_phaseN_component_real.py`
- Mark with `@pytest.mark.real_llm`
- Test behaviors, not exact outputs
- Keep token usage minimal (<100 per test)

### Example Structure
```python
@pytest.mark.real_llm
async def test_supervisor_real_orchestration():
    """Test Supervisor exhibits planning behavior with o3."""
    supervisor = SupervisorAgent()
    result = await supervisor.plan_research("Why does ice float?")
    
    # Test behavioral expectations
    assert len(result.subtasks) >= 3  # Proper decomposition
    assert "density" in str(result).lower()  # Key concepts
    # Verify o3 shows reasoning steps
    assert any(marker in result.reasoning.lower() 
              for marker in ["step", "first", "then"])
```

### When to Write
- For agent phases (9+) that use LLMs
- Focus on model-specific behaviors (o3 reasoning, Claude creativity)
- Not needed for infrastructure phases

### Execution
- NOT part of automated loop (too slow/expensive)
- Run manually: `pytest tests/integration/*_real.py -v --real-llm`
- Run before major releases or when debugging AI behavior

## 🛡️ Safety & Security

### Argo Gateway Security
- **NEVER** commit usernames or API keys
- Use environment variables for configuration
- Keep argo-api-documentation.md in .gitignore
- Ensure VPN connection for Argo access

### Safety Framework
- Check research goals before processing
- Filter unsafe hypotheses
- Monitor research directions
- Log everything for auditing

## 🏗️ Technical Stack

### Core Technologies
- **Python 3.11+**: Async/await for concurrency
- **BAML**: ALL LLM interactions (no direct API calls)
- **pytest**: Comprehensive testing with ≥80% coverage
- **File-based storage**: .aicoscientist/ directory

## 🎯 BAML Prompt Requirements

### Critical: All BAML Functions MUST Use System + User Roles
**Why**: Claude and Gemini models require at least one user message. Using only system messages causes API errors.

### Correct BAML Prompt Structure
```baml
function FunctionName(param: string) -> ReturnType {
  client ProductionClient
  
  prompt #"
    {{ _.role("system") }}
    You are an expert at [specific task].
    [General instructions and capabilities]
    
    {{ _.role("user") }}
    [Specific request that needs the LLM's help]
    
    Input: {{ param }}
    
    [Detailed task-specific instructions]
  "#
}
```

### NEVER Do This (Will Fail with Claude/Gemini)
```baml
// ❌ WRONG - System message only
prompt #"
  You are an expert...
  Input: {{ param }}
"#
```

### Implementation Checklist
- [ ] Every BAML function has `{{ _.role("system") }}` AND `{{ _.role("user") }}`
- [ ] System role contains general instructions
- [ ] User role contains the specific request
- [ ] Parameters are referenced in the user section
- [ ] Test with multiple models (o3, Claude, Gemini)

### Implementation Phases (1-17)
1. **Project Setup**: Structure and dependencies
2. **Core Models**: Task, Hypothesis, Review
3. **Task Queue**: First integrable component
4. **Context Memory**: Persistent state management
5. **Safety Framework**: Multi-layer protection
6. **LLM Abstraction**: Interface layer
7. **BAML Infrastructure**: Argo Gateway setup
8. **Supervisor Agent**: Orchestration
9. **Generation Agent**: Hypothesis creation
10. **Reflection Agent**: Review system
11. **Ranking Agent**: Tournament system
12. **Evolution Agent**: Enhancement
13. **Proximity Agent**: Clustering
14. **Meta-Review Agent**: Synthesis
15. **Natural Language Interface**: CLI
16. **Integration and Polish**: Full system
17. **Final Validation**: Complete testing

## 🚨 Critical Rules

1. **Follow specs exactly** - no deviations
2. **Integration tests start at Phase 3** (first integrable component)
3. **Every file should get smaller after iteration 10+**
4. **Use BAML for all AI interactions**
5. **Maintain ≥80% test coverage always**
6. **One atomic feature per iteration**
7. **Update IMPLEMENTATION_PLAN.md after each task**

## 📋 Working Memory

Maintain a TODO list between iterations:
```markdown
## Current TODO List
1. [ ] Current task from IMPLEMENTATION_PLAN.md
2. [ ] Files to read before modifying
3. [ ] Tests to write
4. [ ] Integration points to verify
5. [ ] Refactoring opportunities
6. [ ] Duplicate code to remove
```

Remember: The specs are your truth. Implement exactly what's specified.

## 🎯 Context Optimization Guidelines

### ACE-FCA Integration Status

The development loop has been enhanced with ACE-FCA context optimization principles:

#### Context Relevance Scoring
- **Intelligent Spec Selection**: 3-7 most relevant specifications based on current task
- **Automatic Fallback**: Full context when optimization confidence is low
- **Quality Validation**: Context selections validated against phase requirements

#### Usage
- **Automatic**: Context optimization runs automatically during development loop
- **Monitoring**: Metrics logged to `.context_optimization_metrics.log`
- **Manual Control**: Can be disabled with `.context_optimization_disabled` file

#### Quality Requirements
- **Same Standards Apply**: All existing quality gates must pass with optimized context
- **Fallback Guarantee**: System automatically uses full context if quality issues detected
- **Coverage Maintained**: ≥80% test coverage required regardless of context optimization

### Implementation Priority

Context optimization is production-ready and should be used for all development iterations.

## Quality Requirements
- Maintain 100% test pass rate for must-pass tests
- Follow specification requirements exactly
- Implement atomic features only
- Use BAML for all content generation methods
- Maintain ≥80% test coverage

## Context Optimization
This prompt has been optimized to include only specifications relevant to the current task.
If additional context is needed, the system will automatically fall back to full specifications.

Generated at: Thu Oct 16 14:53:27 CDT 2025
Task: Phase 16: Phase 16b: CLI Interface (Typer) - 56 tasks (Add typer, rich, httpx, pyjwt, pyyaml, jinja2 to pyproject.toml, ...)
Selected specifications:        8 of       32 total

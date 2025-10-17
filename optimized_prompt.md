# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 16: Phase 16c: MCP Server (FastMCP) - 6 tasks (Create src/mcp/errors.py with custom MCPError classes, ...)

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Create src/mcp/errors.py with custom MCPError classes
- [ ] Implement ResearchNotFoundError
- [ ] Implement HypothesisNotFoundError
- [ ] Implement RateLimitError
- [ ] Implement InsufficientScopesError
- [ ] Implement InvalidInputError
- [ ] Create tests/integration/test_phase16_cli.py
- [ ] Implement test_cli_full_research_workflow
- [ ] Implement test_cli_output_formats
- [ ] Implement test_cli_authentication_flow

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

### 017b mcp server

# MCP Server Specification

**Type**: Interface
**Interactions**: AI Assistants (Claude, Cursor, etc.), Supervisor Agent, Context Memory, All Agents

## Prerequisites
- Read: 001-system-overview.md - High-level system behavior
- Read: 002-core-principles.md - Expert-in-the-loop design
- Read: 017-natural-language-interface.md - Conceptual interface layer
- Read: 019-output-formats.md - Output formatting requirements
- Understand: Model Context Protocol (MCP) specification
- Understand: OAuth 2.1 and PKCE authentication flows

## Purpose

This specification defines the Model Context Protocol (MCP) server for the AI Co-Scientist system, enabling AI assistants like Claude Desktop and Cursor to interact with the system through structured tool calls. The MCP server provides guided workflows, embedded expertise, and fine-grained access control for AI-mediated research.

## Core Principles

### AI Assistant-First Design
The MCP server is optimized for:
- **AI assistants** (Claude Desktop, Cursor, etc.) as primary users
- **Guided workflows** through prompt templates
- **Embedded expertise** in tool descriptions
- **Natural discovery** through AI exploration

### Secure by Default
All operations enforce:
- **OAuth 2.1 authentication** with PKCE
- **Fine-grained scoping** per tool
- **Rate limiting** per client
- **Comprehensive audit logging**

### Modern MCP Patterns
Following established conventions from:
- **FastMCP** - Pythonic decorator-based API
- **MCP Specification** (March 2025) - OAuth 2.1, PKCE, resource indicators
- **terminalcp** - Single unified tool pattern for token efficiency

## Technical Implementation

### Framework
- **FastMCP** (Python 3.11+) - Modern MCP server framework
- **JSON-RPC 2.0** - MCP protocol transport
- **OAuth 2.1** - Authentication with PKCE
- **JWT** - Token validation with JWKS

### Protocol
- **Transport**: JSON-RPC 2.0 over HTTP/HTTPS
- **Authentication**: OAuth 2.1 with PKCE (no client secrets)
- **Scoping**: Hierarchical permissions per tool
- **Rate Limiting**: Token bucket algorithm

### Deployment
```bash
# Docker container
docker run -p 8080:8080 co-scientist/mcp:latest

# Kubernetes
kubectl apply -f deployments/mcp-server.yaml

# Local development
python -m fastmcp run src/mcp_server.py
```

## MCP Server Structure

### Server Configuration

```python
from fastmcp import FastMCP, Context
from fastmcp.auth import OAuth21Config

# Initialize MCP server
mcp = FastMCP(
    name="AI Co-Scientist",
    version="1.0.0",
    description="AI-powered scientific hypothesis generation and evaluation system"
)

# Configure OAuth 2.1 authentication
mcp.configure_auth(
    OAuth21Config(
        # Authorization server endpoints
        auth_url="https://auth.co-scientist.ai/authorize",
        token_url="https://auth.co-scientist.ai/token",
        jwks_url="https://auth.co-scientist.ai/.well-known/jwks.json",

        # Token validation
        audience="https://api.co-scientist.ai",
        issuer="https://auth.co-scientist.ai",

        # Scopes (hierarchical permissions)
        scopes={
            "research:read": "Read research projects and status",
            "research:write": "Create and modify research projects",
            "hypotheses:generate": "Generate new hypotheses",
            "hypotheses:evolve": "Evolve existing hypotheses",
            "reviews:read": "Read hypothesis reviews",
            "reviews:write": "Create hypothesis reviews",
            "admin": "Full system access"
        },

        # Security requirements
        pkce_required=True,  # Enforce PKCE for all flows
        refresh_token_rotation=True  # Rotate refresh tokens
    )
)
```

## Tool Definitions

### Research Management Tools

#### start_research

Start a new research project.

**Signature**:
```python
@mcp.tool(scopes=["research:write"])
async def start_research(
    goal: str,
    domain: str | None = None,
    hypothesis_count: int = 20,
    context: Context = None
) -> dict:
    """Start a new research project.

    This tool initiates a research project by:
    1. Parsing the research goal for scientific intent
    2. Identifying the scientific domain
    3. Initializing the hypothesis generation pipeline

    The system will generate hypotheses, review them through multiple
    evaluation processes, rank them using tournament-based comparison,
    and evolve top candidates.

    Args:
        goal: Research objective in natural language
              Examples:
              - "Find novel therapeutic targets for liver fibrosis"
              - "Identify drug repurposing candidates for AML"
              - "Investigate mechanisms of antimicrobial resistance"
        domain: Optional scientific domain (biology, chemistry, physics, etc.)
               If not provided, system will infer from goal
        hypothesis_count: Number of hypotheses to generate (default: 20, max: 100)
        context: MCP context with authentication and session info

    Returns:
        dict: Research project details
              {
                  "research_id": str,  # Use this ID for status queries
                  "goal": str,
                  "domain": str,
                  "status": "initializing",
                  "estimated_time_hours": float
              }

    Raises:
        PermissionError: If user lacks research:write scope
        ValueError: If goal is too short, unsafe, or invalid
        RuntimeError: If system resources unavailable

    Example:
        result = await start_research(
            goal="Find treatments for liver fibrosis",
            domain="biology",
            hypothesis_count=30
        )
        # Use result["research_id"] to check status later
    """
```

**Behavior**:
1. Validates `context.is_authenticated` - raises `PermissionError` if false
2. Checks `context.has_scope("research:write")` - raises `PermissionError` if false
3. Logs action: `await context.log_action("start_research", {goal, domain})`
4. Validates goal using Safety Framework (spec 020) - raises `ValueError` if unsafe
5. Creates research ID and stores in Context Memory
6. Submits initial generation tasks to Supervisor Agent
7. Returns immediately (non-blocking)

**Example Tool Call** (from Claude):
```
User: "Help me find new treatments for liver fibrosis using AI Co-Scientist"

Claude uses start_research tool:
{
  "goal": "Find novel therapeutic targets for liver fibrosis",
  "domain": "biology",
  "hypothesis_count": 30
}

Response:
{
  "research_id": "res_abc123",
  "goal": "Find novel therapeutic targets for liver fibrosis",
  "domain": "biology",
  "status": "initializing",
  "estimated_time_hours": 2.5
}

Claude responds: "I've started a research project to find novel therapeutic
targets for liver fibrosis. The research ID is res_abc123. The system is
currently initializing and will generate 30 hypotheses over approximately
2.5 hours. I'll check the status in a moment."
```

#### get_research_status

Get current status of a research project.

**Signature**:
```python
@mcp.tool(scopes=["research:read"])
async def get_research_status(
    research_id: str,
    context: Context = None
) -> dict:
    """Get current status of a research project.

    Provides real-time status of an active or completed research project,
    including progress metrics, hypothesis counts, and top candidates.

    Args:
        research_id: Research project identifier (from start_research)
        context: MCP context

    Returns:
        dict: Current project status
              {
                  "research_id": str,
                  "goal": str,
                  "status": str,  # "initializing", "active", "paused", "completed"
                  "progress": float,  # 0.0 to 1.0
                  "hypotheses_generated": int,
                  "hypotheses_reviewed": int,
                  "hypotheses_in_tournament": int,
                  "top_hypothesis": {
                      "id": str,
                      "summary": str,
                      "elo_score": float,
                      "status": str
                  } | None,
                  "last_update": str,  # ISO 8601 timestamp
                  "estimated_completion_minutes": int | None
              }

    Raises:
        PermissionError: If user lacks research:read scope
        ValueError: If research_id not found

    Example:
        status = await get_research_status(research_id="res_abc123")
        print(f"Progress: {status['progress'] * 100:.0f}%")
        print(f"Top hypothesis: {status['top_hypothesis']['summary']}")
    """
```

**Behavior**:
1. Verifies `context.has_scope("research:read")`
2. Fetches research metadata from Context Memory
3. Retrieves hypothesis and review counts
4. Calculates progress metrics
5. Returns current state

#### list_research_projects

List all research projects for authenticated user.

**Signature**:
```python
@mcp.tool(scopes=["research:read"])
async def list_research_projects(
    status: str | None = None,
    limit: int = 20,
    context: Context = None
) -> list[dict]:
    """List research projects for the authenticated user.

    Args:
        status: Optional filter by status (active, completed, paused)
        limit: Maximum number of projects to return (default 20, max 100)
        context: MCP context

    Returns:
        list[dict]: List of research project summaries
                    Each project includes: id, goal, domain, status,
                    hypothesis_count, created_at, last_updated

    Example:
        projects = await list_research_projects(status="active")
        for project in projects:
            print(f"{project['id']}: {project['goal']}")
    """
```

### Hypothesis Operations

#### generate_hypotheses

Generate new hypotheses for a research project.

**Signature**:
```python
@mcp.tool(scopes=["hypotheses:generate"])
async def generate_hypotheses(
    research_id: str,
    count: int = 10,
    method: str = "literature_based",
    context: Context = None
) -> list[dict]:
    """Generate new hypotheses for a research project.

    This tool creates novel scientific hypotheses using various generation
    strategies. Each hypothesis includes a summary, rationale, experimental
    protocol, and literature grounding.

    Args:
        research_id: Research project identifier
        count: Number of hypotheses to generate (default 10, max 50)
        method: Generation method
                - "literature_based": Extract from scientific literature
                - "debate": Generate through simulated expert debate
                - "assumptions": Challenge existing assumptions
                - "expansion": Expand on existing high-scoring hypotheses
        context: MCP context

    Returns:
        list[dict]: Generated hypotheses
                    Each hypothesis includes:
                    - id: Unique identifier
                    - summary: Concise description (50-100 words)
                    - rationale: Scientific justification
                    - experimental_protocol: Validation approach
                    - elo_score: Initial rating (1000)
                    - status: "pending"

    Raises:
        PermissionError: If user lacks hypotheses:generate scope
        ValueError: If count > 50 or invalid method
        RuntimeError: If research_id not found

    Example:
        hypotheses = await generate_hypotheses(
            research_id="res_abc123",
            count=20,
            method="debate"
        )
        print(f"Generated {len(hypotheses)} hypotheses")
        for hyp in hypotheses[:3]:
            print(f"- {hyp['summary']}")
    """
```

**Behavior**:
1. Validates parameters (count ≤ 50, method in allowed list)
2. Retrieves research goal from Context Memory
3. Submits generation task to Supervisor Agent
4. Waits for completion (blocking operation)
5. Stores hypotheses in Context Memory
6. Returns hypothesis list

#### evolve_hypothesis

Evolve an existing hypothesis using specified strategy.

**Signature**:
```python
@mcp.tool(scopes=["hypotheses:evolve"])
async def evolve_hypothesis(
    hypothesis_id: str,
    strategy: str = "refine",
    context: Context = None
) -> dict:
    """Evolve an existing hypothesis using specified strategy.

    Evolution strategies improve hypotheses through different approaches,
    creating new variations while preserving the core insight.

    Args:
        hypothesis_id: Hypothesis identifier to evolve
        strategy: Evolution strategy
                  - "refine": Improve specificity and testability
                  - "combine": Merge with complementary hypothesis
                  - "simplify": Reduce complexity while preserving insight
                  - "paradigm_shift": Challenge fundamental assumptions
        context: MCP context

    Returns:
        dict: Evolved hypothesis with new ID
              Original hypothesis remains in system for comparison

    Example:
        evolved = await evolve_hypothesis(
            hypothesis_id="hyp_abc123",
            strategy="refine"
        )
        print(f"Original: {hypothesis_id}")
        print(f"Evolved: {evolved['id']}")
        print(f"Improvement: {evolved['summary']}")
    """
```

**Behavior**:
1. Retrieves original hypothesis from Context Memory
2. Submits evolution task to Evolution Agent (spec 010)
3. Waits for completion (blocking)
4. Stores evolved hypothesis with new ID
5. Returns evolved hypothesis (original preserved)

#### list_hypotheses

List hypotheses for a research project.

**Signature**:
```python
@mcp.tool(scopes=["hypotheses:generate", "research:read"])
async def list_hypotheses(
    research_id: str,
    status: str | None = None,
    min_elo: float | None = None,
    limit: int = 50,
    context: Context = None
) -> list[dict]:
    """List hypotheses for a research project.

    Args:
        research_id: Research project identifier
        status: Optional filter by status (pending, reviewed, evolved)
        min_elo: Optional minimum ELO score
        limit: Maximum results (default 50, max 200)
        context: MCP context

    Returns:
        list[dict]: Hypotheses sorted by ELO score (descending)

    Example:
        # Get top 10 hypotheses with ELO > 1400
        top_hypotheses = await list_hypotheses(
            research_id="res_abc123",
            min_elo=1400,
            limit=10
        )
        for hyp in top_hypotheses:
            print(f"{hyp['elo_score']:.0f}: {hyp['summary']}")
    """
```

### Review and Ranking Tools

#### review_hypothesis

Create a review for a hypothesis.

**Signature**:
```python
@mcp.tool(scopes=["reviews:write"])
async def review_hypothesis(
    hypothesis_id: str,
    review_type: str = "initial",
    context: Context = None
) -> dict:
    """Review and evaluate a hypothesis.

    The system conducts a thorough scientific review using multiple
    criteria including plausibility, novelty, testability, and safety.

    Args:
        hypothesis_id: Hypothesis to review
        review_type: Type of review
                     - "initial": Quick initial assessment
                     - "deep_verification": Thorough literature-based review
                     - "simulation": Simulated experimental outcomes
        context: MCP context

    Returns:
        dict: Review results
              {
                  "review_id": str,
                  "hypothesis_id": str,
                  "review_type": str,
                  "scores": {
                      "plausibility": float,  # 0.0-1.0
                      "novelty": float,
                      "testability": float,
                      "safety": float,
                      "overall": float
                  },
                  "strengths": list[str],
                  "weaknesses": list[str],
                  "recommendations": list[str],
                  "citations": list[str],
                  "created_at": str
              }

    Example:
        review = await review_hypothesis(
            hypothesis_id="hyp_abc123",
            review_type="deep_verification"
        )
        print(f"Overall score: {review['scores']['overall']:.2f}")
        print(f"Strengths: {', '.join(review['strengths'])}")
    """
```

**Behavior**:
1. Submits review task to Reflection Agent (spec 008)
2. Waits for completion (blocking)
3. Stores review in Context Memory
4. Updates hypothesis metadata
5. Returns review details

#### rank_hypotheses

Rank hypotheses for a research project using tournament.

**Signature**:
```python
@mcp.tool(scopes=["hypotheses:generate", "reviews:read"])
async def rank_hypotheses(
    research_id: str,
    method: str = "tournament",
    context: Context = None
) -> list[dict]:
    """Rank hypotheses for a research project.

    Uses tournament-based comparison to establish relative rankings
    with ELO scores. More reliable than absolute scoring.

    Args:
        research_id: Research project identifier
        method: Ranking method
                - "tournament": Tournament-based pairwise comparison (recommended)
                - "direct_comparison": Direct quality assessment
        context: MCP context

    Returns:
        list[dict]: Ranked hypotheses with updated ELO scores
                    Sorted by ELO score descending

    Example:
        ranked = await rank_hypotheses(research_id="res_abc123")
        print("Top 5 hypotheses:")
        for i, hyp in enumerate(ranked[:5], 1):
            print(f"{i}. {hyp['summary']} (ELO: {hyp['elo_score']:.0f})")
    """
```

**Behavior**:
1. Retrieves all hypotheses for research project
2. Submits ranking task to Ranking Agent (spec 009)
3. Waits for completion (may take several minutes for large sets)
4. Updates ELO scores in Context Memory
5. Returns ranked list

### Results Tools

#### get_results

Get research results summary.

**Signature**:
```python
@mcp.tool(scopes=["research:read", "hypotheses:generate"])
async def get_results(
    research_id: str,
    format: str = "summary",
    top_n: int = 10,
    context: Context = None
) -> dict:
    """Get research results for a project.

    Args:
        research_id: Research project identifier
        format: Result format
                - "summary": Executive summary with top hypotheses
                - "detailed": Full hypotheses with protocols
                - "nih_aims": NIH Specific Aims page format
        top_n: Number of top hypotheses to include (default 10)
        context: MCP context

    Returns:
        dict: Research results formatted per spec 019 (Output Formats)

    Example:
        results = await get_results(
            research_id="res_abc123",
            format="summary",
            top_n=5
        )
        print(results["executive_summary"])
        for hyp in results["top_hypotheses"]:
            print(f"- {hyp['summary']} (ELO: {hyp['elo_score']})")
    """
```

## Resource Definitions

Resources expose data that AI assistants can read directly without tool calls.

### research://projects/{project_id}

Expose research project as readable resource.

**URI Pattern**: `research://projects/{project_id}`

**Signature**:
```python
@mcp.resource("research://projects/{project_id}")
async def get_research_resource(project_id: str, context: Context) -> str:
    """Expose research project as readable resource.

    Returns markdown-formatted research project details that AI assistants
    can read to understand project status and results.

    Args:
        project_id: Research project ID
        context: MCP context

    Returns:
        str: Markdown-formatted research project details

    Permissions:
        Requires: research:read scope

    Format:
        # Research Project: {project_id}

        ## Goal
        {goal}

        ## Status
        {status}

        ## Statistics
        - Hypotheses Generated: {count}
        - Average ELO Score: {average}

        ## Top Hypotheses
        1. **{summary}** (ELO: {elo_score})
           {rationale}...
        2. ...
    """
```

**Example Usage** (Claude Desktop):
```
Claude reads resource: research://projects/res_abc123

Content:
# Research Project: res_abc123

## Goal
Find novel therapeutic targets for liver fibrosis

## Status
active (78% complete)

## Statistics
- Hypotheses Generated: 47
- Average ELO Score: 1315

## Top Hypotheses
1. **Target KDM4A demethylase to reverse stellate cell activation** (ELO: 1432)
   Based on literature showing KDM4A upregulation in fibrotic tissue...

2. **Inhibit DNMT3B to prevent hepatocyte-to-myofibroblast transition** (ELO: 1398)
   Novel connection between DNA methylation and cellular phenotype...

Claude: "I can see your research is 78% complete with 47 hypotheses generated.
The top candidate is targeting KDM4A demethylase with an ELO score of 1432.
Would you like me to review this hypothesis in more detail?"
```

### hypothesis://{hypothesis_id}

Expose hypothesis as readable resource.

**URI Pattern**: `hypothesis://{hypothesis_id}`

**Signature**:
```python
@mcp.resource("hypothesis://{hypothesis_id}")
async def get_hypothesis_resource(hypothesis_id: str, context: Context) -> str:
    """Expose hypothesis as readable resource.

    Returns markdown-formatted hypothesis with full details including
    rationale, experimental protocol, and literature citations.

    Args:
        hypothesis_id: Hypothesis ID
        context: MCP context

    Returns:
        str: Markdown-formatted hypothesis

    Permissions:
        Requires: hypotheses:generate scope

    Format:
        # Hypothesis: {summary}

        **ID**: {id}
        **ELO Score**: {elo_score}
        **Status**: {status}

        ## Rationale
        {rationale}

        ## Experimental Protocol
        {protocol}

        ## Predictions
        1. {prediction_1}
        2. {prediction_2}

        ## Literature Grounding
        - {citation_1}
        - {citation_2}
    """
```

## Prompt Templates

Prompt templates guide AI assistants through common workflows.

### research-workflow

Complete research workflow template.

**Signature**:
```python
@mcp.prompt("research-workflow")
async def research_workflow_prompt(context: Context) -> str:
    """Template for complete research workflow.

    Guides AI assistant through:
    1. Starting research
    2. Generating hypotheses
    3. Reviewing and ranking
    4. Evolving top candidates
    5. Exporting results
    """
```

**Content**:
```markdown
# AI Co-Scientist Research Workflow

Follow these steps to conduct scientific research:

## 1. Start Research Project
Use `start_research` tool with:
- Clear research goal (e.g., "Find novel treatments for Alzheimer's disease")
- Optional domain specification (biology, chemistry, physics, etc.)
- Hypothesis count: 20-30 for initial batch

## 2. Generate Initial Hypotheses
Use `generate_hypotheses` tool with:
- research_id from step 1
- count: 20-30 for first round
- method: "literature_based" is recommended initially

## 3. Monitor Progress
Use `get_research_status` tool periodically to check:
- How many hypotheses have been generated
- How many have been reviewed
- Current top hypothesis

## 4. Review Hypotheses
For promising hypotheses, use `review_hypothesis` tool:
- Start with "initial" review type
- Use "deep_verification" for top candidates

## 5. Rank Hypotheses
Use `rank_hypotheses` tool with method="tournament":
- Establishes relative rankings through pairwise comparison
- Updates ELO scores for all hypotheses

## 6. Evolve Top Hypotheses
For top 5 hypotheses, use `evolve_hypothesis`:
- strategy: "refine" to improve specificity
- strategy: "combine" to merge complementary ideas

## 7. Iterate
Repeat steps 2-6 until:
- ELO scores converge (changes < 10 points)
- Time/resource budget exhausted
- User satisfied with results

## 8. Export Results
Use `get_results` to retrieve final results:
- format: "summary" for overview
- format: "nih_aims" for grant proposals
- Specify top_n for number of hypotheses to include

## Tips
- Generate in batches (20-30 hypotheses per batch)
- Review before ranking (improves tournament accuracy)
- Evolve only top candidates (saves resources)
- Monitor ELO scores for convergence
- Use resources (research://, hypothesis://) to inspect details
```

### hypothesis-analysis

Deep hypothesis analysis template.

**Signature**:
```python
@mcp.prompt("hypothesis-analysis")
async def hypothesis_analysis_prompt(hypothesis_id: str, context: Context) -> str:
    """Template for deep hypothesis analysis.

    Args:
        hypothesis_id: Hypothesis to analyze
    """
```

**Content** (parameterized):
```markdown
# Deep Hypothesis Analysis: {hypothesis_id}

{hypothesis_resource_content}

## Analysis Tasks

1. **Testability Assessment**
   - Are predictions specific enough?
   - What experiments would validate/falsify?
   - What resources are required?
   - Timeline estimate?

2. **Literature Review**
   - What existing research supports this?
   - What contradicts it?
   - What are the gaps?
   - Key papers to read?

3. **Mechanism Analysis**
   - Is the proposed mechanism plausible?
   - What are the key assumptions?
   - What could go wrong?
   - Alternative explanations?

4. **Impact Assessment**
   - If true, what are the implications?
   - What fields would be affected?
   - What are the ethical considerations?
   - Translational potential?

## Recommended Actions

Use `review_hypothesis` tool with review_type="deep_verification" to get
AI-powered analysis of these questions.

If hypothesis looks promising, use `evolve_hypothesis` to:
- Refine experimental protocol
- Add missing details
- Address potential weaknesses
```

## OAuth 2.1 Authentication

### Authorization Flow

The MCP server uses OAuth 2.1 with PKCE for secure authentication without client secrets.

**Flow Diagram**:
```
┌───────────┐                                  ┌────────────┐
│  Claude   │                                  │   Auth     │
│ Desktop   │                                  │  Server    │
└─────┬─────┘                                  └──────┬─────┘
      │                                               │
      │ 1. Generate code_verifier (random)           │
      │    code_challenge = SHA256(code_verifier)    │
      │                                               │
      │ 2. Authorization Request                     │
      │    + client_id                               │
      │    + code_challenge                          │
      │    + code_challenge_method=S256              │
      │    + scope=research:read research:write      │
      ├──────────────────────────────────────────────>│
      │                                               │
      │ 3. User authorizes in browser                │
      │                                               │
      │ 4. Authorization Code                        │
      │<──────────────────────────────────────────────┤
      │                                               │
      │ 5. Token Request                             │
      │    + code                                    │
      │    + code_verifier                           │
      ├──────────────────────────────────────────────>│
      │                                               │
      │    Server verifies:                          │
      │    SHA256(code_verifier) == code_challenge   │
      │                                               │
      │ 6. Access Token + Refresh Token              │
      │<──────────────────────────────────────────────┤
      │                                               │
```

**Implementation**:
```python
from fastmcp.auth import OAuth21Flow
import secrets, hashlib, base64

class CoScientistOAuth(OAuth21Flow):
    """OAuth 2.1 flow with PKCE."""

    async def start_authorization(self, client_id: str, redirect_uri: str) -> dict:
        """Start authorization flow.

        Returns authorization URL and PKCE parameters.
        """
        # Generate PKCE parameters
        code_verifier = base64.urlsafe_b64encode(
            secrets.token_bytes(32)
        ).decode('utf-8').rstrip('=')

        code_challenge = base64.urlsafe_b64encode(
            hashlib.sha256(code_verifier.encode()).digest()
        ).decode('utf-8').rstrip('=')

        # Generate state (CSRF protection)
        state = secrets.token_urlsafe(32)

        # Build authorization URL
        params = {
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": "research:read research:write hypotheses:generate",
            "code_challenge": code_challenge,
            "code_challenge_method": "S256",
            "state": state
        }

        auth_url = f"{self.auth_url}?{urlencode(params)}"

        return {
            "authorization_url": auth_url,
            "state": state,
            "code_verifier": code_verifier  # Store for token exchange
        }

    async def exchange_code(
        self,
        code: str,
        code_verifier: str,
        redirect_uri: str,
        client_id: str
    ) -> dict:
        """Exchange authorization code for tokens.

        Uses PKCE for verification (no client secret needed).
        """
        async with httpx.AsyncClient() as client:
            response = await client.post(self.token_url, data={
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": redirect_uri,
                "client_id": client_id,
                "code_verifier": code_verifier  # PKCE verification
            })

            response.raise_for_status()
            return response.json()  # {access_token, refresh_token, ...}
```

### Token Validation

The MCP server validates JWT access tokens:

```python
import jwt
from jwt import PyJWKClient

class TokenValidator:
    """Validate JWT access tokens."""

    def __init__(self, jwks_url: str, audience: str, issuer: str):
        self.jwks_client = PyJWKClient(jwks_url)
        self.audience = audience
        self.issuer = issuer

    def validate(self, access_token: str) -> dict:
        """Validate JWT and return payload."""
        # Get signing key from JWKS endpoint
        signing_key = self.jwks_client.get_signing_key_from_jwt(access_token)

        # Decode and validate
        payload = jwt.decode(
            access_token,
            signing_key.key,
            algorithms=["RS256"],
            audience=self.audience,
            issuer=self.issuer,
            options={
                "verify_signature": True,
                "verify_exp": True,  # Check expiration
                "verify_aud": True,  # Check audience
                "verify_iss": True   # Check issuer
            }
        )

        return {
            "user_id": payload["sub"],
            "scopes": payload["scope"].split(),
            "email": payload.get("email"),
            "expires_at": payload["exp"]
        }
```

## Scope Design

### Hierarchical Scopes

Scopes provide fine-grained access control with hierarchical permissions:

```python
SCOPES = {
    # Read-only scopes
    "research:read": {
        "description": "Read research projects and status",
        "implies": []
    },
    "hypotheses:read": {
        "description": "Read hypotheses and their details",
        "implies": []
    },
    "reviews:read": {
        "description": "Read hypothesis reviews and scores",
        "implies": []
    },

    # Write scopes
    "research:write": {
        "description": "Create and modify research projects",
        "implies": ["research:read"]  # Write implies read
    },
    "hypotheses:generate": {
        "description": "Generate new hypotheses",
        "implies": ["research:read", "hypotheses:read"]
    },
    "hypotheses:evolve": {
        "description": "Evolve existing hypotheses",
        "implies": ["hypotheses:read"]
    },
    "reviews:write": {
        "description": "Create and modify reviews",
        "implies": ["reviews:read", "hypotheses:read"]
    },

    # Administrative scopes
    "admin": {
        "description": "Full system access",
        "implies": [
            "research:read", "research:write",
            "hypotheses:read", "hypotheses:generate", "hypotheses:evolve",
            "reviews:read", "reviews:write"
        ]
    }
}

def has_scope(user_scopes: list[str], required_scope: str) -> bool:
    """Check if user has required scope (including implied scopes)."""
    # Direct match
    if required_scope in user_scopes:
        return True

    # Check implied scopes
    for user_scope in user_scopes:
        if user_scope in SCOPES:
            implied = SCOPES[user_scope].get("implies", [])
            if required_scope in implied:
                return True

    return False
```

## Error Handling

### Error Types

```python
from fastmcp import MCPError

class CoScientistError(MCPError):
    """Base error for MCP server."""

    def __init__(self, code: str, message: str, details: dict = None):
        super().__init__(message)
        self.code = code
        self.details = details or {}

    def to_json(self) -> dict:
        return {
            "error": {
                "code": self.code,
                "message": str(self),
                "details": self.details
            }
        }

class ResourceNotFoundError(CoScientistError):
    """Resource does not exist."""
    def __init__(self, resource_type: str, resource_id: str):
        super().__init__(
            code="resource_not_found",
            message=f"{resource_type} not found: {resource_id}",
            details={"resource_type": resource_type, "resource_id": resource_id}
        )

class InsufficientPermissionsError(CoScientistError):
    """User lacks required permissions."""
    def __init__(self, required_scopes: list[str], user_scopes: list[str]):
        super().__init__(
            code="insufficient_permissions",
            message=f"Missing scopes: {set(required_scopes) - set(user_scopes)}",
            details={"required": required_scopes, "user_has": user_scopes}
        )

class RateLimitExceededError(CoScientistError):
    """Rate limit exceeded."""
    def __init__(self, retry_after: int):
        super().__init__(
            code="rate_limit_exceeded",
            message=f"Rate limit exceeded. Retry after {retry_after} seconds.",
            details={"retry_after": retry_after}
        )
```

### Error Handler

```python
@mcp.error_handler
async def handle_errors(error: Exception, context: Context) -> dict:
    """Global error handler for MCP server."""

    # Log error
    logger.error(f"MCP error: {error}", exc_info=True)

    # Handle specific error types
    if isinstance(error, CoScientistError):
        return error.to_json()
    elif isinstance(error, PermissionError):
        return CoScientistError("permission_denied", str(error)).to_json()
    elif isinstance(error, ValueError):
        return CoScientistError("invalid_input", str(error)).to_json()
    else:
        return CoScientistError("internal_error", "An unexpected error occurred").to_json()
```

## Rate Limiting

### Token Bucket Algorithm

```python
from collections import defaultdict
from datetime import datetime
import asyncio

class RateLimiter:
    """Token bucket rate limiter."""

    def __init__(self, requests_per_minute: int = 60, burst_size: int = 10):
        self.rate = requests_per_minute / 60.0  # requests per second
        self.burst_size = burst_size
        self.buckets: dict[str, tuple[float, datetime]] = defaultdict(
            lambda: (burst_size, datetime.utcnow())
        )
        self.lock = asyncio.Lock()

    async def check_limit(self, user_id: str) -> tuple[bool, int]:
        """Check if request is allowed.

        Returns:
            tuple: (allowed, retry_after_seconds)
        """
        async with self.lock:
            now = datetime.utcnow()
            tokens, last_update = self.buckets[user_id]

            # Refill tokens based on time elapsed
            elapsed = (now - last_update).total_seconds()
            tokens = min(self.burst_size, tokens + elapsed * self.rate)

            if tokens >= 1.0:
                # Allow request
                tokens -= 1.0
                self.buckets[user_id] = (tokens, now)
                return True, 0
            else:
                # Rate limited
                retry_after = int((1.0 - tokens) / self.rate)
                return False, retry_after

# Usage
rate_limiter = RateLimiter(requests_per_minute=60, burst_size=10)

@mcp.before_tool
async def check_rate_limit(context: Context):
    """Check rate limit before executing tool."""
    allowed, retry_after = await rate_limiter.check_limit(context.user.id)

    if not allowed:
        raise RateLimitExceededError(retry_after)
```

## Audit Logging

### Audit Logger

```python
from dataclasses import dataclass
import json

@dataclass
class AuditLogEntry:
    """Audit log entry."""
    timestamp: datetime
    user_id: str
    action: str
    resource: str
    parameters: dict
    result: str  # success, failure, error
    ip_address: str
    user_agent: str

class AuditLogger:
    """Audit logger for security events."""

    def __init__(self, log_file: Path):
        self.log_file = log_file

    async def log_action(
        self,
        user_id: str,
        action: str,
        resource: str,
        parameters: dict,
        result: str,
        ip_address: str = None,
        user_agent: str = None
    ):
        """Log a user action."""
        entry = AuditLogEntry(
            timestamp=datetime.utcnow(),
            user_id=user_id,
            action=action,
            resource=resource,
            parameters=parameters,
            result=result,
            ip_address=ip_address or "unknown",
            user_agent=user_agent or "unknown"
        )

        with open(self.log_file, 'a') as f:
            f.write(json.dumps(entry.__dict__, default=str) + '\n')

# Usage
audit_logger = AuditLogger(Path("/var/log/co-scientist/audit.log"))

@mcp.before_tool
async def log_tool_call(context: Context, tool_name: str, parameters: dict):
    """Log all tool calls."""
    await audit_logger.log_action(
        user_id=context.user.id,
        action=f"tool:{tool_name}",
        resource=f"mcp://tools/{tool_name}",
        parameters=parameters,
        result="started",
        ip_address=context.request.client_ip,
        user_agent=context.request.user_agent
    )
```

## Claude Desktop Configuration

### Configuration File

To use with Claude Desktop, add to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "co-scientist": {
      "url": "https://mcp.co-scientist.ai",
      "auth": {
        "type": "oauth2",
        "clientId": "claude-desktop-abc123",
        "scopes": [
          "research:read",
          "research:write",
          "hypotheses:generate",
          "hypotheses:evolve",
          "reviews:read",
          "reviews:write"
        ]
      },
      "description": "AI-powered scientific hypothesis generation and evaluation",
      "icon": "https://co-scientist.ai/icon.png"
    }
  }
}
```

## Integration with System Components

### Supervisor Agent Integration
```python
# MCP server calls Supervisor Agent methods
from src.agents.supervisor import SupervisorAgent

supervisor = SupervisorAgent(
    task_queue=task_queue,
    context_memory=context_memory,
    llm_provider=llm_provider
)

@mcp.tool(scopes=["research:write"])
async def start_research(goal: str, domain: str = None, context: Context = None):
    """MCP tool implementation."""
    # Create research ID
    research_id = generate_research_id()

    # Store in Context Memory
    await context_memory.set(f"research:{research_id}:goal", goal)

    # Submit tasks via Supervisor
    await supervisor.create_task(
        agent_type="generation",
        priority=3,
        parameters={"research_id": research_id, "goal": goal}
    )

    # Log for audit
    await context.log_action("start_research", {"goal": goal, "domain": domain})

    return {"research_id": research_id, ...}
```

### Context Memory Integration
- MCP server reads/writes directly to Context Memory
- Consistent state across MCP and CLI interfaces
- Supports local file-based or remote database storage

### Safety Framework Integration
- All research goals validated by Safety Framework (spec 020)
- Unsafe operations blocked with clear explanation
- Audit logging for security review

## Alignment with Core Principles

### Expert-in-the-Loop (spec 002)
- AI assistants facilitate human-AI collaboration
- All critical decisions require human approval
- Transparent reasoning available for inspection

### Safety Framework (spec 020)
- Research goals validated before processing
- Unsafe hypotheses blocked from generation
- Multi-layer safety checks enforced

### Scientific Success Criteria (spec 002)
- Outputs include quality metrics (ELO, novelty)
- Evidence and citations preserved
- Experimental protocols generated

### Transparency and Explainability (spec 002)
- All operations logged
- Decision reasoning available
- State queryable via resources

## Testing Strategy

### Unit Tests
```python
import pytest
from fastmcp.testing import MCPTestClient

@pytest.fixture
async def mcp_client():
    """Test client with mock authentication."""
    client = MCPTestClient(mcp)
    client.set_auth_context({
        "user_id": "test_user",
        "scopes": ["research:read", "research:write", "hypotheses:generate"],
        "email": "test@example.com"
    })
    return client

@pytest.mark.asyncio
async def test_start_research(mcp_client):
    """Test starting research via MCP."""
    result = await mcp_client.call_tool(
        "start_research",
        goal="Find treatments for liver fibrosis",
        domain="biology"
    )

    assert "research_id" in result
    assert result["goal"] == "Find treatments for liver fibrosis"
    assert result["status"] == "initializing"

@pytest.mark.asyncio
async def test_insufficient_permissions(mcp_client):
    """Test permission enforcement."""
    mcp_client.set_auth_context({
        "user_id": "test_user",
        "scopes": ["research:read"],  # Missing research:write
        "email": "test@example.com"
    })

    with pytest.raises(PermissionError, match="research:write scope required"):
        await mcp_client.call_tool("start_research", goal="Test goal")
```

## Performance Characteristics

### Response Times

Target response times for MCP operations:

- **Tool calls (non-blocking)**: <2 seconds
- **Tool calls (blocking)**: Variable (depends on LLM)
- **Resource reads**: <1 second
- **Prompt templates**: <500ms

### Optimization Strategies

- **Async operations**: Non-blocking where possible
- **Caching**: Cache Context Memory queries
- **Connection pooling**: Reuse database connections
- **Rate limiting**: Prevent abuse

## Deployment

### Docker Container

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY src/ ./src/
COPY baml_src/ ./baml_src/
COPY config/ ./config/

# Expose MCP port
EXPOSE 8080

# Run server
CMD ["python", "-m", "fastmcp", "run", "src/mcp_server.py", "--config", "config/prod.yaml"]
```

### Kubernetes Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: co-scientist-mcp
spec:
  replicas: 3
  selector:
    matchLabels:
      app: co-scientist-mcp
  template:
    metadata:
      labels:
        app: co-scientist-mcp
    spec:
      containers:
      - name: mcp-server
        image: co-scientist/mcp:latest
        ports:
        - containerPort: 8080
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: connection-string
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "2Gi"
            cpu: "1000m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8080
---
apiVersion: v1
kind: Service
metadata:
  name: co-scientist-mcp
spec:
  selector:
    app: co-scientist-mcp
  ports:
  - protocol: TCP
    port: 443
    targetPort: 8080
  type: LoadBalancer
```

This MCP server specification provides a comprehensive, modern interface for AI assistants to interact with the AI Co-Scientist system, enabling guided workflows, embedded expertise, and secure access control while maintaining full alignment with the system's core principles and existing components.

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

### 017c integration architecture

# Integration Architecture Specification

**Type**: System Architecture
**Interactions**: CLI Interface, MCP Server, All Agents, Context Memory, Task Queue

## Prerequisites
- Read: 001-system-overview.md - High-level system behavior
- Read: 004-multi-agent-architecture.md - Agent collaboration patterns
- Read: 017a-cli-interface.md - CLI technical specification
- Read: 017b-mcp-server.md - MCP server technical specification

## Purpose

This specification defines the integration architecture that enables CLI and MCP interfaces to share core business logic while providing distinct user experiences. The architecture ensures consistency, reduces code duplication, and maintains the system's core principles across all interfaces.

## Architecture Overview

### Layered Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Layer                               │
│                                                                 │
│  ┌─────────────────────────┬──────────────────────────────┐   │
│  │   CLI Interface         │   MCP Server Interface       │   │
│  │   (Typer-based)         │   (FastMCP-based)            │   │
│  │   - Commands            │   - Tools                    │   │
│  │   - Shell interaction   │   - Resources                │   │
│  │   - Human-friendly UX   │   - Prompt templates         │   │
│  │   - Exit codes          │   - OAuth 2.1                │   │
│  └─────────────────────────┴──────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│                  Interface Adapter Layer                        │
│                                                                 │
│  - CLI commands → Business logic calls                          │
│  - MCP tools → Business logic calls                             │
│  - Format conversions (JSON, YAML, Markdown, Text)             │
│  - Authentication handling (Local, OAuth)                      │
│  - Error translation (Exit codes vs JSON errors)               │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│                   Business Logic Layer                          │
│                         (SHARED)                                │
│                                                                 │
│  ┌──────────────────┬──────────────────┬──────────────────┐    │
│  │ ResearchManager  │ HypothesisManager│  ReviewManager   │    │
│  │                  │                  │                  │    │
│  │ - start          │ - generate       │ - create_review  │    │
│  │ - get_status     │ - evolve         │ - get_review     │    │
│  │ - list           │ - list           │ - list           │    │
│  │ - pause/resume   │ - get_details    │                  │    │
│  │ - export_results │                  │                  │    │
│  └──────────────────┴──────────────────┴──────────────────┘    │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              RankingManager                              │  │
│  │  - run_tournament                                        │  │
│  │  - update_elo_scores                                     │  │
│  └──────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│                      Agent Layer                                │
│                      (EXISTING)                                 │
│                                                                 │
│  SupervisorAgent, GenerationAgent, ReflectionAgent,            │
│  RankingAgent, EvolutionAgent, ProximityAgent,                 │
│  MetaReviewAgent                                               │
│                                                                 │
│  (See specs 005-012 for detailed agent behaviors)              │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│                   Infrastructure Layer                          │
│                      (EXISTING)                                 │
│                                                                 │
│  - TaskQueue (spec 006): Work distribution                     │
│  - ContextMemory (spec 015): State persistence                 │
│  - LLMProvider (specs 023, 024): BAML → Argo Gateway           │
│  - SafetyFramework (spec 020): Multi-layer protection          │
└─────────────────────────────────────────────────────────────────┘
```

## Core Principle: Shared Business Logic

### Why Share Business Logic?

1. **Consistency**: CLI and MCP produce identical results for same operations
2. **Maintainability**: Single source of truth for business rules
3. **Testability**: Test once, works everywhere
4. **Efficiency**: Avoid code duplication

### What to Share vs. What to Separate

**Shared (Business Logic Layer)**:
- Research lifecycle management
- Hypothesis generation/evolution logic
- Review creation and storage
- Tournament ranking algorithms
- Result formatting (core logic)

**Separate (Interface Adapters)**:
- CLI command parsing
- MCP tool definitions
- Authentication mechanisms (local vs OAuth)
- Output formatting (JSON vs text)
- Error presentation (exit codes vs JSON)

## Business Logic Layer

### ResearchManager

Central manager for research project operations.

```python
from typing import Optional
from dataclasses import dataclass
from datetime import datetime

from src.core.context_memory import ContextMemory
from src.core.task_queue import TaskQueue
from src.agents.supervisor import SupervisorAgent
from src.core.models import ResearchProject, ResearchStatus

class ResearchManager:
    """Manages research project lifecycle.

    Used by BOTH CLI and MCP interfaces.
    """

    def __init__(
        self,
        context_memory: ContextMemory,
        task_queue: TaskQueue,
        supervisor: SupervisorAgent
    ):
        self.context_memory = context_memory
        self.task_queue = task_queue
        self.supervisor = supervisor

    async def start_research(
        self,
        goal: str,
        domain: Optional[str] = None,
        hypothesis_count: int = 20
    ) -> ResearchProject:
        """Start new research project.

        Used by:
        - CLI: co-scientist research start
        - MCP: start_research tool

        Returns:
            ResearchProject with id, goal, domain, status, etc.
        """
        # Validate goal (spec 020 - Safety Framework)
        from src.core.safety import validate_research_goal
        validate_research_goal(goal)  # Raises ValueError if unsafe

        # Generate research ID
        research_id = f"res_{uuid.uuid4().hex[:8]}"

        # Store in Context Memory
        await self.context_memory.set(f"research:{research_id}:goal", goal)
        await self.context_memory.set(f"research:{research_id}:domain", domain)
        await self.context_memory.set(f"research:{research_id}:status", "initializing")
        await self.context_memory.set(
            f"research:{research_id}:created_at",
            datetime.utcnow().isoformat()
        )

        # Submit initial generation tasks via Supervisor
        await self.supervisor.create_task(
            agent_type="generation",
            priority=3,
            parameters={
                "research_id": research_id,
                "goal": goal,
                "domain": domain,
                "count": hypothesis_count
            }
        )

        # Return project object
        return ResearchProject(
            id=research_id,
            goal=goal,
            domain=domain or "general",
            status="initializing",
            created_at=datetime.utcnow(),
            hypothesis_count=0
        )

    async def get_status(self, research_id: str) -> ResearchStatus:
        """Get research project status.

        Used by:
        - CLI: co-scientist research status
        - MCP: get_research_status tool

        Returns:
            ResearchStatus with progress, hypothesis counts, top candidate
        """
        # Fetch from Context Memory
        goal = await self.context_memory.get(f"research:{research_id}:goal")

        if not goal:
            raise ValueError(f"Research project not found: {research_id}")

        status = await self.context_memory.get(f"research:{research_id}:status")

        # Get hypotheses and reviews
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        all_reviews = await self.context_memory.get("reviews") or []

        # Filter by research ID
        hypotheses = [h for h in all_hypotheses if h.get("research_id") == research_id]
        reviews = [r for r in all_reviews if r.get("research_id") == research_id]

        # Get top hypothesis
        sorted_hyps = sorted(hypotheses, key=lambda h: h.get("elo_score", 1000), reverse=True)
        top_hypothesis = sorted_hyps[0] if sorted_hyps else None

        # Calculate progress
        progress = len(reviews) / max(len(hypotheses), 1)

        return ResearchStatus(
            research_id=research_id,
            goal=goal,
            status=status,
            progress=progress,
            hypotheses_generated=len(hypotheses),
            hypotheses_reviewed=len(reviews),
            top_hypothesis=top_hypothesis
        )
```

### HypothesisManager

Central manager for hypothesis operations.

```python
class HypothesisManager:
    """Manages hypothesis lifecycle.

    Used by BOTH CLI and MCP interfaces.
    """

    def __init__(
        self,
        context_memory: ContextMemory,
        supervisor: SupervisorAgent
    ):
        self.context_memory = context_memory
        self.supervisor = supervisor

    async def generate(
        self,
        research_id: str,
        count: int = 10,
        method: str = "literature_based"
    ) -> list[Hypothesis]:
        """Generate new hypotheses.

        Used by:
        - CLI: co-scientist hypotheses generate
        - MCP: generate_hypotheses tool
        """
        # Validate parameters
        if count > 50:
            raise ValueError("Maximum 50 hypotheses per generation")

        # Get research goal
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            raise ValueError(f"Research not found: {research_id}")

        # Submit generation task to Supervisor
        task = await self.supervisor.create_task(
            agent_type="generation",
            priority=3,
            parameters={
                "research_id": research_id,
                "goal": goal,
                "count": count,
                "method": method
            }
        )

        # Wait for completion (blocking)
        result = await self._wait_for_task(task.id)

        # Store hypotheses in Context Memory
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        for hyp in result["hypotheses"]:
            hyp["research_id"] = research_id
            all_hypotheses.append(hyp)
        await self.context_memory.set("hypotheses", all_hypotheses)

        return result["hypotheses"]

    async def evolve(
        self,
        hypothesis_id: str,
        strategy: str = "refine"
    ) -> Hypothesis:
        """Evolve existing hypothesis.

        Used by:
        - CLI: co-scientist hypotheses evolve
        - MCP: evolve_hypothesis tool
        """
        # Get original hypothesis
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        hypothesis = next((h for h in all_hypotheses if h["id"] == hypothesis_id), None)

        if not hypothesis:
            raise ValueError(f"Hypothesis not found: {hypothesis_id}")

        # Submit evolution task
        task = await self.supervisor.create_task(
            agent_type="evolution",
            priority=2,
            parameters={
                "hypothesis_id": hypothesis_id,
                "strategy": strategy
            }
        )

        # Wait for completion
        result = await self._wait_for_task(task.id)

        # Store evolved hypothesis (new ID)
        evolved = result["evolved_hypothesis"]
        all_hypotheses.append(evolved)
        await self.context_memory.set("hypotheses", all_hypotheses)

        return evolved

    async def list(
        self,
        research_id: str,
        min_elo: Optional[float] = None,
        status: Optional[str] = None,
        limit: int = 50
    ) -> list[Hypothesis]:
        """List hypotheses with filtering.

        Used by:
        - CLI: co-scientist hypotheses list
        - MCP: list_hypotheses tool
        """
        # Get all hypotheses
        all_hypotheses = await self.context_memory.get("hypotheses") or []

        # Filter by research ID
        hypotheses = [h for h in all_hypotheses if h.get("research_id") == research_id]

        # Apply filters
        if min_elo is not None:
            hypotheses = [h for h in hypotheses if h.get("elo_score", 0) >= min_elo]

        if status is not None:
            hypotheses = [h for h in hypotheses if h.get("status") == status]

        # Sort by ELO (descending)
        hypotheses.sort(key=lambda h: h.get("elo_score", 1000), reverse=True)

        # Limit results
        return hypotheses[:limit]
```

### ReviewManager and RankingManager

Similar patterns for review and ranking operations (omitted for brevity - follow same structure).

## Interface Adapters

### CLI Adapter

Maps CLI commands to business logic:

```python
# src/cli/commands/research.py
from typer import Typer, Argument, Option
from src.managers.research import ResearchManager

research_app = Typer(help="Manage research projects")

@research_app.command("start")
async def start_research(
    goal: str = Argument(..., help="Research goal"),
    domain: Optional[str] = Option(None, "--domain"),
    count: int = Option(20, "--count"),
    format: str = Option("text", "--format")
):
    """Start a new research project."""
    # Get shared manager
    manager = get_research_manager()

    try:
        # Call shared business logic
        project = await manager.start_research(goal, domain, count)

        # Format for CLI output
        if format == "json":
            print(json.dumps(project.to_dict()))
        elif format == "yaml":
            print(yaml.dump(project.to_dict()))
        else:
            # Human-readable text
            print(f"✓ Research started")
            print(f"  ID: {project.id}")
            print(f"  Status: {project.status}")
            print(f"  Domain: {project.domain}")

        sys.exit(0)  # Success

    except ValueError as e:
        # Input validation error
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(64)
    except Exception as e:
        # Internal error
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(70)
```

### MCP Adapter

Maps MCP tools to business logic:

```python
# src/mcp/tools.py
from fastmcp import FastMCP, Context
from src.managers.research import ResearchManager

mcp = FastMCP("AI Co-Scientist")

@mcp.tool(scopes=["research:write"])
async def start_research(
    goal: str,
    domain: str | None = None,
    hypothesis_count: int = 20,
    context: Context = None
) -> dict:
    """Start new research project."""
    # Verify authentication
    if not context.has_scope("research:write"):
        raise PermissionError("research:write scope required")

    # Log action
    await context.log_action("start_research", {"goal": goal, "domain": domain})

    # Get shared manager
    manager = get_research_manager()

    try:
        # Call shared business logic (SAME AS CLI)
        project = await manager.start_research(goal, domain, hypothesis_count)

        # Return as dict for MCP (no CLI formatting)
        return project.to_dict()

    except ValueError as e:
        # Return error in MCP format
        raise CoScientistError("invalid_input", str(e))
```

## Code Organization

### Directory Structure

```
src/
├── cli/                     # CLI interface
│   ├── __init__.py
│   ├── main.py             # Typer app entry point
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── research.py     # Research commands
│   │   ├── hypotheses.py   # Hypothesis commands
│   │   ├── review.py       # Review commands
│   │   └── results.py      # Results commands
│   ├── formatters/
│   │   ├── __init__.py
│   │   ├── text.py         # Human-readable output
│   │   ├── json.py         # JSON output
│   │   └── yaml.py         # YAML output
│   └── auth.py             # CLI authentication (local + OAuth)
│
├── mcp/                     # MCP server interface
│   ├── __init__.py
│   ├── server.py           # FastMCP server
│   ├── tools.py            # Tool definitions
│   ├── resources.py        # Resource definitions
│   ├── prompts.py          # Prompt templates
│   └── auth.py             # MCP authentication (OAuth 2.1)
│
├── managers/               # Business logic layer (SHARED)
│   ├── __init__.py
│   ├── research.py         # ResearchManager
│   ├── hypotheses.py       # HypothesisManager
│   ├── review.py           # ReviewManager
│   └── ranking.py          # RankingManager
│
├── agents/                 # Agent layer (EXISTING)
│   ├── supervisor.py
│   ├── generation_agent.py
│   ├── reflection_agent.py
│   ├── ranking_agent.py
│   ├── evolution_agent.py
│   ├── proximity_agent.py
│   └── meta_review_agent.py
│
└── core/                   # Infrastructure (EXISTING)
    ├── task_queue.py
    ├── context_memory.py
    ├── models.py
    └── safety.py
```

## Testing Strategy

### Unit Tests (Managers)

Test business logic in isolation:

```python
# tests/unit/test_research_manager.py
import pytest
from src.managers.research import ResearchManager

@pytest.mark.asyncio
async def test_start_research():
    """Test ResearchManager.start_research()."""
    manager = ResearchManager(
        context_memory=MockContextMemory(),
        task_queue=MockTaskQueue(),
        supervisor=MockSupervisor()
    )

    project = await manager.start_research("Test goal", "biology")

    assert project.id.startswith("res_")
    assert project.goal == "Test goal"
    assert project.domain == "biology"
    assert project.status == "initializing"
```

### CLI Integration Tests

Test CLI commands:

```python
# tests/integration/test_cli_research.py
from typer.testing import CliRunner
from src.cli.main import app

runner = CliRunner()

def test_research_start_json():
    """Test CLI research start with JSON output."""
    result = runner.invoke(app, [
        "research", "start", "Test goal",
        "--domain", "biology",
        "--format", "json"
    ])

    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "research_id" in data
    assert data["goal"] == "Test goal"
```

### MCP Integration Tests

Test MCP tools:

```python
# tests/integration/test_mcp_research.py
from fastmcp.testing import MCPTestClient

@pytest.mark.asyncio
async def test_start_research_tool():
    """Test MCP start_research tool."""
    client = MCPTestClient(mcp)
    client.set_auth_context({
        "user_id": "test_user",
        "scopes": ["research:write"]
    })

    result = await client.call_tool(
        "start_research",
        goal="Test goal",
        domain="biology"
    )

    assert "research_id" in result
    assert result["goal"] == "Test goal"
```

### Consistency Tests

Verify CLI and MCP produce same results:

```python
@pytest.mark.asyncio
async def test_cli_mcp_consistency():
    """Test CLI and MCP produce identical results."""
    # CLI result
    cli_result = runner.invoke(app, [
        "research", "start", "Test goal",
        "--format", "json"
    ])
    cli_data = json.loads(cli_result.stdout)

    # MCP result
    mcp_result = await mcp_client.call_tool(
        "start_research",
        goal="Test goal"
    )

    # Both should have same fields (IDs will differ)
    assert set(cli_data.keys()) == set(mcp_result.keys())
    assert cli_data["goal"] == mcp_result["goal"]
    assert cli_data["status"] == mcp_result["status"]
```

## Alignment with Core Principles

### Expert-in-the-Loop (spec 002)
- Both interfaces support human intervention
- Transparent decision-making
- Audit trails maintained

### Safety Framework (spec 020)
- Shared validation logic
- Consistent safety enforcement
- All operations logged

### Scientific Success Criteria (spec 002)
- Identical quality metrics across interfaces
- Consistent hypothesis evaluation
- Same ranking algorithms

### Transparency (spec 002)
- Both interfaces provide full visibility
- State queryable from either interface
- Complete audit trails

## Migration Strategy

### Phase 1: Extract Business Logic (Week 1-2)

1. Create `src/managers/` directory
2. Extract `ResearchManager` from existing code
3. Update CLI to use `ResearchManager`
4. Verify tests pass
5. Repeat for other managers

### Phase 2: Implement MCP Server (Week 3-4)

1. Create `src/mcp/` directory
2. Implement FastMCP server
3. Define tools using shared managers
4. Add OAuth 2.1 authentication
5. Write MCP integration tests

### Phase 3: Add Resources and Prompts (Week 5)

1. Implement resource definitions
2. Create prompt templates
3. Test with Claude Desktop
4. Document integration

### Phase 4: Deployment (Week 6)

1. Create Docker containers
2. Set up Kubernetes manifests
3. Configure CI/CD pipelines
4. Deploy to production

## Conclusion

This integration architecture ensures that CLI and MCP interfaces share core business logic while providing distinct user experiences optimized for their respective audiences. The architecture:

- **Eliminates duplication** through shared managers
- **Ensures consistency** across interfaces
- **Simplifies testing** by isolating business logic
- **Enables future interfaces** (Web UI, API, etc.)
- **Maintains alignment** with system principles

Both interfaces interact with the same agents, Context Memory, and Task Queue, ensuring that the AI Co-Scientist system behaves consistently regardless of how it's accessed.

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

### 006 task queue behavior

# Task Queue Behavior Specification

**Type**: System Component  
**Interactions**: Supervisor Agent, Worker Processes, Context Memory

## Prerequisites
- Read: Multi-Agent Architecture Specification
- Read: Supervisor Agent Specification
- Understand: Asynchronous execution patterns and worker pool concepts

## Overview

The Task Queue is the central coordination mechanism that enables asynchronous, scalable execution of agent tasks in the AI Co-Scientist system. It manages the flow of work from the Supervisor Agent to Worker Processes, supporting continuous operation and flexible resource allocation.

## Core Behaviors

### 1. Task Lifecycle Management

The queue manages tasks through the following states:
- **Pending**: Task created and waiting for execution
- **Assigned**: Task assigned to a worker process
- **Executing**: Task being processed by an agent
- **Completed**: Task finished successfully
- **Failed**: Task execution failed
- **Retrying**: Task scheduled for retry after failure

State transitions:
```
Pending → Assigned → Executing → Completed
                   ↓           ↓
                   Failed → Retrying → Pending
```

### 2. Priority-Based Ordering

Tasks are ordered based on:
- **Priority Level**: High, Medium, Low (as assigned by Supervisor)
- **Creation Time**: FIFO within same priority level
- **Retry Count**: Failed tasks may have adjusted priority
- **Agent Type**: Certain agents may have inherent priority boosts

Priority rules:
- High priority tasks always execute before lower priorities
- Within same priority: older tasks execute first
- Starvation prevention: Low priority tasks eventually promote if waiting too long

### 3. Worker Assignment

The queue matches tasks to available workers:
- **Worker Registration**: Workers announce availability to queue
- **Task Matching**: Queue assigns next eligible task to available worker
- **Heartbeat Monitoring**: Workers send periodic heartbeats
- **Worker Timeout**: Tasks reassigned if worker stops responding

Assignment constraints:
- One task per worker at a time
- Tasks cannot be assigned to multiple workers
- Worker must acknowledge assignment within timeout period

### 4. Queue Capacity Management

The queue enforces capacity limits:
- **Maximum Queue Size**: Total task limit across all priorities
- **Priority Quotas**: Maximum tasks per priority level
- **Backpressure**: Supervisor notified when approaching limits
- **Overflow Handling**: Oldest low-priority tasks dropped if at capacity

Capacity behaviors:
- New high-priority tasks can displace low-priority tasks
- Queue depth metrics available for monitoring
- Configurable warning thresholds

## Inputs

### Task Submission
```
Task {
    id: unique_identifier
    agent_type: Generation|Reflection|Ranking|Evolution|Proximity|MetaReview
    priority: High|Medium|Low
    payload: agent-specific data
    dependencies: list of task_ids (optional)
    retry_policy: {max_attempts, backoff_strategy}
    timeout: maximum execution time
    created_at: timestamp
}
```

### Worker Commands
- **Register**: Worker announces availability with capabilities
- **Heartbeat**: Worker confirms active status
- **Complete**: Worker reports task completion with results
- **Fail**: Worker reports task failure with error details
- **Request**: Worker requests next available task

### Management Commands
- **Query**: Get queue status and metrics
- **Purge**: Remove tasks matching criteria
- **Pause**: Temporarily stop task assignment
- **Resume**: Restart task assignment
- **Rebalance**: Redistribute tasks among workers

## Outputs

### To Workers
```
Assignment {
    task: complete task object
    assignment_id: unique assignment identifier
    deadline: execution deadline timestamp
    acknowledgment_required_by: timestamp
}
```

### To Supervisor
```
QueueStatus {
    depth: {high: N, medium: N, low: N}
    workers: {active: N, idle: N, failed: N}
    throughput: tasks_per_minute
    average_wait_time: by_priority
    failed_tasks: recent_failures
    capacity_warnings: if approaching limits
}
```

### Task Results
```
TaskResult {
    task_id: original task identifier
    status: Completed|Failed
    result: agent-specific output (if completed)
    error: error details (if failed)
    execution_time: duration
    worker_id: executing worker
    completed_at: timestamp
}
```

## Queue Operations

### Core Operations

1. **Enqueue**: Add new task with validation
   - Validate task structure
   - Check capacity limits
   - Assign to appropriate priority queue
   - Trigger worker notification if idle workers exist

2. **Dequeue**: Retrieve next task for worker
   - Select highest priority available task
   - Check task dependencies satisfied
   - Mark task as assigned
   - Start assignment timeout timer

3. **Requeue**: Return task to queue
   - Used for retry after failure
   - Adjust priority based on retry policy
   - Reset task state to pending
   - Increment retry counter

### Advanced Operations

1. **Dependency Resolution**
   - Track task completion status
   - Only assign tasks with satisfied dependencies
   - Notify dependent tasks when prerequisites complete

2. **Dead Letter Queue**
   - Move permanently failed tasks to DLQ
   - Preserve failure history for analysis
   - Allow manual retry from DLQ

3. **Queue Persistence**
   - Periodic snapshots to Context Memory
   - Restore queue state after system restart
   - Maintain task ordering and state

## Error Handling

### Worker Failures
- **Timeout**: Reassign task if worker doesn't respond
- **Crash**: Detect missing heartbeats and reassign tasks
- **Partial Failure**: Allow worker to report partial progress

### Task Failures
- **Retry Logic**: Exponential backoff with jitter
- **Max Retries**: Move to dead letter queue after limit
- **Failure Patterns**: Track and report systematic failures

### System Failures
- **Queue Overflow**: Gracefully reject new tasks
- **Persistence Failure**: Continue operating, alert Supervisor
- **Recovery**: Restore from last checkpoint in Context Memory

## Performance Characteristics

### Latency Guarantees
- Task assignment: < 100ms for available worker
- State transitions: < 50ms
- Query operations: < 10ms

### Throughput
- Support 100+ concurrent workers
- Handle 1000+ tasks per minute
- Scale with worker pool size

### Reliability
- No task loss during normal operation
- At-most-once execution guarantee
- Eventual consistency for distributed state

## Monitoring and Observability

The queue exposes metrics for:
- Queue depth by priority
- Task wait times
- Worker utilization
- Failure rates by agent type
- Throughput and latency percentiles

Alerting triggers:
- Queue depth exceeds threshold
- Worker pool shrinks below minimum
- Failure rate exceeds acceptable level
- Tasks stuck in executing state

## Configuration

Queue behavior is configurable via:
```
QueueConfig {
    max_queue_size: 10000
    priority_quotas: {high: 1000, medium: 5000, low: 4000}
    worker_timeout: 300 seconds
    heartbeat_interval: 30 seconds
    retry_policy: {
        max_attempts: 3
        backoff_base: 2
        backoff_max: 300 seconds
    }
    persistence_interval: 60 seconds
    starvation_threshold: 3600 seconds
}
```

## Integration Points

### With Supervisor Agent
- Receives task creation requests
- Reports queue status and metrics
- Accepts queue management commands
- Provides backpressure signals

### With Worker Processes
- Manages worker lifecycle
- Assigns tasks to workers
- Collects task results
- Monitors worker health

### With Context Memory
- Persists queue state periodically
- Restores state after restart
- Stores dead letter queue
- Archives completed task history

## Example Scenarios

### Hypothesis Generation Burst
1. Supervisor creates 50 Generation tasks (medium priority)
2. Queue distributes across available workers
3. As workers complete, queue assigns remaining tasks
4. Queue reports completion metrics to Supervisor

### Tournament Scheduling
1. Supervisor creates Ranking tasks (high priority)
2. Queue ensures tournament tasks execute before others
3. Failed matches retry with same priority
4. Queue maintains tournament progress state

### System Recovery
1. System restarts after failure
2. Queue restores state from Context Memory
3. Workers re-register with queue
4. Incomplete tasks reassigned to workers
5. Processing continues from last checkpoint

## Error Recovery Behaviors

### Task Failure Recovery

```yaml
task_failure_handling:
  immediate_response:
    - "Log failure details with full context"
    - "Update task state to FAILED"
    - "Notify Supervisor of failure"
    - "Check retry policy eligibility"
    
  retry_decision:
    retryable_failures:
      - "Worker timeout"
      - "Temporary resource unavailable"
      - "Network errors"
      - "Transient API failures"
      
    non_retryable_failures:
      - "Invalid task parameters"
      - "Safety violation"
      - "Permanent resource errors"
      - "Maximum retries exceeded"
      
  retry_execution:
    backoff_strategy: "Exponential: 5s, 30s, 120s"
    priority_adjustment: "Maintain original priority"
    context_preservation: "Include failure history"
    worker_selection: "Prefer different worker"
```

### Worker Failure Recovery

```yaml
worker_failure_handling:
  detection:
    heartbeat_timeout: "30 seconds"
    task_timeout: "Agent-specific + buffer"
    health_check_failure: "3 consecutive failures"
    
  immediate_actions:
    - "Mark worker as FAILED"
    - "Reassign in-flight tasks"
    - "Update worker pool metrics"
    - "Alert monitoring system"
    
  task_reassignment:
    - "Return task to PENDING state"
    - "Increment failure count"
    - "Add worker failure note"
    - "Prioritize for quick reassignment"
    
  worker_replacement:
    - "Spawn replacement if below minimum"
    - "Rebalance load across remaining"
    - "Update capacity planning"
```

### Queue Overflow Recovery

```yaml
overflow_handling:
  prevention:
    warning_at: "80% capacity"
    critical_at: "95% capacity"
    
  overflow_response:
    preservation_priority:
      1: "High priority tasks"
      2: "Tasks with dependencies"
      3: "Recently created tasks"
      4: "Tasks with retry history"
      
    displacement_strategy:
      - "Move low priority to dead letter queue"
      - "Notify Supervisor of displaced tasks"
      - "Log displacement events"
      - "Attempt resubmission when space available"
```

### Dependency Failure Handling

```yaml
dependency_failures:
  detection:
    - "Monitor dependent task states"
    - "Check for circular dependencies"
    - "Timeout on dependency wait"
    
  resolution_strategies:
    missing_dependency:
      - "Wait up to timeout period"
      - "Mark as blocked if timeout"
      - "Notify Supervisor"
      
    failed_dependency:
      - "Cancel dependent task"
      - "Notify task creator"
      - "Optional: retry entire chain"
      
    circular_dependency:
      - "Detect cycle at submission"
      - "Reject task with error"
      - "Log dependency graph"
```

## Temporal Behavior Specifications

### Queue Operation Timing

```yaml
queue_timing:
  task_operations:
    submission_processing: "< 10ms"
    assignment_latency: "< 100ms"
    state_update: "< 5ms"
    query_response: "< 50ms"
    
  maintenance_operations:
    dead_letter_processing: "Every 5 minutes"
    metric_calculation: "Every 30 seconds"
    state_checkpoint: "Every 60 seconds"
    stale_task_cleanup: "Every 10 minutes"
    
  timeout_behaviors:
    worker_acknowledgment: "5 seconds"
    task_execution: "Agent-specific + 20%"
    dependency_wait: "Maximum 5 minutes"
    queue_operation: "30 seconds absolute max"
```

### Priority Escalation Timing

```yaml
priority_timing:
  starvation_prevention:
    low_priority_wait: "10 minutes"
    escalation_increment: "Medium after 10min, High after 20min"
    
  age_based_boost:
    threshold: "5 minutes in queue"
    boost_factor: "+10% priority score per minute"
    
  deadline_awareness:
    urgent_threshold: "< 2 minutes to deadline"
    immediate_execution: "Preempt lower priority"
```

## Conflict Resolution Protocols

### Concurrent Task Submission

```yaml
submission_conflicts:
  duplicate_detection:
    - "Hash task parameters"
    - "Check within time window"
    - "Merge or reject duplicates"
    
  ordering_guarantees:
    - "Total order via timestamp"
    - "Tie-breaker using task ID"
    - "Preserve submission order per agent"
    
  batch_submission:
    - "Atomic batch operations"
    - "All-or-nothing acceptance"
    - "Transactional semantics"
```

### Worker Assignment Conflicts

```yaml
assignment_conflicts:
  double_assignment_prevention:
    - "Exclusive task locking"
    - "Worker must confirm receipt"
    - "Automatic unlock on timeout"
    
  worker_preference:
    - "Affinity for similar tasks"
    - "Load balancing override"
    - "Failure isolation groups"
    
  race_condition_handling:
    - "Compare-and-swap assignment"
    - "Version numbers on tasks"
    - "Conflict logged for analysis"
```

## Quality Requirements

### Enhanced Requirements

#### Correctness
- Never lose or duplicate tasks
- Maintain strict priority ordering
- Honor all task dependencies
- Accurately track task states
- **Guarantee exactly-once execution**
- **Preserve task ordering within agent**

#### Performance
- Sub-second task assignment latency
- Linear scaling with worker count
- Minimal memory overhead per task
- Efficient priority queue operations
- **< 10ms conflict resolution**
- **< 1s recovery from worker failure**

#### Reliability
- Graceful degradation under load
- Automatic recovery from transient failures
- Clear failure reporting
- Comprehensive audit trail
- **99.99% task completion guarantee**
- **Zero task loss during recovery**
- **Automatic healing from partial failures**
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

Generated at: Fri Oct 17 10:57:14 CDT 2025
Task: Phase 16: Phase 16c: MCP Server (FastMCP) - 6 tasks (Create src/mcp/errors.py with custom MCPError classes, ...)
Selected specifications:        8 of       32 total

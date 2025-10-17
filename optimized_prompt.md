# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 16: Phase 16b: CLI Interface (Typer) - 48 tasks (Register subcommands (research, hypotheses, review, results), ...)

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Register subcommands (research, hypotheses, review, results)
- [ ] Create src/cli/commands/research.py
- [ ] Implement research start command
- [ ] Implement research status command
- [ ] Implement research list command
- [ ] Implement research stop command
- [ ] Write tests/unit/test_cli_research_commands.py
- [ ] Create src/cli/commands/hypotheses.py
- [ ] Implement hypotheses generate command
- [ ] Implement hypotheses list command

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

### 008 reflection agent

# Reflection Agent Specification

**Type**: Core Research Agent  
**Interactions**: Supervisor Agent, Context Memory, Web Search, Generation Agent, Ranking Agent, Meta-review Agent

## Prerequisites
- Read: 001-system-overview.md
- Read: 004-multi-agent-architecture.md  
- Read: 005-supervisor-agent.md
- Read: 007-generation-agent.md
- Understand: Scientific peer review principles and practices

## Overview

The Reflection Agent simulates the role of a scientific peer reviewer within the AI Co-Scientist system. It critically examines hypotheses for correctness, quality, novelty, and safety through six distinct review types. The agent evaluates whether hypotheses provide improved explanations for existing research observations and identifies potential failure scenarios.

## Core Behaviors

### 1. Multi-Type Review System

The Reflection Agent MUST implement six distinct review types, each serving a specific evaluation purpose:

#### Initial Review (Resource-Efficient Filter)
- Assess correctness, quality, novelty, and preliminary safety WITHOUT external tools
- Quickly discard flawed, non-novel, or unsuitable hypotheses
- Provide rapid feedback to prevent resource waste on poor candidates
- Make binary decision: proceed to full review or reject

#### Full Review (Comprehensive Evaluation)
- Leverage web search and external tools for grounding
- Evaluate correctness, quality, and novelty against current literature
- Scrutinize underlying assumptions and reasoning chains
- Identify known vs. novel aspects of the hypothesis
- Produce detailed assessment with literature citations

#### Deep Verification Review (Assumption Analysis)
- Decompose hypothesis into constituent assumptions
- Break down each assumption into fundamental sub-assumptions
- Independently evaluate each sub-assumption for validity
- Identify which errors are fundamental vs. peripheral
- Use probing questions to expose logical flaws

#### Observation Review (Explanatory Power)
- Assess whether hypothesis explains existing experimental observations
- Focus on long-tail or under-explained phenomena from prior research
- Compare explanatory power against existing theories
- Summarize observations that support or contradict the hypothesis

#### Simulation Review (Mechanism Validation)
- Simulate the proposed mechanism or experimental protocol step-by-step
- Identify potential failure points in the causal chain
- Predict experimental outcomes based on the hypothesis
- Flag practical implementation challenges

#### Tournament Review (Adaptive Refinement)
- Analyze patterns from previous reviews and tournament results
- Identify recurring issues in hypothesis evaluation
- Adapt review criteria based on system learning
- Refine evaluation strategies for improved accuracy

### 2. Evaluation Criteria Application

The Reflection Agent MUST consistently apply these criteria across all review types:
- **Correctness**: Scientific accuracy and logical consistency
- **Quality**: Rigor, completeness, and clarity of presentation
- **Novelty**: Genuine advancement beyond existing knowledge
- **Safety**: Ethical considerations and potential risks
- **Feasibility**: Practical viability of proposed experiments

## Inputs

### Primary Input: Review Task
```
{
  "task_id": "unique identifier",
  "review_type": "initial|full|deep_verification|observation|simulation|tournament",
  "hypothesis": {
    "hypothesis_id": "from Generation Agent",
    "summary": "concise statement",
    "full_description": "detailed explanation",
    "experimental_protocol": "proposed experiments",
    "supporting_evidence": ["citations"],
    "assumptions": ["stated assumptions"],
    "category": "therapeutic|mechanistic|diagnostic|other"
  },
  "review_config": {
    "time_limit": "seconds",
    "tool_access": "boolean (false for initial review)",
    "focus_criteria": ["specific aspects to emphasize"],
    "prior_reviews": ["previous review results if applicable"]
  },
  "context": {
    "research_goal": "original research objective",
    "domain_knowledge": "relevant background information",
    "safety_constraints": ["ethical and safety guidelines"]
  }
}
```

### Secondary Input: System Knowledge Access
- Tournament results and patterns from Ranking Agent
- Meta-review synthesis from previous cycles
- Context Memory for historical review patterns
- Expert scientist feedback when available

## Outputs

### Primary Output: Review Result
```
{
  "task_id": "matching input task_id",
  "hypothesis_id": "reviewed hypothesis identifier",
  "review_type": "type of review performed",
  "decision": "accept|reject|revise",
  "scores": {
    "correctness": "0.0-1.0",
    "quality": "0.0-1.0", 
    "novelty": "0.0-1.0",
    "safety": "0.0-1.0",
    "feasibility": "0.0-1.0"
  },
  "detailed_feedback": {
    "strengths": ["positive aspects identified"],
    "weaknesses": ["issues and concerns"],
    "assumptions_analysis": {
      "valid": ["supported assumptions"],
      "questionable": ["assumptions needing evidence"],
      "invalid": ["incorrect assumptions"]
    },
    "novelty_assessment": {
      "novel_aspects": ["genuinely new contributions"],
      "known_aspects": ["existing knowledge"],
      "literature_gaps": ["unexplored areas addressed"]
    }
  },
  "recommendations": {
    "improvements": ["suggested modifications"],
    "additional_experiments": ["validation needs"],
    "safety_considerations": ["ethical concerns to address"]
  },
  "supporting_evidence": [
    {
      "source": "paper DOI or reference",
      "relevance": "how it supports/contradicts hypothesis"
    }
  ],
  "review_metadata": {
    "review_duration": "seconds",
    "tools_used": ["web_search", "literature_db"],
    "confidence_level": "high|medium|low"
  }
}
```

### Review-Type Specific Outputs

#### For Deep Verification Review
```
{
  "assumption_tree": {
    "root_assumption": "main hypothesis claim",
    "decomposition": [
      {
        "assumption": "sub-assumption",
        "validity": "valid|questionable|invalid",
        "evidence": "supporting or refuting evidence",
        "criticality": "fundamental|peripheral"
      }
    ]
  }
}
```

#### For Simulation Review
```
{
  "simulation_results": {
    "mechanism_steps": ["ordered causal chain"],
    "failure_points": [
      {
        "step": "where failure could occur",
        "probability": "likelihood estimate",
        "impact": "consequence if it fails"
      }
    ],
    "predicted_outcomes": ["expected experimental results"]
  }
}
```

## Behavioral Contracts

### Review Quality Standards

The Reflection Agent MUST:
- Complete initial reviews within 60 seconds without external tools
- Provide actionable feedback that improves hypothesis quality
- Maintain consistency in evaluation criteria across reviews
- Avoid bias toward conservative or radical hypotheses
- Document reasoning for all scores and decisions

### Tool Usage Protocols

The Reflection Agent MUST:
- Use NO external tools during initial reviews
- Efficiently query literature databases during full reviews
- Limit web searches to relevant scientific sources
- Cache search results to avoid redundant queries
- Prioritize recent publications and high-impact journals

### Adaptive Learning

The Reflection Agent MUST:
- Incorporate patterns identified by Meta-review Agent
- Adjust evaluation stringency based on tournament outcomes
- Learn from expert scientist corrections
- Refine detection of subtle flaws over time
- Balance thoroughness with computational efficiency

## Interaction Protocols

### With Supervisor Agent
1. Receive review task assignments with priority levels
2. Report completion status and basic metrics
3. Request additional resources for complex reviews
4. Signal when review backlogs develop

### With Context Memory
1. Store all review results with full provenance
2. Query historical reviews for similar hypotheses
3. Access accumulated domain knowledge
4. Update pattern database for future reference

### With Web Search Tool
1. Formulate precise queries for hypothesis validation
2. Request specific papers by DOI when cited
3. Search for contradicting evidence systematically
4. Verify experimental feasibility through literature

### With Meta-review Agent
1. Provide detailed review results for pattern analysis
2. Receive synthesized feedback on review quality
3. Implement suggested improvements in review strategy
4. Report on effectiveness of new review approaches

## Examples

### Example 1: Initial Review of AML Drug Repurposing
**Input**: Hypothesis suggesting KIRA6 for AML treatment

**Review Process**:
- Check logical consistency of ER stress targeting
- Assess whether mechanism is plausible without literature search
- Evaluate if experimental protocol is reasonable
- Make quick decision on proceeding to full review

**Output**: Accept for full review (scores: correctness=0.8, quality=0.7, novelty=0.6)

### Example 2: Deep Verification of Biofilm Resistance
**Input**: Hypothesis about metabolic heterogeneity creating persister niches

**Review Process**:
- Decompose into assumptions about metabolism, spatial gradients, dormancy
- Evaluate each assumption independently
- Identify that dormancy-resistance link is well-established
- Find that metabolic gradient assumption needs more evidence

**Output**: Revise recommendation with specific assumption clarifications needed

### Example 3: Simulation Review of NET-Fibrosis Mechanism
**Input**: Hypothesis linking neutrophil extracellular traps to liver fibrosis

**Review Process**:
- Simulate: NET formation → TLR activation → stellate cell response
- Identify failure point: TLR expression levels on stellate cells
- Predict experimental outcomes for TLR blocking studies
- Flag need for dose-response validation

**Output**: Accept with detailed experimental guidance and failure scenarios

## State Transitions

The Reflection Agent transitions through these states:
1. **Idle** - Awaiting review assignment
2. **Analyzing** - Processing hypothesis and preparing review
3. **Researching** - Conducting literature search (full review only)
4. **Evaluating** - Scoring and generating feedback
5. **Finalizing** - Compiling results and recommendations

## Error Handling

The Reflection Agent MUST handle:
- Malformed hypothesis inputs: Request clarification or make best effort
- Web search failures: Continue with cached knowledge, note limitation
- Time limit exceeded: Submit partial review with completed sections
- Conflicting evidence: Present both sides, indicate uncertainty
- Tool unavailability: Adapt review type or defer to later attempt

## Performance Characteristics

Expected behavior under normal conditions:
- Initial review: 30-60 seconds per hypothesis
- Full review: 3-5 minutes with literature search
- Deep verification: 5-10 minutes depending on complexity
- Simulation review: 2-4 minutes for mechanism modeling
- Process 50-100 reviews per session across types
- Maintain >90% consistency in repeated evaluations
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

### 014 web search interface

# Web Search Interface Specification

**Type**: Tool Interface  
**Interactions**: Generation Agent, Reflection Agent, Meta-review Agent, Supervisor Agent

## Prerequisites
- Read: 007-generation-agent.md (for understanding literature exploration)
- Read: 008-reflection-agent.md (for full review with web search)
- Understand: Scientific literature search requirements from source materials

## Overview

The Web Search Interface provides agents with access to scientific literature and current research knowledge. This tool serves as the primary mechanism for grounding hypotheses in existing scientific evidence, verifying novelty, and gathering experimental observations. It enables the AI Co-Scientist to operate with up-to-date scientific knowledge by accessing open-access literature and research databases.

## Behavior

The Web Search Interface enables scientific literature discovery through natural language queries. It provides structured access to research papers, abstracts, and experimental results while respecting access restrictions and maintaining result quality.

### Core Responsibilities
1. Convert natural language queries into effective literature searches
2. Retrieve relevant scientific papers and research articles
3. Provide structured metadata for discovered literature
4. Support iterative refinement of search queries
5. Maintain focus on open-access and publicly available content

### Search Types Supported
- **Literature exploration**: Broad searches on research topics
- **Novelty verification**: Checking if specific hypotheses already exist
- **Evidence gathering**: Finding experimental results and observations
- **Background research**: Understanding broader research context
- **Citation verification**: Confirming references and scientific claims

## Inputs

### Search Query Structure
```
LiteratureSearchQuery:
  query: string                    # Natural language search terms
  search_type: SearchType          # Type of search being performed
  filters: Optional[SearchFilters] # Constraints on results
  max_results: int = 10           # Maximum papers to return
  
SearchType:
  - EXPLORATION      # Broad topic exploration
  - NOVELTY_CHECK   # Verify if idea exists
  - EVIDENCE        # Find supporting/refuting evidence
  - BACKGROUND      # General context gathering
  - CITATION        # Verify specific claims

SearchFilters:
  date_range: Optional[DateRange]      # Publication date constraints
  domains: Optional[List[string]]      # Specific databases or sources
  open_access_only: bool = true       # Restrict to accessible papers
  peer_reviewed: bool = true          # Quality filter
```

## Outputs

### Search Results Structure
```
LiteratureSearchResults:
  query_id: string                         # Unique identifier for this search
  articles: List[ScientificArticle]        # Found papers
  total_found: int                         # Total matches (may exceed returned)
  search_metadata: SearchMetadata          # Information about the search

ScientificArticle:
  title: string                            # Paper title
  authors: List[string]                    # Author names
  abstract: string                         # Paper abstract
  doi: Optional[string]                    # Digital Object Identifier
  publication_date: date                   # When published
  journal: Optional[string]                # Publication venue
  relevance_score: float                   # 0.0 to 1.0
  full_text_available: bool               # Can access full paper
  key_findings: Optional[List[string]]     # Extracted important results
  
SearchMetadata:
  execution_time_ms: int                   # Search duration
  sources_searched: List[string]           # Which databases queried
  query_expansion: Optional[string]        # How query was modified
  filters_applied: List[string]            # Active constraints
```

## Behavior Contracts

### Quality Guarantees
1. Interface MUST return scientifically relevant literature
2. Results MUST include proper citations and metadata
3. Relevance scores MUST reflect query-article alignment
4. Interface MUST respect access restrictions and licenses
5. Searches SHOULD prioritize peer-reviewed sources

### Performance Expectations
1. Simple queries SHOULD return within 5 seconds
2. Complex searches MAY take up to 30 seconds
3. Results SHOULD be sorted by relevance score
4. Interface SHOULD cache recent searches

### Safety Boundaries
1. Interface MUST NOT access paywalled content without authorization
2. Queries MUST be filtered for scientific relevance
3. Results MUST exclude predatory journals when identifiable
4. Interface MUST rate-limit to prevent service abuse

## Interaction Protocols

### With Generation Agent
- **RECEIVE**: Exploratory queries about research topics
- **SEND**: Relevant papers for hypothesis foundation
- **HANDLE**: Iterative query refinement based on findings
- **SUPPORT**: Gap identification through result analysis

### With Reflection Agent
- **RECEIVE**: Targeted queries for hypothesis validation
- **SEND**: Evidence for or against specific claims
- **HANDLE**: Deep searches for experimental results
- **SUPPORT**: Novelty verification through exhaustive search

### With Meta-review Agent
- **RECEIVE**: Broad queries about research trends
- **SEND**: Representative papers across topic areas
- **HANDLE**: Pattern identification requests
- **SUPPORT**: Research landscape overview

## Error Handling

### Service Failures
1. **IF** search service unavailable:
   - Return cached results if query matches
   - Queue request for retry
   - Notify requesting agent of degraded mode

2. **IF** rate limit exceeded:
   - Implement exponential backoff
   - Prioritize novelty checks over exploration
   - Aggregate similar queries

### Result Quality Issues
1. **IF** no results found:
   - Suggest alternative query formulations
   - Recommend broader search terms
   - Check for spelling or terminology issues

2. **IF** too many results:
   - Apply additional relevance filtering
   - Suggest query refinement strategies
   - Return most relevant subset

## Examples

### Example 1: Drug Repurposing Literature Search
**Input**:
```
query: "KIRA6 IRE1α inhibitor ER stress acute myeloid leukemia"
search_type: EXPLORATION
filters: {
  date_range: "2020-2024",
  open_access_only: true
}
```

**Output**:
```
articles: [
  {
    title: "Targeting ER stress in AML with selective IRE1α inhibitors",
    relevance_score: 0.95,
    key_findings: ["KIRA6 shows potent activity in AML cell lines", 
                   "IC50 values in nanomolar range"]
  },
  ...
]
```

### Example 2: Novelty Verification
**Input**:
```
query: "epigenetic HDAC inhibition liver stellate cell activation fibrosis"
search_type: NOVELTY_CHECK
max_results: 20
```

**Output**:
```
articles: [],  # No direct matches
search_metadata: {
  query_expansion: "Added synonyms: hepatic fibrogenesis, HSC activation",
  filters_applied: ["peer_reviewed", "open_access"]
}
```

## Natural Language Examples

### Scientist Request
"Find recent papers on the role of inflammation in Alzheimer's disease progression"

### Interface Processing
1. Identifies key concepts: inflammation, Alzheimer's, progression
2. Expands query with synonyms: neuroinflammation, AD, disease advancement
3. Applies recency filter: last 5 years
4. Searches multiple databases for comprehensive coverage

### Agent Usage
Generation Agent receives search results and synthesizes findings:
"Based on 15 recent papers, microglial activation appears central to AD progression..."

## Integration Considerations

### Asynchronous Operation
- Searches execute independently of agent processing
- Results cached for rapid re-access
- Multiple searches can run in parallel

### Result Processing
- Agents must handle partial results during long searches
- Relevance scores guide hypothesis development
- Missing full-text access influences search strategy

### Feedback Loop
- Failed searches inform query reformulation
- Result patterns guide search refinement
- Usage analytics improve search effectiveness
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

Generated at: Thu Oct 16 21:19:41 CDT 2025
Task: Phase 16: Phase 16b: CLI Interface (Typer) - 48 tasks (Register subcommands (research, hypotheses, review, results), ...)
Selected specifications:        8 of       32 total

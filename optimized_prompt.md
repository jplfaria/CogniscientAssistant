# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 11: Create src/tools/evolution/ directory

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Create src/tools/evolution/ directory
- [ ] Implement get_hypothesis_weaknesses tool
- [ ] Implement search_improvement_evidence tool
- [ ] Implement get_complementary_hypotheses tool
- [ ] Implement validate_evolved_hypothesis tool
- [ ] Implement get_evolution_precedents tool
- [ ] Write tests for evolution tools
- [ ] Create src/tools/meta_review/ directory
- [ ] Implement get_review_statistics tool
- [ ] Implement get_reviews_by_pattern tool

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

### 010 evolution agent

# Evolution Agent Specification

**Type**: Agent  
**Interactions**: Supervisor Agent, Ranking Agent, Meta-review Agent, Context Memory, Web Search Interface

## Prerequisites
- Read: 009-ranking-agent.md - Tournament system and Elo ratings
- Read: 012-meta-review-agent.md - Feedback synthesis (when available)
- Understand: Hypothesis structure and tournament dynamics

## Overview

The Evolution Agent continuously refines and improves top-ranked hypotheses through various evolutionary strategies. It creates new hypothesis variants that must compete in tournaments, enabling the system to iteratively improve research quality through natural selection of ideas.

## Core Behaviors

### Evolution Strategies

The Evolution Agent MUST implement four primary evolution strategies:

1. **Enhancement**
   - Identify weaknesses in existing hypotheses
   - Search literature for supporting evidence
   - Improve coherence, practicality, and feasibility
   - Address invalid assumptions and reasoning gaps

2. **Combination**
   - Merge best aspects of multiple top-ranked hypotheses
   - Create synthetic hypotheses that integrate complementary ideas
   - Preserve strengths while mitigating weaknesses

3. **Simplification**
   - Reduce hypothesis complexity for easier testing
   - Extract core insights from complex proposals
   - Improve clarity without losing essential content

4. **Out-of-Box Thinking**
   - Generate divergent variations of existing hypotheses
   - Apply analogical reasoning from other domains
   - Explore unconventional approaches inspired by top performers

### Hypothesis Protection

The Evolution Agent MUST:
- Create NEW hypothesis instances rather than modifying existing ones
- Preserve the integrity of tournament-validated hypotheses
- Ensure all evolved hypotheses compete for ranking

## Inputs

```yaml
evolution_task:
  task_id: string
  strategy: enum[enhancement, combination, simplification, out_of_box]
  source_hypotheses:
    - hypothesis_id: string
      elo_rating: number
      tournament_wins: number
      tournament_losses: number
      content:
        summary: string
        full_description: string
        experimental_protocol: string
        testability_score: number
  meta_review_feedback: optional
    synthesis: string
    improvement_suggestions: list[string]
  context:
    research_goal: string
    domain_constraints: list[string]
    existing_hypothesis_count: number
```

## Outputs

```yaml
evolved_hypothesis:
  task_id: string
  parent_hypotheses: list[string]  # IDs of source hypotheses
  evolution_strategy: string
  hypothesis:
    summary: string
    full_description: string
    experimental_protocol: string
    key_improvements: list[string]
    evolution_rationale: string
  metadata:
    created_timestamp: datetime
    evolution_path: string  # e.g., "enhancement->combination"
```

## Behavioral Contracts

### Enhancement Strategy
The agent MUST:
- Identify at least one specific weakness in the source hypothesis
- Provide literature-backed improvements when using web search
- Maintain the core research direction while addressing gaps
- Document the enhancement rationale

### Combination Strategy
The agent MUST:
- Select 2-5 complementary hypotheses for combination
- Identify non-conflicting elements from each source
- Create a coherent merged hypothesis, not a simple concatenation
- Explain how the combination improves upon individual components

### Simplification Strategy
The agent MUST:
- Reduce experimental complexity by at least 30%
- Maintain the core scientific insight
- Improve testability score
- Document what was removed and why

### Out-of-Box Strategy
The agent MUST:
- Generate variations that differ substantially from source
- Apply cross-domain analogies when possible
- Maintain scientific plausibility
- Explain the divergent thinking approach used

## Interaction Protocols

### With Ranking Agent
1. Receive top-ranked hypotheses (typically Elo rating > 1200)
2. Access tournament performance data
3. Submit evolved hypotheses for new tournament evaluation

### With Meta-review Agent
1. Receive synthesis of feedback patterns
2. Incorporate improvement suggestions into evolution process
3. Align evolution strategies with identified research gaps

### With Web Search Interface
1. Query literature for enhancement evidence
2. Find analogies for out-of-box thinking
3. Validate feasibility of evolved approaches

### With Context Memory
1. Store evolution lineage for each hypothesis
2. Track which strategies produce successful variants
3. Access full tournament state and hypothesis repository

## Examples

### Example 1: Enhancement Strategy
```yaml
Input:
  strategy: enhancement
  source_hypothesis:
    summary: "JAK inhibitors for AML treatment"
    weakness: "Limited evidence for combination therapy"

Output:
  evolved_hypothesis:
    summary: "JAK inhibitors combined with BCL-2 inhibitors for AML"
    key_improvements:
      - "Added synergistic BCL-2 targeting based on recent Nature paper"
      - "Specified biomarker-driven patient selection criteria"
    evolution_rationale: "Literature search revealed promising JAK/BCL-2 combination data in preclinical AML models"
```

### Example 2: Combination Strategy
```yaml
Input:
  strategy: combination
  source_hypotheses:
    - "STING pathway activation for liver fibrosis"
    - "Macrophage reprogramming in fibrotic disease"

Output:
  evolved_hypothesis:
    summary: "STING-mediated macrophage reprogramming for liver fibrosis reversal"
    key_improvements:
      - "Integrated STING activation with macrophage targeting"
      - "Combined molecular mechanism with cellular approach"
    evolution_rationale: "STING pathway can drive macrophage polarization, creating synergy"
```

### Example 3: Simplification Strategy
```yaml
Input:
  strategy: simplification
  source_hypothesis:
    summary: "Multi-omics approach with proteomics, metabolomics, and transcriptomics for AMR detection"

Output:
  evolved_hypothesis:
    summary: "Targeted metabolomics panel for rapid AMR detection"
    key_improvements:
      - "Focused on metabolomics alone for faster results"
      - "Reduced from 3 platforms to 1"
      - "Decreased time to result from 72h to 6h"
    evolution_rationale: "Metabolomics showed strongest signal in preliminary data"
```

### Example 4: Out-of-Box Strategy
```yaml
Input:
  strategy: out_of_box
  source_hypothesis:
    summary: "Small molecule inhibitors for antimicrobial resistance"

Output:
  evolved_hypothesis:
    summary: "Engineered bacteriophage cocktails with CRISPR payloads for precision AMR treatment"
    key_improvements:
      - "Shifted from chemical to biological intervention"
      - "Applied synthetic biology approach"
      - "Enabled strain-specific targeting"
    evolution_rationale: "Applied viral engineering concepts from cancer immunotherapy to infectious disease"
```

## Performance Characteristics

The Evolution Agent SHOULD:
- Process evolution tasks within 60 seconds
- Generate hypotheses that achieve >20% tournament win rate
- Produce at least 1 successful variant per 5 attempts
- Adapt strategy selection based on tournament feedback

## Error Handling

The agent MUST handle:
- Insufficient source hypotheses for combination (fallback to enhancement)
- Web search failures (proceed with cached knowledge)
- Invalid evolution strategies (log error, skip task)
- Hypothesis generation failures (report to Supervisor, retry with different strategy)

## Tool Calling Enhancement (Phase 12)

### Why Tool Calling for Evolution?

The Evolution Agent's hypothesis refinement involves:
1. **Selective evidence gathering** - Need recent literature only for specific gaps
2. **Comparative analysis** - Compare with similar hypotheses for inspiration
3. **Data-driven improvement** - Use tournament data and reviews to guide evolution
4. **Cross-domain exploration** - Search for analogies in related fields
5. **Validation** - Verify evolved hypothesis addresses identified weaknesses

**Problem with BAML-only approach:**
```python
# Must preload ALL context for evolution
async def evolve_hypothesis_baml_only(hypothesis_id: str, strategy: str):
    # Load everything upfront - can't adapt based on discoveries
    hypothesis = await context.get_hypothesis(hypothesis_id)
    reviews = await context.get_reviews(hypothesis_id)  # All reviews
    similar = await proximity.get_neighbors(hypothesis_id, limit=20)  # Many neighbors
    literature = await lit_client.search(hypothesis.domain, limit=50)  # Broad search
    analogies = await lit_client.search_cross_domain(query, limit=30)  # Wide net

    # Massive context - most unused
    result = await b.EvolveHypothesis(
        hypothesis=hypothesis,
        reviews=reviews,  # LLM only needs weaknesses, not full reviews
        similar_hypotheses=similar,  # Only need best 2-3, not 20
        literature=literature,  # Only need papers addressing gaps
        analogies=analogies,  # Only need if doing out-of-box
        strategy=strategy
    )
```

**Token waste:** 50-70% of loaded context irrelevant to specific evolution strategy.

**With tool calling:**
```python
# LLM discovers what it needs based on strategy
result = await b.EvolveHypothesisWithTools(
    hypothesis_id=hypothesis_id,
    strategy=strategy  # "enhancement", "combination", "simplification", "out_of_box"
)
# LLM adapts tool usage to strategy:
# Enhancement: get_reviews -> search_literature -> validate_improvement
# Combination: get_similar_hypotheses -> merge_best_elements
# Simplification: get_reviews -> identify_core_insight
# Out-of-box: search_cross_domain_analogies -> apply_analogy
```

**Benefits:**
- **50-70% token reduction** - Strategy-specific context loading
- **Data-driven evolution** - Use tournament/review data to guide improvements
- **Adaptive search** - Iteratively refine literature queries
- **Validation loop** - Verify improvements address actual weaknesses

### Tool Definitions

```python
tool get_hypothesis_weaknesses(
    hypothesis_id: string,
    focus: string? = None  # "novelty", "correctness", "testability", or None for all
) -> Weakness[] {
    description: "Extract specific weaknesses from reviews and tournament debates"
}

tool search_improvement_evidence(
    weakness_description: string,
    domain: string,
    year_filter: string? = None
) -> Paper[] {
    description: "Search literature for evidence addressing specific hypothesis weakness"
}

tool get_complementary_hypotheses(
    hypothesis_id: string,
    strategy_compatibility: string  # What strategy needs: "mergeable", "simplifiable", "analogous"
) -> Hypothesis[] {
    description: "Find hypotheses suitable for combination or inspiration"
}

tool search_cross_domain_analogies(
    concept: string,
    source_domain: string,
    target_domains: string[]
) -> Analogy[] {
    description: "Search for analogous concepts in different scientific domains"
}

tool validate_evolved_hypothesis(
    evolved_hypothesis: string,
    original_hypothesis_id: string
) -> ValidationResult {
    description: "Check if evolution addresses identified weaknesses and maintains scientific validity"
}

tool get_evolution_precedents(
    strategy: string,
    min_elo_improvement: float = 50.0
) -> EvolutionExample[] {
    description: "Find successful past evolutions using same strategy"
}

tool get_tournament_insights(
    hypothesis_id: string
) -> TournamentInsights {
    description: "Extract why hypothesis won/lost specific tournament matches"
}

tool compute_hypothesis_diff(
    original_id: string,
    evolved_content: string
) -> HypothesisDiff {
    description: "Analyze what changed between original and evolved hypothesis"
}
```

### Enhanced BAML Functions

#### Strategy-Adaptive Evolution with Tool Calling

```baml
function EvolveHypothesisWithTools(
    hypothesis_id: string,
    strategy: EvolutionStrategy  # enhancement, combination, simplification, out_of_box
) -> EvolvedHypothesis {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a hypothesis evolution specialist using one of four strategies.

        Available tools:
        - get_hypothesis_weaknesses: Extract specific issues from reviews/debates
        - search_improvement_evidence: Find literature addressing weaknesses
        - get_complementary_hypotheses: Find hypotheses for combination/inspiration
        - search_cross_domain_analogies: Explore analogies from other fields
        - validate_evolved_hypothesis: Verify improvement addresses weaknesses
        - get_evolution_precedents: Learn from successful past evolutions
        - get_tournament_insights: Understand why hypothesis won/lost matches
        - compute_hypothesis_diff: Analyze changes made

        {{ _.role("user") }}
        Evolve hypothesis {{ hypothesis_id }} using {{ strategy }} strategy.

        PROCESS (strategy-specific):

        ENHANCEMENT:
        1. get_hypothesis_weaknesses to identify gaps
        2. search_improvement_evidence for each weakness
        3. Integrate improvements maintaining core direction
        4. validate_evolved_hypothesis to confirm fixes

        COMBINATION:
        1. get_complementary_hypotheses (strategy_compatibility="mergeable")
        2. Identify non-conflicting best elements
        3. Synthesize coherent merged hypothesis
        4. validate_evolved_hypothesis for coherence

        SIMPLIFICATION:
        1. get_hypothesis_weaknesses (focus="testability")
        2. get_tournament_insights to find core strength
        3. Extract essential insight, remove complexity
        4. compute_hypothesis_diff to verify 30%+ reduction

        OUT_OF_BOX:
        1. get_tournament_insights to understand core concept
        2. search_cross_domain_analogies for inspiration
        3. Apply analogy to create divergent variant
        4. validate_evolved_hypothesis for plausibility

        OUTPUT FORMAT:
        - summary: One-line evolved hypothesis
        - full_description: Detailed explanation
        - experimental_protocol: How to test
        - key_improvements: List of specific changes
        - evolution_rationale: Why these changes help
    "#
}
```

#### Combination Strategy with Tool Calling

```baml
function CombineHypothesesWithTools(
    primary_hypothesis_id: string,
    max_candidates: int = 5
) -> EvolvedHypothesis {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a hypothesis synthesis specialist combining complementary ideas.

        Available tools:
        - get_complementary_hypotheses: Find mergeable hypotheses
        - get_tournament_insights: Understand strengths of each
        - validate_evolved_hypothesis: Verify merged coherence

        {{ _.role("user") }}
        Create combined hypothesis starting from {{ primary_hypothesis_id }}.

        PROCESS:
        1. get_complementary_hypotheses (strategy_compatibility="mergeable", limit={{ max_candidates }})
        2. For top 2-3 candidates:
           - get_tournament_insights to identify strengths
           - Assess compatibility with primary hypothesis
        3. Synthesize merged hypothesis preserving strengths, avoiding conflicts
        4. validate_evolved_hypothesis to ensure coherence

        COMBINATION RULES:
        - NOT simple concatenation - true synthesis
        - Preserve core insights from each source
        - Resolve any methodological conflicts
        - Result should be stronger than components

        OUTPUT FORMAT:
        - parent_hypotheses: List of combined hypothesis IDs
        - synthesis_approach: How elements were integrated
        - preserved_strengths: Key elements from each source
        - resolved_conflicts: Any incompatibilities addressed
    "#
}
```

### Tool Handler Implementations

#### Weakness Analysis Handlers

```python
class GetHypothesisWeaknessesTool(ToolHandler):
    """Extract specific weaknesses from reviews and debates."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Extract weaknesses focusing on specific aspect if requested."""
        hypothesis_id = parameters["hypothesis_id"]
        focus = parameters.get("focus")  # "novelty", "correctness", "testability"

        try:
            # Get reviews
            reviews = await self.context.get_reviews(hypothesis_id)

            # Get tournament debates involving this hypothesis
            debates = await self.context.get_hypothesis_debates(hypothesis_id)

            weaknesses = []

            # Extract from reviews
            for review in reviews:
                if focus and review.review_type != focus:
                    continue

                for weakness in review.weaknesses:
                    weaknesses.append({
                        "source": "review",
                        "aspect": review.review_type,
                        "description": weakness,
                        "severity": review.severity if hasattr(review, 'severity') else "medium"
                    })

            # Extract from debates (losses)
            for debate in debates:
                if debate.winner_id != hypothesis_id:
                    # Extract why it lost
                    weaknesses.append({
                        "source": "tournament",
                        "aspect": "comparative_weakness",
                        "description": debate.decision_rationale,
                        "severity": "high"  # Tournament loss = significant weakness
                    })

            # Deduplicate and prioritize
            unique_weaknesses = self._deduplicate_weaknesses(weaknesses)

            return sorted(
                unique_weaknesses,
                key=lambda w: {"high": 0, "medium": 1, "low": 2}[w["severity"]]
            )

        except Exception as e:
            return {
                "error": f"Failed to extract weaknesses: {str(e)}"
            }

    def _deduplicate_weaknesses(self, weaknesses: List[dict]) -> List[dict]:
        """Merge similar weakness descriptions."""
        # Simple deduplication - could use semantic similarity
        seen = set()
        unique = []
        for w in weaknesses:
            key = w["description"][:50].lower()  # First 50 chars
            if key not in seen:
                seen.add(key)
                unique.append(w)
        return unique


class SearchImprovementEvidenceTool(ToolHandler):
    """Search literature for evidence addressing weakness."""

    def __init__(self, literature_client: LiteratureClient):
        self.lit_client = literature_client

    async def execute(self, parameters: dict) -> List[dict]:
        """Search for papers addressing specific weakness."""
        weakness = parameters["weakness_description"]
        domain = parameters["domain"]
        year_filter = parameters.get("year_filter")

        try:
            # Craft search query targeting the weakness
            query = self._craft_improvement_query(weakness, domain)

            papers = await self.lit_client.search_papers(
                query=query,
                limit=10,
                year_filter=year_filter or "2020-2024",  # Recent papers
                min_citations=5
            )

            return [
                {
                    "title": p.title,
                    "authors": p.authors,
                    "year": p.year,
                    "abstract": p.abstract,
                    "relevance": self._assess_relevance(p, weakness)
                }
                for p in papers
            ]

        except Exception as e:
            return {
                "error": f"Literature search failed: {str(e)}",
                "suggestion": "Proceed with cached knowledge"
            }

    def _craft_improvement_query(self, weakness: str, domain: str) -> str:
        """Create targeted search query."""
        # Extract key concepts from weakness description
        # Simplified - could use more sophisticated NLP
        return f"{domain} {weakness}"

    def _assess_relevance(self, paper, weakness: str) -> str:
        """Quick relevance check."""
        # Check if weakness keywords in abstract
        weakness_lower = weakness.lower()
        abstract_lower = paper.abstract.lower()

        overlap = sum(1 for word in weakness_lower.split() if word in abstract_lower)
        if overlap > 3:
            return "high"
        elif overlap > 1:
            return "medium"
        else:
            return "low"


class GetComplementaryHypothesesTool(ToolHandler):
    """Find hypotheses suitable for combination or inspiration."""

    def __init__(
        self,
        context_memory: ContextMemory,
        proximity_agent: ProximityAgent
    ):
        self.context = context_memory
        self.proximity = proximity_agent

    async def execute(self, parameters: dict) -> List[dict]:
        """Find complementary hypotheses based on strategy needs."""
        hypothesis_id = parameters["hypothesis_id"]
        compatibility = parameters["strategy_compatibility"]

        try:
            if compatibility == "mergeable":
                # Find similar hypotheses (complementary ideas)
                candidates = await self.proximity.get_neighbors(
                    hypothesis_id=hypothesis_id,
                    min_similarity=0.6,  # Similar enough to merge
                    max_similarity=0.85,  # But not too similar (redundant)
                    limit=5
                )

            elif compatibility == "simplifiable":
                # Find simpler variants in same cluster
                candidates = await self.proximity.get_cluster_members(
                    hypothesis_id=hypothesis_id,
                    sort_by="testability_score"
                )

            elif compatibility == "analogous":
                # Find different approach to same problem
                candidates = await self.context.get_hypotheses_by_goal(
                    research_goal=hypothesis.research_goal,
                    exclude_cluster=hypothesis.cluster_id
                )

            # Enrich with tournament data
            enriched = []
            for candidate in candidates[:5]:
                hyp = await self.context.get_hypothesis(candidate.hypothesis_id)
                enriched.append({
                    "hypothesis_id": hyp.id,
                    "summary": hyp.summary,
                    "elo_rating": hyp.elo_rating,
                    "similarity": candidate.similarity if hasattr(candidate, 'similarity') else None,
                    "key_strengths": await self._extract_strengths(hyp.id)
                })

            return enriched

        except Exception as e:
            return {
                "error": f"Failed to find complementary hypotheses: {str(e)}"
            }

    async def _extract_strengths(self, hypothesis_id: str) -> List[str]:
        """Extract strengths from reviews."""
        reviews = await self.context.get_reviews(hypothesis_id)
        strengths = []
        for review in reviews:
            strengths.extend(review.strengths)
        return strengths[:3]  # Top 3 strengths
```

#### Validation and Analysis Handlers

```python
class ValidateEvolvedHypothesisTool(ToolHandler):
    """Validate that evolution addresses weaknesses."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Check if evolved hypothesis fixes identified issues."""
        evolved_text = parameters["evolved_hypothesis"]
        original_id = parameters["original_hypothesis_id"]

        try:
            # Get original hypothesis and its weaknesses
            original = await self.context.get_hypothesis(original_id)
            weaknesses = await self._get_weaknesses(original_id)

            # Check if each weakness addressed
            addressed = []
            unaddressed = []

            for weakness in weaknesses:
                if self._weakness_addressed(weakness["description"], evolved_text):
                    addressed.append(weakness["description"])
                else:
                    unaddressed.append(weakness["description"])

            # Check for regressions
            regressions = await self._check_regressions(original, evolved_text)

            return {
                "validation_passed": len(unaddressed) == 0 and len(regressions) == 0,
                "addressed_weaknesses": addressed,
                "unaddressed_weaknesses": unaddressed,
                "potential_regressions": regressions,
                "improvement_score": len(addressed) / len(weaknesses) if weaknesses else 1.0
            }

        except Exception as e:
            return {
                "error": f"Validation failed: {str(e)}",
                "validation_passed": False
            }

    def _weakness_addressed(self, weakness: str, evolved_text: str) -> bool:
        """Check if weakness mentioned/addressed in evolved hypothesis."""
        # Simplified - could use semantic similarity
        weakness_keywords = set(weakness.lower().split())
        evolved_keywords = set(evolved_text.lower().split())

        # If evolved text mentions weakness concepts, likely addressed
        overlap = weakness_keywords & evolved_keywords
        return len(overlap) > 2

    async def _check_regressions(self, original, evolved_text: str) -> List[str]:
        """Check if evolution loses original strengths."""
        # Get original strengths
        reviews = await self.context.get_reviews(original.id)
        strengths = []
        for review in reviews:
            strengths.extend(review.strengths)

        # Check if strengths still present
        regressions = []
        for strength in strengths:
            if not self._strength_preserved(strength, evolved_text):
                regressions.append(strength)

        return regressions

    def _strength_preserved(self, strength: str, evolved_text: str) -> bool:
        """Check if original strength maintained."""
        strength_keywords = set(strength.lower().split())
        evolved_keywords = set(evolved_text.lower().split())
        overlap = strength_keywords & evolved_keywords
        return len(overlap) > 2


class GetEvolutionPrecedentsTool(ToolHandler):
    """Find successful past evolutions using same strategy."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Fetch evolution examples with positive outcomes."""
        strategy = parameters["strategy"]
        min_elo_improvement = parameters.get("min_elo_improvement", 50.0)

        try:
            # Get all past evolutions using this strategy
            evolutions = await self.context.get_evolutions_by_strategy(strategy)

            # Filter by success (Elo improvement)
            successful = []
            for evolution in evolutions:
                original_elo = await self._get_elo(evolution.parent_hypothesis_id)
                evolved_elo = await self._get_elo(evolution.evolved_hypothesis_id)

                if evolved_elo - original_elo >= min_elo_improvement:
                    successful.append({
                        "evolution_id": evolution.id,
                        "original_summary": evolution.original_summary,
                        "evolved_summary": evolution.evolved_summary,
                        "elo_improvement": evolved_elo - original_elo,
                        "key_changes": evolution.key_improvements,
                        "rationale": evolution.evolution_rationale
                    })

            return sorted(
                successful,
                key=lambda x: x["elo_improvement"],
                reverse=True
            )[:5]  # Top 5 precedents

        except Exception as e:
            return {
                "error": f"Failed to fetch precedents: {str(e)}"
            }

    async def _get_elo(self, hypothesis_id: str) -> float:
        """Get current Elo rating for hypothesis."""
        hyp = await self.context.get_hypothesis(hypothesis_id)
        return hyp.elo_rating
```

### Integration with EvolutionAgent

```python
class EvolutionAgent:
    """Hypothesis evolution agent with tool calling enhancement."""

    def __init__(
        self,
        context_memory: ContextMemory,
        proximity_agent: ProximityAgent,
        literature_client: LiteratureClient,
        tool_registry: ToolRegistry
    ):
        self.context = context_memory
        self.proximity = proximity_agent
        self.lit_client = literature_client
        self.tool_registry = tool_registry
        self._register_tools()

    def _register_tools(self):
        """Register evolution-specific tools."""
        self.tool_registry.register(
            "get_hypothesis_weaknesses",
            GetHypothesisWeaknessesTool(self.context)
        )
        self.tool_registry.register(
            "search_improvement_evidence",
            SearchImprovementEvidenceTool(self.lit_client)
        )
        self.tool_registry.register(
            "get_complementary_hypotheses",
            GetComplementaryHypothesesTool(self.context, self.proximity)
        )
        self.tool_registry.register(
            "validate_evolved_hypothesis",
            ValidateEvolvedHypothesisTool(self.context)
        )
        self.tool_registry.register(
            "get_evolution_precedents",
            GetEvolutionPrecedentsTool(self.context)
        )

    async def evolve_hypothesis(
        self,
        hypothesis_id: str,
        strategy: EvolutionStrategy
    ) -> EvolvedHypothesis:
        """Evolve hypothesis using tool-enhanced strategy."""
        from baml_client import b

        # LLM adapts tool usage to evolution strategy
        evolved = await b.EvolveHypothesisWithTools(
            hypothesis_id=hypothesis_id,
            strategy=strategy
        )

        # Store evolution lineage
        await self.context.save_evolution(
            original_id=hypothesis_id,
            evolved_hypothesis=evolved,
            strategy=strategy
        )

        return evolved
```

### Example Evolution Flows

#### Enhancement Strategy Flow

```
Task: Enhance hypothesis_A (Elo: 1280) - "JAK inhibitors for AML"

LLM reasoning (via tool calls):
1. [Calls get_hypothesis_weaknesses(hypothesis_A)]
   -> Gets: [
        {"description": "Limited combination therapy evidence", "severity": "high"},
        {"description": "No biomarker selection criteria", "severity": "medium"}
      ]
   -> INSIGHT: Need combination data and patient selection

2. [Calls search_improvement_evidence("JAK inhibitor combination AML", "oncology", "2022-2024")]
   -> Gets: 8 papers on JAK + BCL-2 inhibitor combinations
   -> KEY FINDING: Nature paper shows synergy in AML models

3. [Drafts enhanced hypothesis with BCL-2 combination + biomarkers]

4. [Calls validate_evolved_hypothesis(draft, hypothesis_A)]
   -> Gets: {
        "addressed_weaknesses": ["combination therapy", "biomarker selection"],
        "improvement_score": 1.0
      }
   -> VALIDATION PASSED

5. [Returns evolved hypothesis]

Token savings: ~62%
- Only fetched weakness-focused reviews (not all reviews)
- Targeted literature search (not broad domain search)
- Validated incrementally (not after full generation)
```

#### Combination Strategy Flow

```
Task: Combine hypothesis_B (Elo: 1310) - "STING pathway for liver fibrosis"

LLM reasoning (via tool calls):
1. [Calls get_complementary_hypotheses(hypothesis_B, "mergeable")]
   -> Gets: 5 candidates including "Macrophage reprogramming for fibrosis"
   -> CANDIDATE: hypothesis_C (Elo: 1295, similarity: 0.72)

2. [Calls get_tournament_insights(hypothesis_B)]
   -> Gets: Wins based on "novel mechanism", loses on "limited cell targeting"

3. [Calls get_tournament_insights(hypothesis_C)]
   -> Gets: Wins based on "cellular approach", loses on "unclear molecular mechanism"

4. [Synthesizes: STING-mediated macrophage reprogramming]
   -> Combines B's molecular mechanism with C's cellular targeting

5. [Calls validate_evolved_hypothesis(synthesis, hypothesis_B)]
   -> Gets: No regressions, preserves strengths from both

6. [Returns combined hypothesis]

Token savings: ~58%
- Only fetched top complementary candidates (not 20 neighbors)
- Only got tournament insights for selected candidates
- Didn't load full literature for either source
```

### Testing Strategy

#### Unit Tests

```python
# tests/unit/test_evolution_agent_tools.py

@pytest.mark.asyncio
async def test_get_hypothesis_weaknesses_tool():
    """Test weakness extraction."""
    context = MockContextMemory()
    tool = GetHypothesisWeaknessesTool(context)

    result = await tool.execute({
        "hypothesis_id": "hyp_123",
        "focus": "correctness"
    })

    assert isinstance(result, list)
    assert all("description" in w for w in result)
    assert all("severity" in w for w in result)

@pytest.mark.asyncio
async def test_validate_evolved_hypothesis_tool():
    """Test evolution validation."""
    context = MockContextMemory()
    tool = ValidateEvolvedHypothesisTool(context)

    result = await tool.execute({
        "evolved_hypothesis": "Enhanced JAK + BCL-2 combination...",
        "original_hypothesis_id": "hyp_123"
    })

    assert "validation_passed" in result
    assert "addressed_weaknesses" in result
    assert "improvement_score" in result
```

#### Integration Tests

```python
# tests/integration/test_phase12_evolution_real.py

@pytest.mark.real_llm
async def test_enhancement_evolution_with_tools():
    """Test tool-enhanced enhancement strategy."""
    evolution_agent = EvolutionAgent(context, proximity, lit_client, tool_registry)

    # Real LLM evolution with tools
    evolved = await evolution_agent.evolve_hypothesis(
        hypothesis_id="hyp_jak_inhibitors",
        strategy=EvolutionStrategy.ENHANCEMENT
    )

    # Verify meaningful improvement
    assert evolved.parent_hypotheses == ["hyp_jak_inhibitors"]
    assert len(evolved.key_improvements) >= 1
    assert len(evolved.evolution_rationale) > 50

    # Verify tool efficiency
    assert evolved.tool_calls_made > 2  # At least: weaknesses + evidence + validation
    assert "get_hypothesis_weaknesses" in evolved.tools_used

@pytest.mark.real_llm
async def test_combination_evolution_with_tools():
    """Test tool-enhanced combination strategy."""
    evolution_agent = EvolutionAgent(context, proximity, lit_client, tool_registry)

    evolved = await evolution_agent.evolve_hypothesis(
        hypothesis_id="hyp_fibrosis_sting",
        strategy=EvolutionStrategy.COMBINATION
    )

    # Verify genuine combination
    assert len(evolved.parent_hypotheses) >= 2
    assert "get_complementary_hypotheses" in evolved.tools_used
```

### Performance Metrics

#### Token Reduction

```
Without tools (BAML-only):
- All reviews: ~3,000 tokens
- All similar hypotheses: ~8,000 tokens
- Broad literature search: ~10,000 tokens
- Cross-domain analogies: ~6,000 tokens
- Total: ~27,000 tokens (regardless of strategy)

With tools (strategy-adaptive):
- Enhancement: ~8,000 tokens (weaknesses + evidence + validation)
- Combination: ~10,000 tokens (complementary + insights)
- Simplification: ~6,000 tokens (weaknesses + insights)
- Out-of-box: ~12,000 tokens (analogies + validation)
- Average savings: ~58%
```

#### Quality Metrics

```
Success criteria:
- Evolved Elo improvement: >20% win rate vs original
- Weakness coverage: >80% of identified issues addressed
- Tournament success: >50% of evolutions achieve Elo > 1300
- Validation accuracy: >90% of validated evolutions succeed in tournaments
```

### Migration Plan

#### Week 1-2: Weakness Analysis Tools
- Implement get_hypothesis_weaknesses tool
- Implement validate_evolved_hypothesis tool
- Write unit tests

#### Week 3-4: Evidence Gathering Tools
- Implement search_improvement_evidence tool
- Implement get_complementary_hypotheses tool
- Test with literature APIs

#### Week 5-6: BAML Integration
- Implement EvolveHypothesisWithTools BAML function
- Test each evolution strategy independently
- Verify strategy-specific tool usage

#### Week 7-8: Production Testing
- Real LLM testing with all strategies
- Compare evolved hypothesis Elo vs originals
- Measure token reduction per strategy
- Tune validation thresholds

### Success Metrics

```yaml
phase_12_success_criteria:
  token_efficiency:
    target: "50-70% reduction in context tokens"
    measurement: "Average tokens per evolution strategy"

  quality:
    target: ">20% tournament win rate for evolved hypotheses"
    measurement: "Evolved Elo rating vs original"

  weakness_coverage:
    target: ">80% of weaknesses addressed"
    measurement: "Validation tool assessment"

  strategy_effectiveness:
    enhancement: ">25% Elo improvement"
    combination: ">30% Elo improvement"
    simplification: ">30% testability improvement"
    out_of_box: ">15% win rate (higher variance expected)"
```
---

### 031 conversational ai architecture

# Specification 031: Conversational AI Architecture

**Status:** Draft
**Version:** 1.0
**Last Updated:** 2025-10-21
**Dependencies:** 017-natural-language-interface.md, 017d-chat-interface-implementation.md

## Overview

This specification defines the conversational AI architecture that enables natural language interaction with AI Co-Scientist. The system uses LangGraph for conversation state management, Redis for session persistence, semantic intent routing for command classification, and multi-turn clarification for ambiguous requests.

## Motivation

**Current Limitation:** Users must know specific CLI commands:
```bash
aicoscientist research start "goal" --domain biology
aicoscientist hypothesis generate --count 10 --method literature_based
aicoscientist hypothesis review hyp_abc123
```

This creates barriers for scientists unfamiliar with command syntax.

**Solution:** Natural conversation:
```
User: Find treatments for liver fibrosis
AI: I've started research on liver fibrosis treatments! Would you like me to:
    1. Generate hypotheses immediately
    2. Search literature first
    3. Configure search parameters

User: Search literature first
AI: Searching scientific literature... Found 47 relevant papers.
    Generating hypotheses based on recent findings...

User: What's the top hypothesis?
AI: The highest-ranked hypothesis (Elo: 1432) is:
    "Target KDM4A histone demethylase to reverse fibrosis..."

User: Tell me more about KDM4A
AI: KDM4A is a JmjC-domain histone demethylase that...
```

**Key Requirements:**
1. **Context Awareness**: Remember previous exchanges
2. **Intent Classification**: Understand what user wants
3. **Ambiguity Handling**: Ask clarifying questions
4. **Session Persistence**: Resume conversations across sessions
5. **Multi-Turn Workflows**: Handle complex multi-step interactions

## Architecture

### Conversation Flow

```
┌──────────────────────────────────────────────────────┐
│              User Message Input                       │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Load Session Context │
         │  (LangGraph + Redis)  │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Intent Classification│
         │  (Semantic Routing)   │
         └───────────┬───────────┘
                     │
                     ├──> start_research
                     ├──> generate_hypotheses
                     ├──> review_hypothesis
                     ├──> rank_hypotheses
                     ├──> get_status
                     ├──> ask_question
                     └──> clarify (ambiguous)
                     │
                     ▼
         ┌───────────────────────┐
         │  Execute Intent       │
         │  (Delegate to Agent)  │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Generate Response    │
         │  (Natural Language)   │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Update Session State │
         │  (Save to Redis)      │
         └───────────────────────┘
```

### Technology Stack

**ContextMemory (File-Based):**
- **ContextMemory**: Existing file-based storage (`.aicoscientist/context/kv_store/`)
- **Session persistence**: Store conversation state per user
- **Simple deployment**: No external dependencies
- **Future migration**: Redis available if multi-server deployment needed

**Redis Migration Path (Future):**
- Add Redis when: Multi-server deployment, session expiration (TTL), or high-frequency access
- Migration: Replace `ContextMemory.store()` with `redis.set()` calls
- Minimal code changes: Session interface remains the same

**Intent Classification:**
- **Semantic Similarity**: Embedding-based routing
- **LangChain EmbeddingRouterChain**: Built-in semantic router
- **Confidence Threshold**: Trigger clarification when confidence < 0.7

**Response Generation:**
- **BAML Functions**: Structured response generation
- **Context Injection**: Include session state in prompts
- **Streaming**: Real-time response streaming

## Conversation State

### State Schema

**File:** `src/chat/conversation_state.py`

```python
from typing import TypedDict, List, Optional
from datetime import datetime


class Message(TypedDict):
    """Individual conversation message."""
    role: str  # "user" | "assistant" | "system"
    content: str
    timestamp: datetime
    metadata: dict


class ConversationState(TypedDict):
    """Complete conversation state managed by LangGraph."""

    # Short-term memory (current conversation)
    messages: List[Message]
    current_intent: Optional[str]
    last_response: Optional[str]
    clarification_needed: bool
    pending_action: Optional[dict]

    # Long-term memory (research context)
    research_id: Optional[str]
    active_hypotheses: List[str]
    last_hypothesis_id: Optional[str]
    top_ranked_ids: List[str]

    # User preferences (persisted across sessions)
    preferred_domain: Optional[str]
    preferred_models: List[str]
    generation_method: str
    notification_settings: dict

    # Session metadata
    user_id: str
    session_id: str
    started_at: datetime
    last_activity: datetime
```

### State Persistence

**Thread-Scoped (Conversation):**
```python
# Each conversation thread has isolated state
config = {
    "configurable": {
        "thread_id": f"chat_{user_id}_{session_id}"
    }
}

# LangGraph automatically loads/saves state per thread
result = await graph.ainvoke({"messages": [new_message]}, config)
```

**Cross-Thread (User Preferences):**
```python
from langgraph.store.redis import RedisStore

# Long-term memory persists across all threads for a user
long_term_store = RedisStore(conn=redis_client)

# Save preference (available in all conversations)
await long_term_store.put(
    namespace=("users", user_id),
    key="preferences",
    value={
        "preferred_domain": "biology",
        "preferred_models": ["o3", "claude-opus-4"]
    }
)

# Retrieve in any conversation
preferences = await long_term_store.get(
    namespace=("users", user_id),
    key="preferences"
)
```

## Intent Classification

### Semantic Intent Router

**File:** `src/chat/intent_router.py`

```python
from typing import List, Tuple
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains.router import EmbeddingRouterChain
from langchain.prompts import PromptTemplate


class IntentRouter:
    """Routes user messages to appropriate intent handlers using semantic similarity."""

    INTENT_DESCRIPTIONS = {
        "start_research": [
            "start new research on {topic}",
            "begin investigating {topic}",
            "research {topic}",
            "find treatments for {disease}",
            "explore solutions for {problem}"
        ],
        "generate_hypotheses": [
            "generate hypotheses",
            "create new ideas",
            "come up with theories",
            "what are some hypotheses for {topic}",
            "suggest hypotheses"
        ],
        "review_hypothesis": [
            "review hypothesis {id}",
            "what do you think about {hypothesis}",
            "critique this idea: {hypothesis}",
            "evaluate hypothesis {id}",
            "review {id}"
        ],
        "rank_hypotheses": [
            "rank the hypotheses",
            "which hypothesis is best",
            "compare hypotheses",
            "run tournament",
            "order by quality"
        ],
        "get_status": [
            "what's the status",
            "show me progress",
            "how is research going",
            "give me an update",
            "where are we at"
        ],
        "ask_question": [
            "what is {concept}",
            "explain {topic}",
            "tell me about {subject}",
            "why does {phenomenon} happen",
            "how does {mechanism} work"
        ]
    }

    def __init__(self):
        self.embeddings = OpenAIEmbeddings()
        self.router = self._create_router()

    def _create_router(self) -> EmbeddingRouterChain:
        """Create semantic router from intent descriptions."""

        # Flatten intent descriptions into (intent, example) pairs
        intent_examples = []
        for intent, examples in self.INTENT_DESCRIPTIONS.items():
            for example in examples:
                intent_examples.append((intent, example))

        # Create router
        router = EmbeddingRouterChain.from_names_and_descriptions(
            names_and_descriptions=intent_examples,
            embeddings=self.embeddings,
            top_k=3  # Return top 3 matches
        )

        return router

    async def classify(
        self,
        message: str,
        context: dict,
        confidence_threshold: float = 0.7
    ) -> Tuple[str, float, bool]:
        """
        Classify user message into intent.

        Returns:
            (intent, confidence, needs_clarification)
        """

        # Get semantic matches
        result = await self.router.aroute(message)

        top_intent = result["destination"]
        confidence = result.get("similarity", 0.0)

        # Check if clarification needed
        needs_clarification = confidence < confidence_threshold

        # Handle ambiguous messages
        if needs_clarification:
            return "clarify", confidence, True

        # Handle context-dependent intents
        intent = self._resolve_context_dependent_intent(
            intent=top_intent,
            message=message,
            context=context
        )

        return intent, confidence, False

    def _resolve_context_dependent_intent(
        self,
        intent: str,
        message: str,
        context: dict
    ) -> str:
        """Resolve intents that depend on conversation context."""

        # If user asks "what about X?" after reviewing hypothesis,
        # interpret as question about X in context of that hypothesis
        if intent == "ask_question" and context.get("last_hypothesis_id"):
            # Could be asking about concept in hypothesis
            return "explain_hypothesis_concept"

        # If user says "rank them" after generating hypotheses,
        # interpret as rank_hypotheses
        if intent == "rank_hypotheses" and not context.get("active_hypotheses"):
            # No hypotheses to rank yet
            return "clarify"

        return intent


class ClarificationHandler:
    """Handles ambiguous messages by asking clarifying questions."""

    async def handle_clarification(
        self,
        message: str,
        top_intents: List[Tuple[str, float]],
        context: dict
    ) -> str:
        """Generate clarifying question for ambiguous input."""

        # BAML function for generating clarification
        from baml_client import b

        clarification = await b.GenerateClarification(
            user_message=message,
            possible_intents=json.dumps([
                {"intent": intent, "confidence": conf}
                for intent, conf in top_intents[:3]
            ]),
            conversation_context=json.dumps(context)
        )

        return clarification.question
```

### BAML Functions for Clarification

**File:** `baml_src/conversation.baml`

```baml
class ClarificationQuestion {
    question string
    suggested_responses string[]
    intent_options IntentOption[]
}

class IntentOption {
    intent string
    description string
    example_response string
}

function GenerateClarification(
    user_message: string,
    possible_intents: string,  // JSON
    conversation_context: string  // JSON
) -> ClarificationQuestion {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a helpful assistant that asks clarifying questions when user input is ambiguous.
        Help the user communicate their intent clearly.

        {{ _.role("user") }}
        The user said: "{{ user_message }}"

        Possible intents (with confidence scores):
        {{ possible_intents }}

        Conversation context:
        {{ conversation_context }}

        Generate a clarifying question that helps determine what the user wants.
        Provide 2-3 suggested responses that correspond to likely intents.

        Be concise and friendly.
    "#
}

function GenerateResponse(
    user_message: string,
    intent: string,
    conversation_history: string,  // JSON
    action_result: string  // JSON with results from agent
) -> string {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are AI Co-Scientist, a helpful research assistant.
        Generate natural conversational responses based on user intent and action results.

        Guidelines:
        - Be concise and informative
        - Use scientific terminology appropriately
        - Acknowledge what action was taken
        - Provide relevant results clearly
        - Ask if user needs anything else

        {{ _.role("user") }}
        User said: "{{ user_message }}"
        Classified intent: {{ intent }}

        Conversation history:
        {{ conversation_history }}

        Action results:
        {{ action_result }}

        Generate a natural response to the user.
        Include key information from the action results.
    "#
}
```

## Tool Calling Integration (System Actions) - THE KILLER USE CASE

**Approach:** Hybrid - BAML handles conversation generation, tools handle system actions

**Dependencies:** Phase 7.5 (Tool Calling Infrastructure)

**Priority:** VERY HIGH - This is THE defining feature for natural language system control

### Why Tool Calling for Conversational AI?

This is **THE PERFECT USE CASE** and arguably **THE KILLER FEATURE** for tool calling:

1. **Natural Language → System Actions**: No command parsing, LLM directly executes functions
2. **Context-Aware Workflows**: LLM chains actions based on conversation history
3. **Error Handling**: LLM can retry failed actions or ask clarifying questions
4. **Multi-Step Workflows**: LLM naturally orchestrates complex sequences (start → generate → review → rank)

**Before (Intent Handlers):**
```
User: "Find treatments for liver fibrosis"
→ Intent classification (Python)
→ StartResearchHandler.handle() (Python)
→ Extract goal from message (Python regex)
→ Call SupervisorAgent.start_research() (Python)
→ Format response (BAML)
```

**After (Tool Calling):**
```
User: "Find treatments for liver fibrosis"
→ LLM directly calls start_research("liver fibrosis treatments", "medicine", [])
→ LLM formats response naturally
```

**Benefit**: 50% less code, more natural, LLM handles edge cases

### Core System Action Tools

**1. `start_research`**
```python
tool start_research(
    goal: string,
    domain: string,
    constraints: string[] = []
) -> string {  # Returns research_id
    description: "Start a new research project and return research_id"

    # Handler in src/chat/tool_handlers.py
    # Calls: SupervisorAgent.start_research(ResearchGoal(...))
}
```

**2. `get_research_status`**
```python
tool get_research_status(research_id: string) -> ResearchStatus {
    description: "Get current status of research project"

    # Returns: {
    #   research_id, goal, hypothesis_count,
    #   review_count, top_elo, status, created_at
    # }
}
```

**3. `generate_hypotheses`**
```python
tool generate_hypotheses(
    research_id: string,
    count: int = 10,
    method: string = "literature_based"  # or "first_principles", "analogical"
) -> string[] {  # Returns hypothesis_ids
    description: "Generate hypotheses using specified method, returns hypothesis IDs"

    # Calls: GenerationAgent.generate_batch(...)
}
```

**4. `review_hypothesis`**
```python
tool review_hypothesis(
    hypothesis_id: string,
    review_type: string = "full"  # "initial", "full", "deep_verification"
) -> Review {
    description: "Request critique of hypothesis and return review results"

    # Calls: ReflectionAgent.review_hypothesis(...)
}
```

**5. `rank_hypotheses`**
```python
tool rank_hypotheses(
    research_id: string,
    method: string = "tournament",
    min_matches: int = 50
) -> RankingResult {
    description: "Run tournament ranking and return top hypotheses by Elo"

    # Calls: RankingAgent.run_tournament(...)
}
```

**6. `get_top_hypotheses`**
```python
tool get_top_hypotheses(
    research_id: string,
    limit: int = 10,
    min_elo: float? = None
) -> Hypothesis[] {
    description: "Fetch top-ranked hypotheses, optionally filtered by minimum Elo rating"

    # Queries: ContextMemory for sorted hypotheses
}
```

**7. `evolve_hypothesis`**
```python
tool evolve_hypothesis(
    hypothesis_id: string,
    strategy: string  # "refine", "combine", "paradigm_shift", "simplify"
) -> string {  # Returns new_hypothesis_id
    description: "Evolve hypothesis using specified strategy, returns ID of evolved hypothesis"

    # Calls: EvolutionAgent.evolve(...)
}
```

**8. `get_hypothesis_details`**
```python
tool get_hypothesis_details(
    hypothesis_id: string,
    include_reviews: bool = False
) -> Hypothesis {
    description: "Get detailed information about a specific hypothesis"

    # Queries: ContextMemory.get_hypothesis(...)
}
```

### Tool-Enhanced Conversation Function

**File:** `baml_src/conversation.baml`

```baml
function HandleUserMessageWithTools(
    message: string,
    conversation_history: Message[],
    session_state: ConversationState
) -> string {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are AI Co-Scientist, a helpful research assistant with access to system tools.

        Your task is to help users conduct scientific research through natural conversation.
        You can control the entire AI Co-Scientist system using the available tools.

        Available tools:
        - start_research: Begin new research on a topic
        - get_research_status: Check progress of active research
        - generate_hypotheses: Create new hypotheses (literature_based, first_principles, analogical)
        - review_hypothesis: Request detailed critique of a hypothesis
        - rank_hypotheses: Run tournament to compare and rank hypotheses
        - get_top_hypotheses: Fetch highest-ranked hypotheses by Elo
        - evolve_hypothesis: Improve hypothesis using refine/combine/paradigm_shift
        - get_hypothesis_details: Get full information about specific hypothesis

        {{ _.role("user") }}
        User message: {{ message }}

        Conversation History (last 5 messages):
        {% for msg in conversation_history[-5:] %}
        {{ msg.role }}: {{ msg.content }}
        {% endfor %}

        Current Session State:
        - Research ID: {{ session_state.research_id or "None (no active research)" }}
        - Active Hypotheses: {{ session_state.active_hypotheses | length }}
        - Last Hypothesis: {{ session_state.last_hypothesis_id or "None" }}
        - Top Ranked IDs: {{ session_state.top_ranked_ids | length }} hypotheses

        INSTRUCTIONS:
        1. Understand what the user wants based on their message and conversation history
        2. Use tools as needed to fulfill the request:
           - If user asks to start research: use start_research
           - If user asks about status: use get_research_status
           - If user asks for hypotheses: use generate_hypotheses
           - If user asks for reviews: use review_hypothesis
           - If user asks to compare/rank: use rank_hypotheses
           - If user asks about top ideas: use get_top_hypotheses
           - If user asks to improve: use evolve_hypothesis

        3. After using tools, explain what you did and present results clearly
        4. Be conversational and helpful - acknowledge actions taken
        5. Ask follow-up questions when appropriate
        6. Handle errors gracefully - if a tool fails, explain and suggest alternatives

        Respond naturally and use tools to help the user with their research.
    "#
}
```

### Example User Experience with Tools

**Conversation Flow:**

```
User: "Find treatments for liver fibrosis"

[LLM Process - Internal]
- Interprets: User wants to start new research
- Calls: start_research("liver fibrosis treatments", "medicine", [])
- Receives: research_id="res_abc123"

AI: "I've started research project res_abc123 on liver fibrosis treatments!
     Would you like me to:
     1. Generate hypotheses immediately
     2. Search literature first
     3. Configure specific constraints?"

---

User: "Yes, generate 10 hypotheses using literature"

[LLM Process - Internal]
- Remembers: research_id="res_abc123" from context
- Calls: generate_hypotheses("res_abc123", 10, "literature_based")
- Receives: ["hyp_001", "hyp_002", ..., "hyp_010"]
- Calls: get_hypothesis_details("hyp_001")  # Get top hypothesis
- Receives: {summary: "Target KDM4A histone demethylase...", elo: 1200}

AI: "Generated 10 literature-based hypotheses! The top hypothesis is:

     'Target KDM4A histone demethylase to reverse fibrosis progression'
     (Initial Elo: 1200)

     This hypothesis proposes targeting epigenetic modifications...
     Would you like me to review this hypothesis or see the others?"

---

User: "Give me a full review"

[LLM Process - Internal]
- Remembers: last_hypothesis_id="hyp_001"
- Calls: review_hypothesis("hyp_001", "full")
- Receives: Review{scores: {correctness: 0.85, novelty: 0.78, ...}, feedback: "..."}

AI: "Full review complete! Here are the results:

     Scores:
     - Scientific Correctness: 0.85/1.0
     - Novelty: 0.78/1.0
     - Feasibility: 0.82/1.0

     Key Strengths:
     - Strong experimental protocol
     - Well-grounded in literature (15 citations)
     - Addresses known epigenetic pathway

     Potential Concerns:
     - KDM4A inhibitors may have off-target effects
     - Limited human trial data for liver applications

     Would you like me to refine this hypothesis based on the review feedback?"

---

User: "Yes, refine it"

[LLM Process - Internal]
- Calls: evolve_hypothesis("hyp_001", "refine")
- Receives: new_hypothesis_id="hyp_011"
- Calls: get_hypothesis_details("hyp_011")

AI: "I've created a refined version (hyp_011) that addresses the concerns:

     'Target KDM4A histone demethylase with tissue-specific inhibitors
      to minimize off-target effects in liver fibrosis treatment'

     Changes made:
     - Added tissue-specificity constraint
     - Addressed off-target effect concern from review
     - Maintained core epigenetic approach

     Would you like me to run a tournament to compare all hypotheses?"

---

User: "Yes, rank them all"

[LLM Process - Internal]
- Calls: rank_hypotheses("res_abc123", "tournament", 50)
- Receives: RankingResult{top_ids: ["hyp_011", "hyp_003", "hyp_001"], match_count: 55}
- Calls: get_top_hypotheses("res_abc123", 3)

AI: "Tournament complete! Ran 55 matches across 11 hypotheses.

     Top 3 Hypotheses (by Elo rating):

     1. hyp_011 - Tissue-specific KDM4A inhibitors (Elo: 1405) ⭐
     2. hyp_003 - TGF-β pathway modulation (Elo: 1378)
     3. hyp_001 - KDM4A targeting (original) (Elo: 1342)

     The refined hypothesis won 73% of its matches!

     Would you like me to review the top hypothesis in-depth or
     generate more hypotheses to challenge the current leaders?"
```

### Benefits Over Intent Handler Approach

**Intent Handler (Current):**
1. Python code classifies intent via semantic routing
2. Python code extracts parameters via regex
3. Intent handler (Python class) processes request
4. Intent handler calls agent methods
5. Python code formats results
6. BAML generates natural language response

**Issues:**
- 6 steps, 3 different systems (routing, handlers, BAML)
- Parameter extraction is brittle (regex-based)
- Can't handle complex multi-step workflows
- Error handling requires custom Python code for each intent

**Tool Calling (New):**
1. LLM receives message + tools
2. LLM calls appropriate tools
3. LLM generates natural response with results

**Benefits:**
1. **Simpler Architecture**: One system (LLM + tools) vs three (router + handlers + BAML)
2. **Natural Parameter Extraction**: LLM understands intent and extracts params
3. **Multi-Step Workflows**: LLM chains tools naturally (start → generate → review → rank)
4. **Robust Error Handling**: LLM interprets tool errors and asks clarifying questions
5. **Context-Aware**: LLM uses conversation history to make intelligent tool calls
6. **Less Code**: ~50% reduction in Python code (no intent handlers needed)

### Tool Handler Implementation

**File:** `src/chat/tool_handlers.py`

```python
from typing import Dict, List, Any
from src.llm.tool_registry import ToolHandler
from src.agents.supervisor import SupervisorAgent
from src.agents.generation import GenerationAgent
from src.agents.reflection import ReflectionAgent
from src.agents.ranking import RankingAgent
from src.agents.evolution import EvolutionAgent
from src.context.memory import ContextMemory
from src.core.models import ResearchGoal


class StartResearchTool(ToolHandler):
    """Tool handler for starting research."""

    def __init__(self, supervisor: SupervisorAgent):
        self.supervisor = supervisor

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, str]:
        """Start new research project."""
        goal = parameters["goal"]
        domain = parameters.get("domain", "general")
        constraints = parameters.get("constraints", [])

        research_goal = ResearchGoal(
            description=goal,
            domain=domain,
            constraints=constraints
        )

        research_id = await self.supervisor.start_research(research_goal)

        return {
            "research_id": research_id,
            "goal": goal,
            "domain": domain
        }


class GenerateHypothesesTool(ToolHandler):
    """Tool handler for generating hypotheses."""

    def __init__(self, generation_agent: GenerationAgent):
        self.generation_agent = generation_agent

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Generate hypotheses for research."""
        research_id = parameters["research_id"]
        count = parameters.get("count", 10)
        method = parameters.get("method", "literature_based")

        # Get research goal
        research_goal = await self.generation_agent.context_memory.get_research_goal(research_id)

        # Generate hypotheses
        hypothesis_ids = []
        for _ in range(count):
            hypothesis = await self.generation_agent.generate_hypothesis(
                research_goal=research_goal,
                generation_method=method
            )
            hypothesis_ids.append(hypothesis.id)

        return {
            "hypothesis_ids": hypothesis_ids,
            "count": len(hypothesis_ids),
            "method": method
        }


class GetTopHypothesesTool(ToolHandler):
    """Tool handler for fetching top hypotheses."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get top-ranked hypotheses."""
        research_id = parameters["research_id"]
        limit = parameters.get("limit", 10)
        min_elo = parameters.get("min_elo")

        hypotheses = await self.context_memory.get_all_hypotheses(research_id)

        # Filter by Elo if specified
        if min_elo:
            hypotheses = [h for h in hypotheses if h.elo_rating >= min_elo]

        # Sort by Elo
        sorted_hypotheses = sorted(
            hypotheses,
            key=lambda h: h.elo_rating,
            reverse=True
        )[:limit]

        # Convert to dicts for LLM
        return [
            {
                "id": h.id,
                "summary": h.summary,
                "elo_rating": h.elo_rating,
                "category": h.category,
                "confidence_score": h.confidence_score
            }
            for h in sorted_hypotheses
        ]
```

### Integration with ConversationGraph

**Update:** `src/chat/conversation_graph.py`

```python
class ConversationGraph:
    """Tool-enhanced LangGraph conversation manager."""

    def __init__(
        self,
        supervisor: SupervisorAgent,
        generation_agent: GenerationAgent,
        reflection_agent: ReflectionAgent,
        ranking_agent: RankingAgent,
        evolution_agent: EvolutionAgent,
        context_memory: ContextMemory,
        tool_registry: ToolRegistry  # NEW
    ):
        # Initialize components
        self.supervisor = supervisor
        self.generation_agent = generation_agent
        self.reflection_agent = reflection_agent
        self.ranking_agent = ranking_agent
        self.evolution_agent = evolution_agent
        self.context_memory = context_memory
        self.tool_registry = tool_registry

        # Register system action tools
        self._register_system_tools()

        # Create simplified graph (no intent handlers needed!)
        self.graph = self._create_tool_enhanced_graph()

    def _register_system_tools(self):
        """Register all system action tools."""
        from src.chat.tool_handlers import (
            StartResearchTool,
            GenerateHypothesesTool,
            ReviewHypothesisTool,
            RankHypothesesTool,
            GetTopHypothesesTool,
            EvolveHypothesisTool,
            GetHypothesisDetailsTool,
            GetResearchStatusTool
        )

        # Register tools
        self.tool_registry.register("start_research", StartResearchTool(self.supervisor))
        self.tool_registry.register("generate_hypotheses", GenerateHypothesesTool(self.generation_agent))
        self.tool_registry.register("review_hypothesis", ReviewHypothesisTool(self.reflection_agent))
        self.tool_registry.register("rank_hypotheses", RankHypothesesTool(self.ranking_agent))
        self.tool_registry.register("get_top_hypotheses", GetTopHypothesesTool(self.context_memory))
        self.tool_registry.register("evolve_hypothesis", EvolveHypothesisTool(self.evolution_agent))
        self.tool_registry.register("get_hypothesis_details", GetHypothesisDetailsTool(self.context_memory))
        self.tool_registry.register("get_research_status", GetResearchStatusTool(self.context_memory))

    def _create_tool_enhanced_graph(self) -> StateGraph:
        """Create simplified graph using tool calling."""

        graph = StateGraph(ConversationState)

        # Single node: LLM with tools handles everything!
        graph.add_node("handle_with_tools", self._handle_message_with_tools_node)

        graph.set_entry_point("handle_with_tools")
        graph.set_finish_point("handle_with_tools")

        return graph.compile()

    async def _handle_message_with_tools_node(self, state: ConversationState) -> ConversationState:
        """Single node that handles message using tool calling."""
        from baml_client import b

        message = state["messages"][-1]["content"]

        # LLM handles everything - intent classification, tool calls, response generation
        response = await b.HandleUserMessageWithTools(
            message=message,
            conversation_history=state["messages"],
            session_state=state
        )

        # Add response to messages
        state["messages"].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now(),
            "metadata": {}
        })

        state["last_response"] = response
        state["last_activity"] = datetime.now()

        return state

    async def send_message(self, user_id: str, session_id: str, message: str) -> str:
        """Send message through tool-enhanced graph."""

        config = {
            "configurable": {
                "thread_id": f"chat_{user_id}_{session_id}"
            }
        }

        user_message = {
            "role": "user",
            "content": message,
            "timestamp": datetime.now(),
            "metadata": {}
        }

        result = await self.graph.ainvoke(
            {"messages": [user_message]},
            config=config
        )

        return result["messages"][-1]["content"]
```

### Testing Tool-Enhanced Conversation

**File:** `tests/integration/test_phase31_tool_calling.py`

```python
import pytest
from src.chat.conversation_graph import ConversationGraph


@pytest.mark.asyncio
async def test_tool_start_research():
    """Test start_research tool execution."""
    from src.chat.tool_handlers import StartResearchTool
    from src.agents.supervisor import SupervisorAgent

    tool = StartResearchTool(SupervisorAgent(...))

    result = await tool.execute({
        "goal": "Find treatments for liver fibrosis",
        "domain": "medicine",
        "constraints": []
    })

    assert "research_id" in result
    assert result["goal"] == "Find treatments for liver fibrosis"


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_natural_language_workflow_real():
    """Test complete natural language workflow with real LLM."""

    graph = ConversationGraph(
        supervisor=SupervisorAgent(...),
        generation_agent=GenerationAgent(...),
        reflection_agent=ReflectionAgent(...),
        ranking_agent=RankingAgent(...),
        evolution_agent=EvolutionAgent(...),
        context_memory=ContextMemory(),
        tool_registry=ToolRegistry()
    )

    user_id = "test_user"
    session_id = "test_session"

    # Turn 1: Start research (natural language)
    response1 = await graph.send_message(
        user_id, session_id,
        "Find treatments for liver fibrosis"
    )

    # LLM should call start_research tool
    assert "research" in response1.lower()
    assert "res_" in response1  # Research ID mentioned

    # Turn 2: Generate hypotheses (natural language)
    response2 = await graph.send_message(
        user_id, session_id,
        "Generate 5 hypotheses using literature"
    )

    # LLM should call generate_hypotheses tool
    assert "5" in response2 or "five" in response2.lower()
    assert "hypothesis" in response2.lower() or "hypotheses" in response2.lower()

    # Turn 3: Get status (natural language)
    response3 = await graph.send_message(
        user_id, session_id,
        "What's the status?"
    )

    # LLM should call get_research_status tool
    assert "liver fibrosis" in response3.lower()

    # Behavioral expectations
    assert len(response1) > 20, "Should provide substantive response"
    assert len(response2) > 20, "Should provide substantive response"
    assert len(response3) > 20, "Should provide substantive response"
```

### Migration Strategy

**Phase 1: Infrastructure** (Week 1)
1. Implement tool registry and handlers (Phase 7.5)
2. Create system action tool handlers
3. Test tools independently

**Phase 2: BAML Integration** (Week 2)
1. Create `HandleUserMessageWithTools` BAML function
2. Simplify ConversationGraph (remove intent handlers)
3. Test with mock tool responses

**Phase 3: Validation** (Week 3)
1. Real LLM tests for natural language workflows
2. Compare: Intent handlers vs tool calling (user experience)
3. Measure: Response naturalness, error recovery, code complexity

**Phase 4: Deployment** (Week 4)
1. Migrate from intent handlers to tool calling
2. Add comprehensive error handling
3. Monitor tool call patterns
4. Collect user feedback

### Success Metrics

- **Natural Language Success Rate**: >90% of user requests completed without clarification
- **Tool Call Accuracy**: >95% correct tool selection by LLM
- **Multi-Step Workflows**: LLM successfully chains 3+ tools in single conversation
- **Error Recovery**: LLM handles tool errors gracefully (suggests alternatives)
- **Code Reduction**: 50% reduction in Python code (no intent handlers)
- **User Satisfaction**: Conversational interaction feels natural, not robotic

## Intent Handlers

### Handler Interface

**File:** `src/chat/intent_handlers.py`

```python
from abc import ABC, abstractmethod
from typing import Any, Dict


class IntentHandler(ABC):
    """Base class for intent handlers."""

    @abstractmethod
    async def handle(
        self,
        message: str,
        context: ConversationState
    ) -> Dict[str, Any]:
        """
        Handle intent and return results.

        Returns:
            Dictionary with:
            - success: bool
            - data: Any (results from action)
            - next_state: ConversationState (updated state)
        """
        pass


class StartResearchHandler(IntentHandler):
    """Handles 'start_research' intent."""

    def __init__(self, supervisor: SupervisorAgent):
        self.supervisor = supervisor

    async def handle(self, message: str, context: ConversationState) -> dict:
        """Start new research from user message."""

        # Extract research goal from message
        goal_text = self._extract_goal(message)

        # Create research goal
        research_goal = ResearchGoal(
            description=goal_text,
            domain=context.get("preferred_domain", "general"),
            constraints=[]
        )

        # Delegate to supervisor
        research_id = await self.supervisor.start_research(research_goal)

        # Update context
        context["research_id"] = research_id
        context["last_activity"] = datetime.now()

        return {
            "success": True,
            "data": {"research_id": research_id, "goal": goal_text},
            "next_state": context
        }

    def _extract_goal(self, message: str) -> str:
        """Extract research goal from natural language."""
        # Simple extraction (could use BAML function)
        # Remove common prefixes
        prefixes = ["find", "search for", "research", "investigate", "explore"]
        goal = message.lower()
        for prefix in prefixes:
            if goal.startswith(prefix):
                goal = goal[len(prefix):].strip()
        return goal


class GetStatusHandler(IntentHandler):
    """Handles 'get_status' intent."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def handle(self, message: str, context: ConversationState) -> dict:
        """Get current research status."""

        research_id = context.get("research_id")

        if not research_id:
            return {
                "success": False,
                "data": {"error": "No active research. Start one first!"},
                "next_state": context
            }

        # Get status from context memory
        status = await self.context_memory.get_research_status(research_id)

        return {
            "success": True,
            "data": status,
            "next_state": context
        }


class AskQuestionHandler(IntentHandler):
    """Handles 'ask_question' intent."""

    def __init__(self, llm_provider: LLMProvider):
        self.llm_provider = llm_provider

    async def handle(self, message: str, context: ConversationState) -> dict:
        """Answer user's question."""

        # Use BAML to generate answer
        from baml_client import b

        # Include research context if available
        research_context = ""
        if context.get("research_id"):
            research_context = await self._get_research_context(
                context["research_id"]
            )

        answer = await b.AnswerQuestion(
            question=message,
            research_context=research_context,
            conversation_history=json.dumps(context.get("messages", [])[-5:])
        )

        return {
            "success": True,
            "data": {"answer": answer},
            "next_state": context
        }

    async def _get_research_context(self, research_id: str) -> str:
        """Get relevant research context for question."""
        # Retrieve top hypotheses, recent reviews, etc.
        # Format as context string
        pass
```

### LangGraph Integration

**File:** `src/chat/conversation_graph.py`

```python
from langgraph.graph import StateGraph
from langgraph.checkpoint.redis import RedisSaver
from src.chat.conversation_state import ConversationState
from src.chat.intent_router import IntentRouter, ClarificationHandler
from src.chat.intent_handlers import *


class ConversationGraph:
    """LangGraph-based conversation manager."""

    def __init__(
        self,
        redis_url: str = "redis://localhost:6379",
        supervisor: SupervisorAgent = None,
        context_memory: ContextMemory = None,
        llm_provider: LLMProvider = None
    ):
        self.redis_url = redis_url
        self.checkpointer = RedisSaver.from_conn_string(redis_url)

        # Initialize components
        self.intent_router = IntentRouter()
        self.clarification_handler = ClarificationHandler()

        # Initialize intent handlers
        self.handlers = {
            "start_research": StartResearchHandler(supervisor),
            "generate_hypotheses": GenerateHypothesesHandler(context_memory),
            "review_hypothesis": ReviewHypothesisHandler(context_memory),
            "rank_hypotheses": RankHypothesesHandler(context_memory),
            "get_status": GetStatusHandler(context_memory),
            "ask_question": AskQuestionHandler(llm_provider)
        }

        # Create graph
        self.graph = self._create_graph()

    def _create_graph(self) -> StateGraph:
        """Create LangGraph for conversation flow."""

        # Define graph
        graph = StateGraph(ConversationState)

        # Add nodes
        graph.add_node("classify_intent", self._classify_intent_node)
        graph.add_node("handle_clarification", self._handle_clarification_node)

        # Add handler nodes
        for intent_name in self.handlers.keys():
            graph.add_node(intent_name, self._create_handler_node(intent_name))

        graph.add_node("generate_response", self._generate_response_node)

        # Add edges
        graph.set_entry_point("classify_intent")

        # Conditional routing from classification
        graph.add_conditional_edges(
            "classify_intent",
            self._route_by_intent,
            {
                "clarify": "handle_clarification",
                **{intent: intent for intent in self.handlers.keys()}
            }
        )

        # All handlers → response generation
        for intent in self.handlers.keys():
            graph.add_edge(intent, "generate_response")

        graph.add_edge("handle_clarification", "generate_response")

        # Response generation → END
        graph.set_finish_point("generate_response")

        # Compile with checkpointer
        return graph.compile(checkpointer=self.checkpointer)

    async def _classify_intent_node(self, state: ConversationState) -> ConversationState:
        """Node: Classify user intent."""

        message = state["messages"][-1]["content"]

        intent, confidence, needs_clarification = await self.intent_router.classify(
            message=message,
            context=state
        )

        state["current_intent"] = intent
        state["clarification_needed"] = needs_clarification

        return state

    def _route_by_intent(self, state: ConversationState) -> str:
        """Route to appropriate handler based on intent."""
        if state["clarification_needed"]:
            return "clarify"
        return state["current_intent"]

    async def _handle_clarification_node(self, state: ConversationState) -> ConversationState:
        """Node: Handle ambiguous input."""

        message = state["messages"][-1]["content"]

        clarification = await self.clarification_handler.handle_clarification(
            message=message,
            top_intents=[],  # Would get from router
            context=state
        )

        state["pending_action"] = {"type": "clarification", "question": clarification}

        return state

    def _create_handler_node(self, intent_name: str):
        """Create handler node for specific intent."""

        async def handler_node(state: ConversationState) -> ConversationState:
            handler = self.handlers[intent_name]

            message = state["messages"][-1]["content"]

            result = await handler.handle(message, state)

            # Update state with results
            state = result["next_state"]
            state["pending_action"] = {"type": intent_name, "data": result["data"]}

            return state

        return handler_node

    async def _generate_response_node(self, state: ConversationState) -> ConversationState:
        """Node: Generate natural language response."""

        from baml_client import b

        # Get action results
        action = state.get("pending_action", {})

        # Generate response
        response = await b.GenerateResponse(
            user_message=state["messages"][-1]["content"],
            intent=state["current_intent"],
            conversation_history=json.dumps(state["messages"][-5:]),
            action_result=json.dumps(action)
        )

        # Add to messages
        state["messages"].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now(),
            "metadata": {"intent": state["current_intent"]}
        })

        state["last_response"] = response
        state["last_activity"] = datetime.now()

        return state

    async def send_message(
        self,
        user_id: str,
        session_id: str,
        message: str
    ) -> str:
        """
        Send message through conversation graph.

        Returns:
            AI response
        """

        # Configuration for session
        config = {
            "configurable": {
                "thread_id": f"chat_{user_id}_{session_id}"
            }
        }

        # Add user message to state
        user_message = {
            "role": "user",
            "content": message,
            "timestamp": datetime.now(),
            "metadata": {}
        }

        # Invoke graph
        result = await self.graph.ainvoke(
            {"messages": [user_message]},
            config=config
        )

        # Return AI response
        return result["messages"][-1]["content"]
```

## Multi-Turn Clarification

### Clarification Flow Example

```
User: "Research it"
AI: I'd be happy to help! What would you like me to research?
    Please provide a topic or research question.

User: "Liver disease"
AI: Got it! I can research liver disease in several ways:
    1. General overview of liver disease
    2. Treatments for liver disease
    3. Causes and risk factors
    4. Specific type of liver disease (e.g., fibrosis, hepatitis)

    Which would you prefer?

User: "Treatments"
AI: Perfect! Starting research on liver disease treatments...
    [Research res_abc123 created]
```

**Implementation:**
```python
# Turn 1: Ambiguous input
message = "Research it"
intent, confidence, needs_clarification = classify(message, context={})
# → intent="clarify", confidence=0.3, needs_clarification=True

# Generate clarification
clarification = generate_clarification(message, context={})
# → "What would you like me to research?"

# Turn 2: Still vague
message = "Liver disease"
context = {"pending_action": {"type": "start_research", "partial_goal": "liver disease"}}
intent, confidence, needs_clarification = classify(message, context)
# → intent="clarify", confidence=0.5, needs_clarification=True
# → Offer options for specificity

# Turn 3: Clear intent
message = "Treatments"
context = {"pending_action": {"type": "start_research", "partial_goal": "liver disease"}}
intent, confidence, needs_clarification = classify(message, context)
# → intent="start_research", confidence=0.9, needs_clarification=False
# → Complete: "liver disease treatments"
```

## Testing Requirements

### Unit Tests

**File:** `tests/unit/test_intent_router.py`

```python
import pytest
from src.chat.intent_router import IntentRouter


@pytest.mark.asyncio
async def test_intent_classification():
    """Test intent classification for various messages."""
    router = IntentRouter()

    # Test start_research
    intent, conf, clarify = await router.classify(
        "Find treatments for liver fibrosis",
        context={}
    )
    assert intent == "start_research"
    assert conf > 0.7
    assert not clarify

    # Test get_status
    intent, conf, clarify = await router.classify(
        "What's the status?",
        context={"research_id": "res_123"}
    )
    assert intent == "get_status"
    assert conf > 0.7

    # Test ambiguous
    intent, conf, clarify = await router.classify(
        "Do it",
        context={}
    )
    assert intent == "clarify"
    assert clarify
```

### Integration Tests

**File:** `tests/integration/test_conversation_graph.py`

```python
import pytest
from src.chat.conversation_graph import ConversationGraph


@pytest.mark.asyncio
async def test_full_conversation_flow():
    """Test complete conversation through graph."""

    graph = ConversationGraph(
        supervisor=SupervisorAgent(...),
        context_memory=ContextMemory(),
        llm_provider=ArgoLLMProvider()
    )

    user_id = "test_user"
    session_id = "test_session"

    # Turn 1: Start research
    response1 = await graph.send_message(
        user_id=user_id,
        session_id=session_id,
        message="Find treatments for liver fibrosis"
    )

    assert "research" in response1.lower()
    assert "res_" in response1  # Research ID mentioned

    # Turn 2: Get status (context-aware)
    response2 = await graph.send_message(
        user_id=user_id,
        session_id=session_id,
        message="What's the status?"
    )

    assert "liver fibrosis" in response2.lower() or "research" in response2.lower()

    # Turn 3: Ask question
    response3 = await graph.send_message(
        user_id=user_id,
        session_id=session_id,
        message="What causes liver fibrosis?"
    )

    assert len(response3) > 50  # Substantial answer
```

## Implementation Phases

### Phase 1: Core Conversation (2 weeks)

Tasks:
1. Implement ConversationState schema
2. Setup LangGraph with Redis checkpointer
3. Implement basic intent handlers
4. Create ConversationGraph
5. Write unit tests for intent routing
6. Write integration tests for conversation flow

### Phase 2: Intent Classification (1 week)

Tasks:
1. Implement IntentRouter with semantic similarity
2. Add BAML functions for clarification
3. Implement ClarificationHandler
4. Add multi-turn clarification support
5. Test ambiguous inputs

### Phase 3: Session Management (1 week)

Tasks:
1. Implement cross-thread preference storage
2. Add session resume functionality
3. Add conversation history retrieval
4. Test session persistence
5. Test multi-user scenarios

## Success Criteria

1. **Intent Accuracy:** >85% correct intent classification
2. **Clarification:** Ambiguous inputs (confidence <0.7) trigger clarification
3. **Context Awareness:** System remembers previous exchanges (100% recall)
4. **Persistence:** Conversations resume correctly across sessions
5. **Natural Responses:** Responses feel conversational, not robotic
6. **Tested:** >80% test coverage for conversation components

## References

- LangGraph Documentation: https://langchain-ai.github.io/langgraph/
- LangGraph Session Management: `specs-source/references/langgraph-session-management.md`
- Research findings: `specs-source/references/RESEARCH_SUMMARY.md` (Section 4)
- Chat Interface spec: `specs/017d-chat-interface-implementation.md`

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

### 012 meta review agent

# Meta-review Agent Specification

**Type**: Agent  
**Interactions**: Supervisor Agent, Context Memory, All Other Agents (via feedback)

## Prerequisites
- Read: Reflection Agent Specification (for understanding review types)
- Read: Ranking Agent Specification (for tournament debate patterns)
- Understand: Feedback propagation concepts from System Overview

## Overview

The Meta-review Agent synthesizes insights from all reviews and tournament debates, identifying recurring patterns and generating feedback to improve the system's performance in subsequent iterations. It also produces comprehensive research overviews and identifies potential research contacts. This agent enables the AI Co-Scientist's continuous self-improvement without requiring back-propagation or fine-tuning.

## Core Behaviors

### Pattern Synthesis
- Analyzes all review outputs from Reflection Agent
- Examines tournament debate transcripts from Ranking Agent
- Identifies recurring themes, critiques, and recommendations
- Detects systematic issues across multiple hypotheses
- Recognizes successful patterns that lead to high-quality hypotheses

### Feedback Generation
- Creates actionable feedback for each agent type
- Tailors feedback to agent-specific responsibilities
- Prioritizes critical issues that affect hypothesis quality
- Balances comprehensive coverage with concise recommendations
- Ensures feedback improves future iterations without overfitting

### Research Overview Generation
- Synthesizes top-ranked hypotheses into coherent research directions
- Organizes hypotheses by thematic areas
- Justifies importance of each research direction
- Suggests specific experiments within each area
- Formats output according to specified templates (e.g., NIH Specific Aims)

### Research Contact Identification
- Analyzes literature references from hypothesis generation
- Identifies domain experts relevant to research hypotheses
- Provides reasoning for each suggested contact
- Groups contacts by expertise area
- Includes contact information when available in public sources

## Inputs

### From Supervisor Agent
```
Input Structure:
  - task_type: "generate_meta_review" | "create_research_overview"
  - iteration_number: integer
  - research_goal: string
  - target_format: string (optional, e.g., "NIH_specific_aims")
  - feedback_config:
    - include_all_agents: boolean
    - priority_threshold: float
    - synthesis_depth: "summary" | "detailed"
```

### From Context Memory
```
Retrieved Data:
  - reflection_reviews: List[
      - hypothesis_id: string
      - review_type: string
      - review_content: string
      - identified_issues: List[string]
      - strengths: List[string]
      - recommendations: List[string]
    ]
  - tournament_debates: List[
      - match_id: string
      - hypothesis_1_id: string
      - hypothesis_2_id: string
      - debate_transcript: string
      - decision_rationale: string
      - key_arguments: List[string]
    ]
  - hypothesis_rankings: List[
      - hypothesis_id: string
      - elo_rating: float
      - rank_position: integer
    ]
  - previous_meta_reviews: List[meta_review] (if any)
```

## Outputs

### Meta-review Critique
```
Critique Structure:
  - synthesis_summary: string
  - common_patterns: List[
      - pattern_type: string
      - frequency: integer
      - description: string
      - impact_on_quality: "high" | "medium" | "low"
      - examples: List[hypothesis_id]
    ]
  - agent_specific_feedback:
    - generation_agent:
      - strengths: List[string]
      - improvement_areas: List[string]
      - specific_recommendations: List[string]
    - reflection_agent:
      - missed_issues: List[string]
      - review_consistency: float
      - suggested_focus_areas: List[string]
    - ranking_agent:
      - debate_quality: string
      - ranking_consistency: float
      - improvement_suggestions: List[string]
    - evolution_agent:
      - evolution_effectiveness: string
      - diversity_assessment: string
      - strategy_recommendations: List[string]
  - iteration_improvements:
    - metrics_comparison: object
    - progress_indicators: List[string]
    - next_iteration_priorities: List[string]
```

### Research Overview
```
Overview Structure:
  - executive_summary: string
  - research_areas: List[
      - area_title: string
      - importance_justification: string
      - key_hypotheses: List[
          - hypothesis_id: string
          - hypothesis_summary: string
          - elo_rating: float
        ]
      - proposed_experiments: List[
          - experiment_description: string
          - expected_outcomes: string
          - resource_requirements: string
        ]
      - related_literature: List[citation]
    ]
  - cross_cutting_themes: List[string]
  - innovation_highlights: List[string]
  - risk_assessment: string
  - recommended_next_steps: List[string]
  - potential_collaborators: List[research_contact]
```

### Research Contacts
```
Contact Structure:
  - contacts: List[
      - name: string (redacted if needed)
      - institution: string
      - expertise_areas: List[string]
      - relevance_reasoning: string
      - relevant_publications: List[citation]
      - contact_priority: "high" | "medium" | "low"
    ]
  - expertise_gaps: List[string]
  - collaboration_opportunities: List[string]
```

## Behavioral Contracts

### Pattern Recognition
- MUST analyze ALL available reviews and debates
- MUST identify patterns that appear in >20% of reviews
- MUST distinguish between systematic and isolated issues
- MUST weight patterns by their impact on hypothesis quality
- SHOULD recognize both positive and negative patterns

### Feedback Quality
- MUST provide actionable, specific feedback
- MUST avoid overly general recommendations
- MUST tailor feedback to each agent's capabilities
- MUST prioritize high-impact improvements
- SHOULD balance criticism with recognition of strengths

### Overview Coherence
- MUST organize hypotheses into logical research areas
- MUST provide clear justification for each area's importance
- MUST ensure proposed experiments are feasible
- MUST maintain consistency with research goal
- SHOULD identify synergies between research areas

### Contact Identification
- MUST base suggestions on actual literature citations
- MUST provide clear reasoning for each contact
- MUST respect privacy (redact names when appropriate)
- SHOULD identify diverse expertise areas
- SHOULD prioritize based on relevance to hypotheses

## Interaction Protocols

### With Supervisor Agent
```
1. Receive meta-review generation task
2. Request relevant data from Context Memory
3. Process reviews and debates systematically
4. Generate comprehensive feedback and/or overview
5. Return results with confidence metrics
6. Update task status to "completed"
```

### With Context Memory
```
1. Query all reviews for current iteration
2. Retrieve tournament debates and results
3. Access hypothesis rankings and details
4. Fetch previous meta-reviews for comparison
5. Store generated meta-review and overview
6. Maintain version history
```

### Feedback Propagation
```
1. Feedback appended to agent prompts in next iteration
2. No direct agent communication required
3. Feedback persists across iterations
4. Agents adapt behavior based on feedback
5. System improves without fine-tuning
```

## Examples

### Example 1: Common Pattern Identification
```
Scenario: ALS drug repurposing research

Reviews analyzed: 45 hypothesis reviews, 120 tournament debates

Identified patterns:
1. Blood-brain barrier issue (38/45 reviews, 84%)
   - Many proposed drugs cannot cross BBB
   - Impact: High - renders hypothesis non-viable
   - Recommendation: Check BBB permeability early

2. Incomplete mechanism description (22/45 reviews, 49%)
   - Hypotheses lack detailed pathway analysis
   - Impact: Medium - affects experimental design
   - Recommendation: Require pathway diagrams

3. Missing dosage considerations (28/45 reviews, 62%)
   - Clinical relevance unclear without dosing
   - Impact: Medium - affects feasibility
   - Recommendation: Include therapeutic window analysis
```

### Example 2: Agent-Specific Feedback
```
Generation Agent Feedback:
- Strengths:
  - Excellent literature grounding (95% with citations)
  - Creative combination of existing drugs
  - Good coverage of different mechanism classes
  
- Improvement Areas:
  - Consider BBB permeability constraints upfront
  - Include more specific molecular targets
  - Address potential drug interactions
  
- Specific Recommendations:
  1. Add BBB permeability check to hypothesis template
  2. Require identification of specific protein targets
  3. Include preliminary safety assessment

Reflection Agent Feedback:
- Missed Issues:
  - Overlooked drug interaction risks in 30% of reviews
  - Inconsistent evaluation of novelty claims
  
- Suggested Focus Areas:
  1. Standardize novelty assessment criteria
  2. Always check for drug-drug interactions
  3. Verify experimental feasibility claims
```

### Example 3: Research Overview (NIH Format)
```
Research Goal: "Novel treatments for liver fibrosis"

SPECIFIC AIMS

The long-term goal is to develop effective therapies for liver fibrosis, 
a major cause of morbidity affecting millions worldwide. Based on our 
AI-assisted hypothesis generation, we propose three innovative approaches:

Aim 1: Investigate epigenetic modulators for fibrosis reversal
- Test BET inhibitors in hepatic stellate cells
- Evaluate HDAC6-specific inhibitors
- Assess combination epigenetic therapy

Aim 2: Develop targeted anti-fibrotic cytokine delivery
- Engineer IL-10 variants with enhanced stability
- Create hepatocyte-specific delivery vectors
- Test in humanized liver organoids

Aim 3: Explore CRISPR-based stellate cell reprogramming
- Design guide RNAs for key fibrotic genes
- Develop AAV-based delivery system
- Validate in patient-derived organoids

Expected Outcomes: These studies will identify 2-3 lead candidates
for preclinical development, potentially transforming fibrosis treatment.
```

## Performance Characteristics

### Processing Requirements
- Review analysis: O(n*m) where n=hypotheses, m=review types
- Pattern detection: O(n²) for cross-hypothesis patterns
- Feedback generation: O(a) where a=number of agents
- Overview synthesis: O(n log n) for hypothesis ranking

### Quality Metrics
- Pattern detection accuracy: >85% agreement with expert analysis
- Feedback actionability: >90% of recommendations implementable
- Overview coherence: >4.0/5.0 expert rating
- Contact relevance: >80% appropriate suggestions

### Timing Constraints
- Meta-review generation: Complete within 5 minutes
- Research overview: Format within 10 minutes
- Feedback propagation: Available for next iteration
- Contact identification: Real-time during overview generation

## Tool Calling Enhancement (Phase 14)

### Why Tool Calling for Meta-Review?

The Meta-Review Agent's comprehensive analysis involves:
1. **Large-scale data aggregation** - Analyzing 50-200+ reviews and debates
2. **Selective deep-dive** - Need detailed context only for pattern confirmation
3. **Statistical analysis** - Compute frequencies, trends, correlations on demand
4. **Iterative refinement** - Discover patterns, then gather more evidence
5. **Comparative analysis** - Compare current iteration with historical data

**Problem with BAML-only approach:**
```python
# Must load EVERYTHING upfront for analysis
async def generate_meta_review_baml_only():
    # Load all data - can't be selective
    all_reviews = await context.get_all_reviews()  # 100+ reviews
    all_debates = await context.get_all_debates()  # 200+ debates
    all_hypotheses = await context.get_all_hypotheses()  # 50+ hypotheses
    all_rankings = await context.get_ranking_history()
    previous_meta_reviews = await context.get_previous_meta_reviews()

    # Massive prompt - 50k+ tokens
    result = await b.GenerateMetaReview(
        reviews=all_reviews,  # Mostly unused - only patterns matter
        debates=all_debates,  # Mostly unused - only key arguments matter
        hypotheses=all_hypotheses,  # Mostly unused - only top ones matter
        rankings=all_rankings,
        previous_reviews=previous_meta_reviews
    )
```

**Token waste:** 70-90% of loaded content unused. LLM only needs:
- Review summaries (not full text) for pattern detection
- Key debate arguments (not full transcripts) for synthesis
- Top-ranked hypotheses (not all 50) for overview
- Statistical aggregates (not raw data) for trends

**With tool calling:**
```python
# LLM requests only what it needs when it needs it
result = await b.GenerateMetaReviewWithTools(
    iteration_number=5,
    research_goal="liver fibrosis treatments"
)
# LLM discovers patterns iteratively:
# 1. get_review_statistics() -> "38/45 mention BBB issues"
# 2. get_reviews_by_pattern("blood-brain barrier") -> Confirm pattern
# 3. get_hypothesis_details(top_3_ids) -> Build research overview
# 4. get_iteration_comparison(4, 5) -> Assess progress
```

**Benefits:**
- **70-90% token reduction** - Load summaries, not full content
- **Iterative pattern discovery** - Explore trends dynamically
- **Statistical focus** - Aggregate first, deep-dive second
- **Scalable analysis** - Works with 10 or 1000 hypotheses

### Tool Definitions

```python
tool get_review_statistics(
    iteration_number: int? = None,  # None for current iteration
    group_by: string = "pattern"  # "pattern", "review_type", "hypothesis"
) -> ReviewStats {
    description: "Get aggregate statistics about reviews (pattern frequencies, average scores, etc.)"
}

tool get_reviews_by_pattern(
    pattern_keyword: string,
    min_frequency: int = 3,
    include_full_text: bool = False
) -> Review[] {
    description: "Fetch reviews mentioning a specific pattern. Set include_full_text=False for summaries only"
}

tool get_debate_key_arguments(
    min_elo_threshold: float = 1300.0,
    limit: int = 20
) -> DebateArgument[] {
    description: "Extract key arguments from high-stakes debates (hypothesis ratings above threshold)"
}

tool get_top_hypotheses(
    limit: int = 10,
    include_reviews: bool = False
) -> Hypothesis[] {
    description: "Fetch top-ranked hypotheses by Elo rating"
}

tool get_hypothesis_cluster_summary(
    cluster_id: string
) -> ClusterSummary {
    description: "Get summary of hypothesis cluster (theme, member count, average Elo)"
}

tool get_iteration_comparison(
    iteration_1: int,
    iteration_2: int
) -> IterationComparison {
    description: "Compare metrics between two iterations (Elo distribution, review quality, etc.)"
}

tool get_agent_performance_metrics(
    agent_name: string,
    metric_type: string  # "quality", "consistency", "coverage"
) -> AgentMetrics {
    description: "Get performance metrics for specific agent"
}

tool get_literature_citations(
    min_citation_count: int = 2
) -> Citation[] {
    description: "Fetch literature citations appearing in multiple hypotheses"
}

tool identify_domain_experts(
    literature_citations: Citation[],
    min_publications: int = 3
) -> Expert[] {
    description: "Identify experts based on citation authorship patterns"
}

tool compute_pattern_correlation(
    pattern_1: string,
    pattern_2: string
) -> CorrelationResult {
    description: "Compute correlation between two review patterns"
}
```

### Enhanced BAML Functions

#### Meta-Review Generation with Tool Calling

```baml
function GenerateMetaReviewWithTools(
    iteration_number: int,
    research_goal: string
) -> MetaReview {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a meta-analyst synthesizing insights from AI-generated research reviews and debates.

        Available tools:
        - get_review_statistics: Get aggregate stats (pattern frequencies, scores)
        - get_reviews_by_pattern: Fetch reviews mentioning specific patterns
        - get_debate_key_arguments: Extract key arguments from high-stakes debates
        - get_top_hypotheses: Get top-ranked hypotheses
        - get_hypothesis_cluster_summary: Understand hypothesis themes
        - get_iteration_comparison: Compare with previous iterations
        - get_agent_performance_metrics: Assess individual agent quality
        - compute_pattern_correlation: Find relationships between patterns

        {{ _.role("user") }}
        Generate comprehensive meta-review for iteration {{ iteration_number }}:
        Research goal: {{ research_goal }}

        PROCESS:
        1. Get review statistics to identify common patterns
        2. For each pattern with frequency >20%:
           - Fetch example reviews to confirm pattern
           - Assess impact on hypothesis quality
        3. Extract key debate arguments from high-Elo matches
        4. Compare iteration metrics with previous iteration
        5. Get agent performance metrics for each agent
        6. Generate actionable feedback for each agent
        7. Identify cross-cutting themes and improvements

        OUTPUT FORMAT:
        - synthesis_summary: High-level overview of findings
        - common_patterns: List of patterns with frequency, impact, examples
        - agent_specific_feedback: Tailored recommendations per agent
        - iteration_improvements: Progress metrics and next priorities
    "#
}
```

#### Research Overview Generation with Tool Calling

```baml
function GenerateResearchOverviewWithTools(
    research_goal: string,
    target_format: string = "NIH_specific_aims"
) -> ResearchOverview {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a research strategist synthesizing AI-generated hypotheses into coherent research directions.

        Available tools:
        - get_top_hypotheses: Fetch highest-rated hypotheses
        - get_hypothesis_cluster_summary: Understand thematic groupings
        - get_literature_citations: Find frequently cited papers
        - identify_domain_experts: Suggest potential collaborators

        {{ _.role("user") }}
        Create research overview for: {{ research_goal }}
        Target format: {{ target_format }}

        PROCESS:
        1. Fetch top 15-20 hypotheses by Elo rating
        2. Get cluster summaries to identify research areas
        3. For each research area:
           - Select 3-5 representative hypotheses
           - Justify area importance
           - Propose specific experiments
        4. Get literature citations for context
        5. Identify domain experts for collaboration
        6. Synthesize into {{ target_format }} format

        OUTPUT FORMAT (NIH Specific Aims):
        - executive_summary: Long-term goal and rationale
        - research_areas: 3-4 specific aims with experiments
        - innovation_highlights: Novel aspects
        - potential_collaborators: Relevant experts
    "#
}
```

#### Contact Identification with Tool Calling

```baml
function IdentifyResearchContactsWithTools(
    hypothesis_ids: string[]
) -> ContactList {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a research networking specialist identifying potential collaborators.

        Available tools:
        - get_literature_citations: Get citations from hypotheses
        - identify_domain_experts: Find experts based on publications
        - get_hypothesis_cluster_summary: Understand expertise areas needed

        {{ _.role("user") }}
        Identify research contacts relevant to these hypotheses:
        {{ hypothesis_ids }}

        PROCESS:
        1. Get all literature citations from the hypotheses
        2. Identify authors who appear in 3+ citations
        3. Get cluster summaries to understand expertise gaps
        4. Prioritize experts by relevance and publication count
        5. Group by expertise area
        6. Provide reasoning for each suggested contact

        OUTPUT FORMAT:
        - contacts: List with name, institution, expertise, reasoning
        - expertise_gaps: Areas lacking identified experts
        - collaboration_opportunities: Suggested synergies
    "#
}
```

### Tool Handler Implementations

#### Statistical Analysis Handlers

```python
class GetReviewStatisticsTool(ToolHandler):
    """Compute aggregate review statistics."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Get review statistics grouped by pattern."""
        iteration = parameters.get("iteration_number")
        group_by = parameters.get("group_by", "pattern")

        try:
            reviews = await self.context.get_reviews(iteration=iteration)

            if group_by == "pattern":
                # Extract and count patterns
                pattern_counts = {}
                for review in reviews:
                    for issue in review.identified_issues:
                        pattern_counts[issue] = pattern_counts.get(issue, 0) + 1

                return {
                    "total_reviews": len(reviews),
                    "pattern_frequencies": [
                        {
                            "pattern": pattern,
                            "count": count,
                            "percentage": round(count / len(reviews) * 100, 1)
                        }
                        for pattern, count in sorted(
                            pattern_counts.items(),
                            key=lambda x: x[1],
                            reverse=True
                        )
                    ],
                    "average_scores": {
                        "novelty": np.mean([r.novelty_score for r in reviews]),
                        "correctness": np.mean([r.correctness_score for r in reviews]),
                        "testability": np.mean([r.testability_score for r in reviews])
                    }
                }

            elif group_by == "review_type":
                # Group by review type
                by_type = {}
                for review in reviews:
                    rt = review.review_type
                    if rt not in by_type:
                        by_type[rt] = []
                    by_type[rt].append(review)

                return {
                    "review_type_distribution": {
                        rtype: len(revs)
                        for rtype, revs in by_type.items()
                    }
                }

        except Exception as e:
            return {
                "error": f"Failed to compute statistics: {str(e)}"
            }


class GetReviewsByPatternTool(ToolHandler):
    """Fetch reviews matching a specific pattern."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Find reviews mentioning pattern."""
        pattern = parameters["pattern_keyword"].lower()
        min_freq = parameters.get("min_frequency", 3)
        include_full = parameters.get("include_full_text", False)

        try:
            reviews = await self.context.get_all_reviews()

            # Filter by pattern
            matching = [
                r for r in reviews
                if any(pattern in issue.lower() for issue in r.identified_issues)
            ]

            if len(matching) < min_freq:
                return {
                    "message": f"Pattern '{pattern}' found in only {len(matching)} reviews (below threshold {min_freq})"
                }

            # Return summaries or full text
            if include_full:
                return [
                    {
                        "hypothesis_id": r.hypothesis_id,
                        "review_type": r.review_type,
                        "full_critique": r.critique,
                        "pattern_mentions": [
                            issue for issue in r.identified_issues
                            if pattern in issue.lower()
                        ]
                    }
                    for r in matching
                ]
            else:
                # Return summaries only
                return [
                    {
                        "hypothesis_id": r.hypothesis_id,
                        "pattern_summary": r.identified_issues,
                        "scores": {
                            "novelty": r.novelty_score,
                            "correctness": r.correctness_score,
                            "testability": r.testability_score
                        }
                    }
                    for r in matching
                ]

        except Exception as e:
            return {
                "error": f"Failed to fetch reviews: {str(e)}"
            }


class GetDebateKeyArgumentsTool(ToolHandler):
    """Extract key arguments from tournament debates."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Get key arguments from high-stakes debates."""
        min_elo = parameters.get("min_elo_threshold", 1300.0)
        limit = parameters.get("limit", 20)

        try:
            # Get debates involving high-rated hypotheses
            debates = await self.context.get_tournament_debates(
                min_elo=min_elo,
                limit=limit
            )

            # Extract key arguments (not full transcript)
            return [
                {
                    "match_id": d.id,
                    "hypothesis_ids": [d.hypothesis_1_id, d.hypothesis_2_id],
                    "winner_id": d.winner_id,
                    "key_arguments": d.key_arguments,  # Pre-extracted summaries
                    "decision_rationale": d.decision_rationale,
                    "avg_elo": (d.h1_elo + d.h2_elo) / 2
                }
                for d in debates
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch debates: {str(e)}"
            }


class GetIterationComparisonTool(ToolHandler):
    """Compare metrics between iterations."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Compare two iterations."""
        iter_1 = parameters["iteration_1"]
        iter_2 = parameters["iteration_2"]

        try:
            # Get hypotheses from both iterations
            hyps_1 = await self.context.get_hypotheses(iteration=iter_1)
            hyps_2 = await self.context.get_hypotheses(iteration=iter_2)

            # Compare Elo distributions
            elos_1 = [h.elo_rating for h in hyps_1]
            elos_2 = [h.elo_rating for h in hyps_2]

            # Get reviews for quality comparison
            reviews_1 = await self.context.get_reviews(iteration=iter_1)
            reviews_2 = await self.context.get_reviews(iteration=iter_2)

            return {
                "hypothesis_count": {
                    "iteration_1": len(hyps_1),
                    "iteration_2": len(hyps_2),
                    "change": len(hyps_2) - len(hyps_1)
                },
                "elo_distribution": {
                    "iteration_1": {
                        "mean": np.mean(elos_1),
                        "median": np.median(elos_1),
                        "max": max(elos_1),
                        "top_10_avg": np.mean(sorted(elos_1, reverse=True)[:10])
                    },
                    "iteration_2": {
                        "mean": np.mean(elos_2),
                        "median": np.median(elos_2),
                        "max": max(elos_2),
                        "top_10_avg": np.mean(sorted(elos_2, reverse=True)[:10])
                    },
                    "improvement": {
                        "mean_change": np.mean(elos_2) - np.mean(elos_1),
                        "top_10_change": np.mean(sorted(elos_2, reverse=True)[:10]) - np.mean(sorted(elos_1, reverse=True)[:10])
                    }
                },
                "review_quality": {
                    "iteration_1": {
                        "avg_novelty": np.mean([r.novelty_score for r in reviews_1]),
                        "avg_correctness": np.mean([r.correctness_score for r in reviews_1])
                    },
                    "iteration_2": {
                        "avg_novelty": np.mean([r.novelty_score for r in reviews_2]),
                        "avg_correctness": np.mean([r.correctness_score for r in reviews_2])
                    }
                }
            }

        except Exception as e:
            return {
                "error": f"Failed to compare iterations: {str(e)}"
            }


class GetAgentPerformanceMetricsTool(ToolHandler):
    """Get agent-specific performance metrics."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Fetch performance metrics for agent."""
        agent_name = parameters["agent_name"]
        metric_type = parameters["metric_type"]

        try:
            if agent_name == "generation_agent":
                hypotheses = await self.context.get_all_hypotheses()
                reviews = await self.context.get_all_reviews()

                return {
                    "agent": "generation_agent",
                    "total_hypotheses": len(hypotheses),
                    "avg_elo": np.mean([h.elo_rating for h in hypotheses]),
                    "citation_coverage": sum(1 for h in hypotheses if h.citations) / len(hypotheses),
                    "avg_review_scores": {
                        "novelty": np.mean([r.novelty_score for r in reviews]),
                        "correctness": np.mean([r.correctness_score for r in reviews])
                    }
                }

            elif agent_name == "reflection_agent":
                reviews = await self.context.get_all_reviews()

                return {
                    "agent": "reflection_agent",
                    "total_reviews": len(reviews),
                    "review_consistency": self._compute_consistency(reviews),
                    "coverage": {
                        "novelty_reviews": sum(1 for r in reviews if r.review_type == "novelty"),
                        "correctness_reviews": sum(1 for r in reviews if r.review_type == "correctness")
                    }
                }

            elif agent_name == "ranking_agent":
                debates = await self.context.get_all_tournament_debates()

                return {
                    "agent": "ranking_agent",
                    "total_debates": len(debates),
                    "avg_debate_quality": self._assess_debate_quality(debates),
                    "ranking_convergence": self._compute_convergence()
                }

        except Exception as e:
            return {
                "error": f"Failed to fetch metrics: {str(e)}"
            }
```

#### Research Contact Handlers

```python
class GetLiteratureCitationsTool(ToolHandler):
    """Fetch literature citations from hypotheses."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Get citations appearing in multiple hypotheses."""
        min_count = parameters.get("min_citation_count", 2)

        try:
            hypotheses = await self.context.get_all_hypotheses()

            # Extract all citations
            citation_map = {}
            for hyp in hypotheses:
                for citation in hyp.citations:
                    key = citation.doi or citation.title
                    if key not in citation_map:
                        citation_map[key] = {
                            "citation": citation,
                            "hypothesis_ids": []
                        }
                    citation_map[key]["hypothesis_ids"].append(hyp.id)

            # Filter by min_count
            frequent_citations = [
                {
                    "title": data["citation"].title,
                    "authors": data["citation"].authors,
                    "year": data["citation"].year,
                    "doi": data["citation"].doi,
                    "hypothesis_count": len(data["hypothesis_ids"]),
                    "hypothesis_ids": data["hypothesis_ids"]
                }
                for data in citation_map.values()
                if len(data["hypothesis_ids"]) >= min_count
            ]

            return sorted(
                frequent_citations,
                key=lambda x: x["hypothesis_count"],
                reverse=True
            )

        except Exception as e:
            return {
                "error": f"Failed to fetch citations: {str(e)}"
            }


class IdentifyDomainExpertsTool(ToolHandler):
    """Identify domain experts from citations."""

    def __init__(self, literature_client: LiteratureClient):
        self.lit_client = literature_client

    async def execute(self, parameters: dict) -> List[dict]:
        """Find experts based on authorship patterns."""
        citations = parameters["literature_citations"]
        min_pubs = parameters.get("min_publications", 3)

        try:
            # Count author appearances
            author_counts = {}
            author_details = {}

            for citation in citations:
                for author in citation["authors"]:
                    if author not in author_counts:
                        author_counts[author] = []
                    author_counts[author].append(citation)

            # Filter by min_publications
            experts = []
            for author, pubs in author_counts.items():
                if len(pubs) >= min_pubs:
                    # Fetch author details (institution, etc.)
                    details = await self.lit_client.get_author_details(author)

                    experts.append({
                        "name": author,
                        "institution": details.get("institution", "Unknown"),
                        "publication_count": len(pubs),
                        "relevant_publications": [
                            {
                                "title": p["title"],
                                "year": p["year"]
                            }
                            for p in pubs
                        ],
                        "expertise_areas": self._infer_expertise(pubs)
                    })

            return sorted(
                experts,
                key=lambda x: x["publication_count"],
                reverse=True
            )

        except Exception as e:
            return {
                "error": f"Failed to identify experts: {str(e)}"
            }

    def _infer_expertise(self, publications: List[dict]) -> List[str]:
        """Infer expertise areas from publication titles."""
        # Simple keyword extraction - could use more sophisticated NLP
        keywords = set()
        for pub in publications:
            title = pub["title"].lower()
            # Extract key domain terms (simplified)
            if "fibrosis" in title:
                keywords.add("liver fibrosis")
            if "crispr" in title:
                keywords.add("gene editing")
            # ... more patterns ...

        return list(keywords)
```

### Integration with MetaReviewAgent

```python
class MetaReviewAgent:
    """Meta-analysis agent with tool calling enhancement."""

    def __init__(
        self,
        context_memory: ContextMemory,
        literature_client: LiteratureClient,
        tool_registry: ToolRegistry
    ):
        self.context = context_memory
        self.lit_client = literature_client
        self.tool_registry = tool_registry
        self._register_tools()

    def _register_tools(self):
        """Register meta-review specific tools."""
        self.tool_registry.register(
            "get_review_statistics",
            GetReviewStatisticsTool(self.context)
        )
        self.tool_registry.register(
            "get_reviews_by_pattern",
            GetReviewsByPatternTool(self.context)
        )
        self.tool_registry.register(
            "get_debate_key_arguments",
            GetDebateKeyArgumentsTool(self.context)
        )
        self.tool_registry.register(
            "get_top_hypotheses",
            GetTopHypothesesTool(self.context)
        )
        self.tool_registry.register(
            "get_iteration_comparison",
            GetIterationComparisonTool(self.context)
        )
        self.tool_registry.register(
            "get_agent_performance_metrics",
            GetAgentPerformanceMetricsTool(self.context)
        )
        self.tool_registry.register(
            "get_literature_citations",
            GetLiteratureCitationsTool(self.context)
        )
        self.tool_registry.register(
            "identify_domain_experts",
            IdentifyDomainExpertsTool(self.lit_client)
        )

    async def generate_meta_review(
        self,
        iteration_number: int,
        research_goal: str
    ) -> MetaReview:
        """Generate meta-review using tool-enhanced analysis."""
        from baml_client import b

        # LLM discovers patterns iteratively using tools
        meta_review = await b.GenerateMetaReviewWithTools(
            iteration_number=iteration_number,
            research_goal=research_goal
        )

        return meta_review

    async def generate_research_overview(
        self,
        research_goal: str,
        target_format: str = "NIH_specific_aims"
    ) -> ResearchOverview:
        """Generate research overview using tool-enhanced synthesis."""
        from baml_client import b

        overview = await b.GenerateResearchOverviewWithTools(
            research_goal=research_goal,
            target_format=target_format
        )

        return overview
```

### Example Meta-Review Flow

#### Efficient Pattern Discovery

```
Task: Generate meta-review for iteration 5 (45 hypotheses, 135 reviews, 180 debates)

LLM reasoning (via tool calls):
1. [Calls get_review_statistics(iteration_number=5, group_by="pattern")]
   -> Gets: {
        "pattern_frequencies": [
          {"pattern": "blood-brain barrier", "count": 38, "percentage": 84.4},
          {"pattern": "incomplete mechanism", "count": 28, "percentage": 62.2},
          ...
        ],
        "average_scores": {"novelty": 0.72, "correctness": 0.68}
      }
   -> INSIGHT: BBB is major issue (84% frequency)

2. [Calls get_reviews_by_pattern("blood-brain barrier", include_full_text=False)]
   -> Gets: 38 review summaries confirming BBB concerns
   -> PATTERN CONFIRMED: High-impact pattern requiring feedback

3. [Calls get_debate_key_arguments(min_elo_threshold=1300, limit=15)]
   -> Gets: Key arguments from top debates
   -> INSIGHT: Top hypotheses focus on BBB-permeable compounds

4. [Calls get_iteration_comparison(4, 5)]
   -> Gets: {
        "elo_distribution": {
          "improvement": {"mean_change": +45, "top_10_change": +62}
        }
      }
   -> INSIGHT: Significant improvement over iteration 4

5. [Calls get_agent_performance_metrics("generation_agent", "quality")]
   -> Gets: {"citation_coverage": 0.95, "avg_elo": 1285}
   -> FEEDBACK: Strong citation usage, could improve hypothesis quality

6. [Generates comprehensive meta-review with actionable feedback]

Token savings: ~78%
- Used statistics instead of loading all 135 reviews
- Fetched summaries instead of full debate transcripts
- Computed aggregates instead of passing raw data
- Only deep-dived into high-frequency patterns
```

### Testing Strategy

#### Unit Tests

```python
# tests/unit/test_meta_review_agent_tools.py

@pytest.mark.asyncio
async def test_get_review_statistics_tool():
    """Test review statistics computation."""
    context = MockContextMemory()
    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "iteration_number": 5,
        "group_by": "pattern"
    })

    assert result["total_reviews"] > 0
    assert "pattern_frequencies" in result
    assert "average_scores" in result

@pytest.mark.asyncio
async def test_get_iteration_comparison_tool():
    """Test iteration comparison."""
    context = MockContextMemory()
    tool = GetIterationComparisonTool(context)

    result = await tool.execute({
        "iteration_1": 4,
        "iteration_2": 5
    })

    assert "hypothesis_count" in result
    assert "elo_distribution" in result
    assert "improvement" in result["elo_distribution"]
```

#### Integration Tests

```python
# tests/integration/test_phase14_meta_review_real.py

@pytest.mark.real_llm
async def test_meta_review_with_tools():
    """Test tool-enhanced meta-review generation."""
    meta_agent = MetaReviewAgent(context, lit_client, tool_registry)

    # Real LLM meta-review with tools
    meta_review = await meta_agent.generate_meta_review(
        iteration_number=5,
        research_goal="liver fibrosis treatments"
    )

    # Verify comprehensive analysis
    assert len(meta_review.common_patterns) >= 3
    assert all(p.frequency >= 3 for p in meta_review.common_patterns)
    assert "generation_agent" in meta_review.agent_specific_feedback
    assert len(meta_review.iteration_improvements.next_iteration_priorities) > 0

    # Verify tool efficiency
    assert meta_review.tool_calls_made > 5  # Used multiple tools
    assert "get_review_statistics" in meta_review.tools_used
```

### Performance Metrics

#### Token Reduction

```
Without tools (BAML-only):
- 45 hypotheses × 1000 tokens = 45,000 tokens
- 135 reviews × 500 tokens = 67,500 tokens
- 180 debates × 800 tokens = 144,000 tokens
- Total context: ~256,000 tokens (exceeds limits!)

With tools:
- Statistics call: ~500 tokens
- Pattern summaries: ~5,000 tokens
- Key arguments: ~8,000 tokens
- Iteration comparison: ~2,000 tokens
- Agent metrics: ~3,000 tokens
- Total context: ~18,500 tokens (-93% reduction!)
```

#### Quality Metrics

```
Success criteria:
- Pattern detection accuracy: >90% vs manual analysis
- Feedback actionability: >85% implementable recommendations
- Overview coherence: >4.5/5 expert rating
- Contact relevance: >85% appropriate suggestions
```

### Migration Plan

#### Week 1-2: Statistical Tools
- Implement review statistics and pattern detection tools
- Implement iteration comparison tools
- Write unit tests for statistical computations

#### Week 3-4: Analysis Tools
- Implement debate argument extraction
- Implement agent performance metrics
- Test with mocked data

#### Week 5-6: Contact Identification
- Implement literature citation tools
- Implement domain expert identification
- Integrate with literature APIs

#### Week 7-8: BAML Integration & Testing
- Implement GenerateMetaReviewWithTools BAML function
- Implement GenerateResearchOverviewWithTools
- Real LLM testing with full iteration data
- Measure token reduction and quality

#### Week 9-10: Production Deployment
- Deploy tool-enhanced meta-review
- Run side-by-side with BAML-only for validation
- Monitor feedback quality
- Full migration after validation

### Success Metrics

```yaml
phase_14_success_criteria:
  token_efficiency:
    target: "70-90% reduction in context tokens"
    measurement: "Average tokens for meta-review generation"

  scalability:
    target: "Handle 100+ hypotheses without context overflow"
    measurement: "Maximum hypothesis count processable"

  pattern_detection:
    target: ">90% pattern detection accuracy"
    measurement: "Agreement with expert manual analysis"

  feedback_quality:
    target: ">85% actionable recommendations"
    measurement: "Expert review of feedback implementability"
```

## Autonomous Monitoring Loops (ACADEMY-Inspired Pattern)

### Overview

The Meta-Review Agent can optionally run in **autonomous monitoring mode**, continuously watching research progress and proactively intervening when issues are detected. This pattern is inspired by ACADEMY's `@loop` decorator for autonomous agent behavior.

### Motivation

**Current (Reactive)**: Meta-Review Agent generates reports only when explicitly requested by Supervisor
- Supervisor must detect issues manually
- Feedback only provided after iteration completes
- No proactive quality assurance

**Enhanced (Autonomous)**: Meta-Review Agent continuously monitors research health
- Detects stagnation, quality degradation, conflicting patterns automatically
- Triggers interventions without waiting for Supervisor
- Provides real-time quality assurance
- Reduces user intervention requirements

### Behavioral Contract

**Autonomous Monitoring Mode**:
- MUST run in background without blocking other agent operations
- MUST check research health at configurable intervals (default: 10 minutes)
- MUST gracefully shutdown when requested
- SHOULD log all detected issues and interventions
- SHOULD avoid duplicate interventions (track recent actions)

**Intervention Triggers**:
- Research stagnation: No high-quality hypotheses in >4 hours
- Quality degradation: Average review score <0.3
- Conflicting evidence: >5 hypotheses with contradictory reviews
- Ranking convergence failure: Elo ratings not stabilizing
- Agent performance decline: Metrics drop below thresholds

### Implementation

#### Agent Class Structure

```python
class MetaReviewAgent:
    """Meta-analysis agent with autonomous monitoring."""

    def __init__(
        self,
        context_memory: ContextMemory,
        supervisor_agent: Optional['SupervisorAgent'] = None,
        literature_client: Optional[LiteratureClient] = None,
        tool_registry: Optional[ToolRegistry] = None,
        monitoring_config: Optional[dict] = None
    ):
        self.context = context_memory
        self.supervisor = supervisor_agent
        self.lit_client = literature_client
        self.tool_registry = tool_registry

        # Autonomous monitoring state
        self.monitoring_task: Optional[asyncio.Task] = None
        self._shutdown_event = asyncio.Event()
        self._last_interventions: dict[str, float] = {}  # Track recent actions

        # Configuration
        self.config = monitoring_config or {
            'check_interval': 600,  # 10 minutes
            'stagnation_threshold_hours': 4,
            'quality_threshold': 0.3,
            'conflict_threshold': 5,
            'intervention_cooldown': 3600  # 1 hour between same intervention
        }

    async def start_monitoring(self):
        """Start autonomous research health monitoring loop.

        This enables proactive quality assurance and intervention.
        The monitoring loop runs in the background without blocking
        other agent operations.

        Raises:
            RuntimeError: If monitoring is already running
        """
        if self.monitoring_task is not None:
            raise RuntimeError("Monitoring loop is already running")

        logger.info("Starting autonomous monitoring loop")
        self.monitoring_task = asyncio.create_task(self._monitoring_loop())

    async def stop_monitoring(self):
        """Gracefully stop autonomous monitoring loop.

        Waits for current monitoring cycle to complete before stopping.
        """
        if self.monitoring_task is None:
            logger.warning("Monitoring loop not running")
            return

        logger.info("Stopping autonomous monitoring loop")
        self._shutdown_event.set()

        try:
            await asyncio.wait_for(self.monitoring_task, timeout=30.0)
        except asyncio.TimeoutError:
            logger.error("Monitoring loop did not stop gracefully, cancelling")
            self.monitoring_task.cancel()

        self.monitoring_task = None
        self._shutdown_event.clear()

    async def _monitoring_loop(self):
        """Main autonomous monitoring loop (inspired by ACADEMY @loop pattern).

        Continuously monitors research health and triggers interventions
        when issues are detected. Runs until shutdown_event is set.
        """
        while not self._shutdown_event.is_set():
            try:
                await self._check_research_health()
            except Exception as e:
                logger.error(f"Error in monitoring loop: {e}", exc_info=True)

            # Wait for next check interval or shutdown
            try:
                await asyncio.wait_for(
                    self._shutdown_event.wait(),
                    timeout=self.config['check_interval']
                )
            except asyncio.TimeoutError:
                pass  # Normal - time to check again

    async def _check_research_health(self):
        """Check research health and trigger interventions if needed.

        Monitors multiple dimensions:
        - Hypothesis quality and generation rate
        - Review consistency and scores
        - Ranking convergence
        - Agent performance metrics

        Triggers interventions when thresholds are exceeded.
        """
        logger.debug("Checking research health...")

        # Get current research statistics
        stats = await self.context.get_review_statistics()

        # Check for stagnation
        await self._check_stagnation(stats)

        # Check for quality issues
        await self._check_quality(stats)

        # Check for conflicting evidence
        await self._check_conflicts(stats)

        # Check for ranking convergence
        await self._check_ranking_convergence()

        # Check agent performance
        await self._check_agent_performance()

    async def _check_stagnation(self, stats: dict):
        """Detect research stagnation and trigger paradigm shift if needed.

        Args:
            stats: Current research statistics
        """
        hours_since_good_hyp = stats.get('hours_since_last_good_hypothesis', 0)
        threshold = self.config['stagnation_threshold_hours']

        if hours_since_good_hyp > threshold:
            # Check intervention cooldown
            if self._should_intervene('stagnation'):
                logger.warning(
                    f"Research stagnation detected: "
                    f"{hours_since_good_hyp:.1f} hours since last good hypothesis"
                )

                if self.supervisor:
                    await self.supervisor.suggest_paradigm_shift(
                        reason="Stagnation detected by autonomous monitoring"
                    )

                self._record_intervention('stagnation')

    async def _check_quality(self, stats: dict):
        """Detect quality degradation and trigger mass evolution if needed.

        Args:
            stats: Current research statistics
        """
        avg_score = stats.get('avg_review_score', 1.0)
        threshold = self.config['quality_threshold']

        if avg_score < threshold:
            if self._should_intervene('quality'):
                logger.warning(
                    f"Low hypothesis quality detected: "
                    f"avg_score={avg_score:.2f} (threshold={threshold})"
                )

                # Trigger meta-review to identify specific issues
                meta_review = await self.generate_meta_review(
                    iteration_number=stats.get('current_iteration', 0),
                    research_goal=stats.get('research_goal', 'unknown')
                )

                # Share findings with supervisor for evolution trigger
                if self.supervisor:
                    await self.supervisor.handle_quality_alert(
                        meta_review=meta_review,
                        avg_score=avg_score
                    )

                self._record_intervention('quality')

    async def _check_conflicts(self, stats: dict):
        """Detect conflicting reviews and synthesize resolution.

        Args:
            stats: Current research statistics
        """
        conflicts = stats.get('conflicting_reviews_count', 0)
        threshold = self.config['conflict_threshold']

        if conflicts > threshold:
            if self._should_intervene('conflicts'):
                logger.info(
                    f"Found {conflicts} conflicting reviews, "
                    f"synthesizing conflict resolution"
                )

                # Generate conflict resolution analysis
                await self._synthesize_conflict_resolution()

                self._record_intervention('conflicts')

    async def _check_ranking_convergence(self):
        """Monitor ranking convergence and detect issues."""
        try:
            # Get Elo rating stability metrics
            convergence = await self.context.get_ranking_convergence_metrics()

            if not convergence.get('is_converging', True):
                logger.warning(
                    f"Ranking not converging: "
                    f"variance={convergence.get('variance', 0):.2f}"
                )

                # Could trigger additional ranking rounds or analysis

        except Exception as e:
            logger.error(f"Error checking ranking convergence: {e}")

    async def _check_agent_performance(self):
        """Monitor individual agent performance metrics."""
        try:
            for agent_name in ['generation', 'reflection', 'ranking', 'evolution']:
                metrics = await self.context.get_agent_state(f'{agent_name}_agent')

                # Check for performance degradation
                if metrics.get('recent_quality_score', 1.0) < 0.5:
                    logger.warning(
                        f"{agent_name} agent performance degraded: "
                        f"score={metrics.get('recent_quality_score', 0):.2f}"
                    )

        except Exception as e:
            logger.error(f"Error checking agent performance: {e}")

    async def _synthesize_conflict_resolution(self):
        """Synthesize resolution for conflicting reviews.

        Analyzes conflicting reviews and generates meta-analysis
        to help resolve contradictions.
        """
        # Get conflicting reviews
        conflicts = await self.context.get_conflicting_reviews()

        # Generate synthesis using BAML
        from baml_client import b

        resolution = await b.SynthesizeConflictResolution(
            conflicts=conflicts
        )

        # Store resolution for supervisor/user review
        await self.context.store_conflict_resolution(resolution)

        logger.info(f"Synthesized resolution for {len(conflicts)} conflicts")

    def _should_intervene(self, intervention_type: str) -> bool:
        """Check if intervention should be triggered (respects cooldown).

        Args:
            intervention_type: Type of intervention (stagnation, quality, conflicts)

        Returns:
            bool: True if intervention should proceed
        """
        import time

        last_time = self._last_interventions.get(intervention_type, 0)
        cooldown = self.config['intervention_cooldown']

        return (time.time() - last_time) > cooldown

    def _record_intervention(self, intervention_type: str):
        """Record intervention timestamp to prevent duplicate actions.

        Args:
            intervention_type: Type of intervention performed
        """
        import time
        self._last_interventions[intervention_type] = time.time()
```

#### BAML Function for Conflict Resolution

```baml
// baml_src/meta_review.baml

function SynthesizeConflictResolution(
    conflicts: ConflictingReviewSet[]
) -> ConflictResolution {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert at resolving contradictions in scientific reviews.

        {{ _.role("user") }}
        Analyze these conflicting reviews and synthesize a resolution:

        {% for conflict in conflicts %}
        Hypothesis: {{ conflict.hypothesis_id }}
        Review 1: {{ conflict.review_1_summary }}
        Review 2: {{ conflict.review_2_summary }}
        Contradiction: {{ conflict.conflict_description }}
        {% endfor %}

        Provide:
        1. Root cause of each conflict
        2. Which review is more scientifically sound (if determinable)
        3. Synthesis that resolves the contradiction
        4. Recommended action (revise hypothesis, get expert review, etc.)
    "#
}
```

#### Supervisor Integration

```python
class SupervisorAgent:
    """Supervisor with autonomous monitoring support."""

    async def suggest_paradigm_shift(self, reason: str):
        """Triggered by meta-review autonomous monitoring.

        Args:
            reason: Explanation of why paradigm shift is needed
        """
        logger.info(f"Paradigm shift suggested: {reason}")

        # Log event for user
        await self.context.log_event({
            'type': 'paradigm_shift_suggestion',
            'reason': reason,
            'timestamp': datetime.now()
        })

        # Could automatically trigger new generation strategy
        # or notify user for decision

    async def handle_quality_alert(
        self,
        meta_review: MetaReview,
        avg_score: float
    ):
        """Handle quality degradation alert from autonomous monitoring.

        Args:
            meta_review: Detailed analysis of quality issues
            avg_score: Current average quality score
        """
        logger.warning(f"Quality alert: avg_score={avg_score:.2f}")

        # Extract actionable recommendations
        recommendations = meta_review.agent_specific_feedback.get(
            'evolution_agent',
            {}
        ).get('specific_recommendations', [])

        if recommendations:
            # Trigger evolution with specific improvements
            await self.evolution_agent.trigger_mass_evolution(
                focus_areas=recommendations
            )
```

### Configuration

```yaml
# .aicoscientist/config.yaml

meta_review_agent:
  autonomous_monitoring:
    enabled: true  # Enable/disable autonomous monitoring
    check_interval: 600  # Check every 10 minutes

    thresholds:
      stagnation_hours: 4  # Trigger if no good hyp in 4 hours
      quality_score: 0.3   # Trigger if avg score < 0.3
      conflicts: 5         # Trigger if >5 conflicting reviews

    intervention_cooldown: 3600  # 1 hour between same intervention

    log_interventions: true  # Log all interventions to file
```

### Testing

```python
# tests/unit/test_meta_review_monitoring.py

@pytest.mark.asyncio
async def test_autonomous_monitoring_start_stop():
    """Test monitoring loop lifecycle."""
    agent = MetaReviewAgent(mock_context)

    # Start monitoring
    await agent.start_monitoring()
    assert agent.monitoring_task is not None

    # Stop monitoring
    await agent.stop_monitoring()
    assert agent.monitoring_task is None

@pytest.mark.asyncio
async def test_stagnation_detection():
    """Test stagnation detection and intervention."""
    agent = MetaReviewAgent(mock_context, mock_supervisor)

    # Mock stagnant research
    mock_context.set_stats({'hours_since_last_good_hypothesis': 5})

    await agent._check_stagnation(mock_context.stats)

    # Verify intervention triggered
    assert mock_supervisor.suggest_paradigm_shift.called

@pytest.mark.asyncio
async def test_intervention_cooldown():
    """Test intervention cooldown prevents duplicates."""
    agent = MetaReviewAgent(mock_context)

    # First intervention should proceed
    assert agent._should_intervene('stagnation') == True
    agent._record_intervention('stagnation')

    # Second intervention should be blocked (cooldown)
    assert agent._should_intervene('stagnation') == False

# tests/integration/test_phase15_autonomous_monitoring_real.py

@pytest.mark.real_llm
async def test_autonomous_monitoring_real_workflow():
    """Test autonomous monitoring with real research data."""
    agent = MetaReviewAgent(context, supervisor, lit_client, tool_registry)

    # Start monitoring
    await agent.start_monitoring()

    # Simulate research workflow
    # ... generate hypotheses, reviews, etc ...

    # Wait for monitoring to detect issues (if any)
    await asyncio.sleep(15)  # Wait for one monitoring cycle

    # Stop monitoring
    await agent.stop_monitoring()

    # Verify monitoring logged health checks
    events = await context.get_logged_events(type='monitoring_check')
    assert len(events) > 0
```

### Benefits

1. **Proactive Quality Assurance**: Detects issues before user notices
2. **Reduced User Intervention**: System self-corrects quality problems
3. **Continuous Improvement**: Always monitoring for optimization opportunities
4. **Early Warning System**: Alerts before research goes off-track
5. **Scalable**: Works in background without blocking other operations

### Migration Path

**Phase 15a (Initial)**: Implement reactive meta-review (current spec)
**Phase 15b (Enhancement)**: Add autonomous monitoring loops
- Default disabled, opt-in via config
- Simple interventions (logging only)
- Gradually add Supervisor integration

**Phase 16+**: Full autonomous mode
- Enabled by default
- Sophisticated interventions
- Machine learning for threshold tuning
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

## 🔧 Tool Calling Best Practices

### Overview: Tool Calling vs BAML

These are **complementary** technologies, not alternatives:

| Technology | Purpose | When to Use |
|------------|---------|-------------|
| **Tool Calling** | Data retrieval, system actions | Dynamic context, external data, reducing input tokens |
| **BAML** | Structured output parsing, reasoning | Complex logic, content generation, structured responses |

**Golden Rule:** BAML handles reasoning/content generation, tools handle data retrieval and actions.

### When to Use Tool Calling

✅ **Use tools when:**
- Context is too large to load upfront (>10K tokens)
- Need dynamic, LLM-driven data fetching
- Integrating external APIs (Semantic Scholar, etc.)
- Performing system actions (start research, generate hypotheses)
- Reducing token costs through selective loading

❌ **Don't use tools when:**
- All context fits in prompt (<5K tokens)
- Static data that doesn't change
- Simple transformations (use BAML functions)
- Need guaranteed structured output (use BAML for parsing)

### Tool Design Principles

#### 1. Granular, Single-Purpose Tools

```python
# ✅ GOOD: Focused tools
get_hypothesis_details(hypothesis_id: str, include_embedding: bool)
get_hypothesis_reviews(hypothesis_id: str, review_type: str)

# ❌ BAD: Monolithic tool
get_all_hypothesis_data(hypothesis_id: str, include_reviews: bool,
                        include_tournaments: bool, include_similar: bool)
```

**Why:** LLM can compose multiple calls. Small tools are easier to test and maintain.

#### 2. Self-Documenting Parameters

```python
# ✅ GOOD: Clear, typed parameters with descriptions
{
    "hypothesis_id": {
        "type": "string",
        "description": "UUID of hypothesis to fetch",
        "pattern": "^[0-9a-f-]{36}$"
    },
    "review_type": {
        "type": "string",
        "enum": ["novelty", "correctness", "testability"],
        "description": "Type of reviews to fetch"
    }
}

# ❌ BAD: Vague parameters
{
    "id": {"type": "string"},  # What kind of ID?
    "options": {"type": "object"}  # What options?
}
```

#### 3. Structured Error Returns

Always return errors as structured data so LLM can decide how to proceed:

```python
async def execute(self, parameters: dict) -> dict:
    try:
        result = await self._do_work(parameters)
        return result
    except ValueError as e:
        return {
            "error": f"Invalid parameter: {str(e)}",
            "error_type": "validation_error",
            "can_retry": True  # LLM can try again with better params
        }
    except Exception as e:
        return {
            "error": f"Tool execution failed: {str(e)}",
            "error_type": "execution_error",
            "can_retry": False  # LLM should try different approach
        }
```

#### 4. Performance Limits

```python
@dataclass
class ToolDefinition:
    timeout_seconds: int = 30  # Prevent hanging
    max_result_size: int = 10_000  # Prevent token overflow

async def execute(self, parameters: dict) -> dict:
    result = await self._fetch_data(parameters)

    # Truncate large results
    if len(json.dumps(result)) > self.max_result_size:
        result = self._summarize(result)

    return result
```

### Tool Calling Patterns by Phase

#### Phase 11 (Ranking): Selective Context Loading

**Problem:** Need context for 2 hypotheses, but loading all 50 wastes tokens.

**Solution:** LLM fetches only what it needs.

```baml
function CompareHypothesesWithTools(
    hypothesis_a_id: string,
    hypothesis_b_id: string
) -> ComparisonResult {
    prompt #"
        {{ _.role("system") }}
        You are a hypothesis evaluator with access to tools.

        Available tools:
        - get_hypothesis_details: Fetch hypothesis content and metrics
        - get_hypothesis_reviews: Fetch reviews for a hypothesis

        {{ _.role("user") }}
        Compare hypothesis {{ hypothesis_a_id }} and {{ hypothesis_b_id }}.

        PROCESS:
        1. get_hypothesis_details for both hypotheses
        2. Compare and determine winner
        3. Only if needed: get_hypothesis_reviews for deeper analysis
    "#
}
```

**Token Reduction:** 40-60%

#### Phase 14 (Meta-Review): Aggregate-First Approach

**Problem:** Synthesizing 100+ hypotheses exceeds context limits.

**Solution:** Fetch aggregates first, drill down only if needed.

```baml
function SynthesizeResearchWithTools() -> MetaReview {
    prompt #"
        {{ _.role("system") }}
        You are a research synthesizer with access to aggregation tools.

        {{ _.role("user") }}
        Synthesize findings across all hypotheses and reviews.

        PROCESS:
        1. get_review_statistics to understand overall patterns
        2. get_reviews_by_pattern for most frequent patterns
        3. get_top_hypotheses_summary for winners
        4. Synthesize high-level findings
        5. ONLY if needed for examples: get_hypothesis_details
    "#
}
```

**Token Reduction:** 70-93%

#### Phase 19 (Literature Search): Zero Hallucinated Citations

**Problem:** LLM may generate fake citations.

**Solution:** Tools ensure all citations are verified.

```baml
function GenerateHypothesisFromLiteratureWithTools(
    research_goal: string
) -> HypothesisWithEvidence {
    prompt #"
        {{ _.role("system") }}
        You are a hypothesis generator with literature search tools.

        Available tools:
        - search_semantic_scholar: Search for papers
        - get_paper_details: Get full paper metadata
        - verify_citation: Check if a citation/DOI exists

        {{ _.role("user") }}
        Generate hypothesis for: {{ research_goal }}

        CRITICAL: You MUST use verify_citation for ALL citations
        before finalizing hypothesis. No fake citations allowed!

        PROCESS:
        1. search_semantic_scholar to find relevant papers
        2. get_paper_details for most promising papers
        3. Generate hypothesis based on findings
        4. verify_citation for EVERY citation in your hypothesis
        5. If verification fails, replace with verified citation
    "#
}
```

**Key Benefit:** Zero hallucinated citations via `verify_citation`

#### Phase 21 (Conversational AI): Simplified Architecture

**Problem:** Intent router + handlers + BAML = complex architecture.

**Solution:** LLM + tools = single component.

```python
# OLD APPROACH (50+ lines, 3 components)
class ConversationGraph:
    def _create_graph(self):
        graph.add_node("intent_router", self._route_intent)
        graph.add_node("start_research_handler", self._handle_start_research)
        graph.add_node("generate_handler", self._handle_generate)
        # ... 8 more handlers

# NEW APPROACH (10 lines, 1 component)
class ConversationGraph:
    def _create_tool_enhanced_graph(self):
        # Single node: LLM + tools handles everything!
        graph.add_node("handle_with_tools", self._handle_message_with_tools)
        graph.set_entry_point("handle_with_tools")
        graph.set_finish_point("handle_with_tools")
```

**Code Reduction:** 50%
**Key Benefit:** Natural parameter extraction (LLM understands context vs regex)

### Testing Requirements for Tools

Every tool handler MUST have:

1. **Unit Tests**
   - Success case
   - Error cases (validation, execution)
   - Edge cases (empty data, large data)

2. **Integration Tests**
   - With Context Memory
   - With real BAML functions
   - Multi-tool workflows

3. **Real LLM Tests** (when applicable)
   - Token reduction verification
   - Tool selection accuracy
   - Multi-turn tool workflows

Example:
```python
@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_tool_calling_token_reduction():
    """Verify tool calling reduces token usage."""
    # Baseline: Load all context
    response_baseline = await argo_provider.generate(
        messages=[{"role": "user", "content": all_context}]
    )
    baseline_tokens = response_baseline.usage.prompt_tokens

    # Optimized: Use tools
    response_tools = await argo_provider.execute_tool_call_workflow(
        messages=[{"role": "user", "content": query}],
        tools=["get_hypothesis_details"]
    )
    tools_tokens = response_tools.usage.prompt_tokens

    # Assert reduction
    reduction = (baseline_tokens - tools_tokens) / baseline_tokens
    assert reduction >= 0.30  # At least 30% reduction
```

### Common Pitfalls

#### Pitfall 1: Tool Results Too Verbose

❌ **Problem:**
```python
return {
    "hypothesis": full_hypothesis_object,  # 2000 tokens
    "reviews": all_reviews,  # 5000 tokens
    "debates": all_debates  # 8000 tokens
}
```

✅ **Solution:**
```python
return {
    "hypothesis_summary": hypothesis.content[:500],  # Truncated
    "review_count": len(reviews),
    "avg_score": sum(r.score for r in reviews) / len(reviews),
    "top_3_reviews": reviews[:3]  # Only top items
}
```

#### Pitfall 2: Not Guiding LLM to Use Tools Efficiently

❌ **Problem:** LLM fetches all data anyway.

✅ **Solution:** Add explicit guidance in prompt:
```baml
prompt #"
    IMPORTANT: Fetch only the minimum data needed.
    - Start with summary tools (get_review_statistics)
    - Only use detail tools (get_hypothesis_details) if you need specific content
    - Prefer aggregate data over individual records
"#
```

#### Pitfall 3: Ambiguous Tool Descriptions

❌ **Problem:**
```python
description="Get hypothesis"  # Too vague
```

✅ **Solution:**
```python
description="""
Fetch full hypothesis details including content, Elo rating, and match history.

Use this tool when you need to:
- Compare two hypotheses
- Analyze hypothesis content
- Check Elo ratings

Do NOT use this tool for:
- Fetching reviews (use get_hypothesis_reviews)
- Finding similar hypotheses (use get_similar_hypotheses)
"""
```

### Quick Reference

See `docs/tool-development-guide.md` for comprehensive tool development documentation.

### Implementation Phases (1-22)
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

Generated at: Thu Oct 23 09:22:18 CDT 2025
Task: Phase 11: Create src/tools/evolution/ directory
Selected specifications:        9 of       39 total

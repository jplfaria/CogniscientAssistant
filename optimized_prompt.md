# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 11: Create src/tools/ranking/ directory

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Create src/tools/ranking/ directory
- [ ] Implement get_hypothesis_details tool
- [ ] Implement get_hypothesis_reviews tool
- [ ] Implement get_similar_hypotheses tool
- [ ] Implement get_match_history tool
- [ ] Implement update_elo_rating tool
- [ ] Implement record_match_result tool
- [ ] Write tests for ranking tools
- [ ] Create src/tools/evolution/ directory
- [ ] Implement get_hypothesis_weaknesses tool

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

### 009 ranking agent

# Ranking Agent Specification

**Type**: Agent  
**Interactions**: Supervisor Agent, Context Memory, Proximity Agent  
**Prerequisites**: 
- Read: 007-generation-agent.md
- Read: 008-reflection-agent.md  
- Read: 011-proximity-agent.md (when available)
- Understand: Elo rating system concepts

## Overview

The Ranking Agent evaluates and prioritizes hypotheses through a tournament-based comparison system. It maintains Elo ratings for all hypotheses and conducts pairwise comparisons to determine relative scientific merit based on novelty, correctness, and testability.

## Core Behaviors

### Tournament Management
- Maintains an Elo-based rating system for all hypotheses
- Organizes pairwise hypothesis comparisons
- Prioritizes matches between similar hypotheses using proximity data
- Updates ratings based on comparison outcomes

### Scientific Debate Simulation
- Conducts multi-turn scientific debates for top-ranked hypotheses
- Performs single-turn comparisons for lower-ranked hypotheses
- Evaluates debates based on scientific merit criteria
- Generates structured debate outcomes with rationale

### Rating Maintenance
- Assigns initial Elo rating of 1200 to new hypotheses
- Updates ratings after each comparison using standard Elo formulas
- Maintains win/loss records for each hypothesis
- Tracks tournament participation history

## Inputs

### From Supervisor Agent
```
Input Structure:
  - task_type: "evaluate_hypotheses"
  - hypotheses_to_rank: List[hypothesis_id]
  - tournament_config:
    - max_comparisons: integer (resource limit)
    - debate_depth: "multi_turn" | "single_turn"
    - priority_threshold: float (Elo rating for multi-turn debates)
  - context_requirements:
    - include_proximity: boolean
    - include_reviews: boolean
```

### From Context Memory
```
Retrieved Data:
  - hypothesis_pool:
    - hypothesis_id: string
    - current_elo: float
    - win_count: integer
    - loss_count: integer
    - last_evaluated: timestamp
    - content: hypothesis details
  - tournament_state:
    - active_matches: List[match_id]
    - completed_matches: List[match_result]
```

### From Proximity Agent
```
Similarity Data:
  - similarity_graph:
    - hypothesis_pairs: List[{h1_id, h2_id, similarity_score}]
  - clusters:
    - cluster_id: string
    - member_hypotheses: List[hypothesis_id]
```

## Outputs

### Tournament Results
```
Output Structure:
  - updated_ratings:
    - hypothesis_id: string
    - new_elo: float
    - previous_elo: float
    - matches_played: integer
  - match_results:
    - match_id: string
    - hypothesis_1: hypothesis_id
    - hypothesis_2: hypothesis_id
    - winner: hypothesis_id
    - debate_summary: string
    - decision_rationale: string
```

### Ranking Report
```
Ranking Structure:
  - ranked_hypotheses: List[
      - rank: integer
      - hypothesis_id: string
      - elo_rating: float
      - win_rate: float
      - key_strengths: List[string]
    ]
  - tournament_metadata:
    - total_matches: integer
    - convergence_metric: float
    - computation_time: duration
```

## Behavioral Contracts

### Tournament Execution
- MUST compare each hypothesis at least once when resources allow
- MUST use proximity data to prioritize similar hypothesis comparisons
- MUST apply multi-turn debates only for hypotheses above priority_threshold
- MUST update Elo ratings immediately after each match
- MUST NOT compare a hypothesis against itself

### Scientific Evaluation
- MUST evaluate based on novelty, correctness, and testability
- MUST generate debate content that reflects scientific discourse
- MUST provide clear rationale for each comparison outcome
- SHOULD mitigate ordering bias through structured debate format
- SHOULD ensure consistent evaluation criteria across all matches

### Rating System
- MUST initialize new hypotheses with Elo rating of 1200
- MUST use standard Elo K-factor (typically 32) for rating updates
- MUST maintain monotonic consistency in rankings
- MUST preserve rating history for audit purposes

## Interaction Protocols

### With Supervisor Agent
```
1. Receive evaluation task with hypothesis list
2. Acknowledge task and estimate completion time
3. Report progress at 25%, 50%, 75% completion
4. Submit final rankings with full tournament results
5. Update task status to "completed"
```

### With Context Memory
```
1. Query current hypothesis pool and ratings
2. Lock hypotheses being evaluated
3. Write match results after each comparison
4. Update Elo ratings atomically
5. Release locks after evaluation
```

### With Proximity Agent
```
1. Request similarity graph for hypothesis set
2. Use similarity scores to create match priority queue
3. Prefer matches between hypotheses with similarity > 0.7
4. Fall back to random matching if no similar pairs available
```

## Examples

### Example 1: Multi-turn Scientific Debate
```
Input:
  - Hypothesis A: "CRISPR-edited T cells targeting CD19/CD22 dual antigens"
  - Hypothesis B: "CAR-T cells with synthetic Notch receptors for tumor specificity"
  - Current Elo: A=1450, B=1425
  - Debate type: multi_turn

Process:
  Round 1: Opening statements highlighting key innovations
  Round 2: Cross-examination of feasibility and safety
  Round 3: Evidence presentation from literature
  Round 4: Final arguments on clinical impact

Output:
  - Winner: Hypothesis A
  - New Elo: A=1466, B=1409
  - Rationale: "Superior safety profile and established clinical precedent"
```

### Example 2: Tournament Organization
```
Input:
  - 10 new hypotheses for liver fibrosis treatment
  - Max comparisons: 20
  - Priority threshold: 1300

Process:
  1. Query proximity agent for similarity clusters
  2. Create priority queue: similar pairs > high-rated > new
  3. Conduct 15 single-turn comparisons
  4. Conduct 5 multi-turn debates for top hypotheses
  5. Update all Elo ratings

Output:
  - Top 3 hypotheses with Elo > 1250
  - Complete ranking of all 10 hypotheses
  - Tournament efficiency: 0.85 (information gain per match)
```

### Example 3: Bias Mitigation
```
Scenario: Comparing two antimicrobial resistance hypotheses

Approach:
  - Hypothesis order randomized in debate
  - Evaluation criteria explicitly stated upfront
  - Both hypotheses argue from strengths first
  - Symmetric rebuttal opportunities
  - Decision based on predefined rubric
```

## Performance Characteristics

### Computational Efficiency
- Single-turn comparison: ~30 seconds
- Multi-turn debate: ~2-3 minutes  
- Full tournament (100 hypotheses): ~20-30 minutes
- Scales as O(n log n) with hypothesis count

### Quality Metrics
- Ranking stability: >0.9 correlation after 3n comparisons
- Inter-rater agreement: >0.85 with human expert rankings
- Bias detection: <0.1 correlation with hypothesis order
- Convergence rate: Elo ratings stabilize within 5 rounds

### Resource Usage
- LLM calls: 2-8 per comparison depending on debate depth
- Memory: O(n²) for similarity matrix, O(n) for ratings
- Concurrent matches: Up to 10 parallel evaluations
- State persistence: After every 5 matches

## Convergence and Termination Conditions

### Tournament Convergence Criteria

```yaml
convergence_detection:
  elo_stability:
    metric: "Standard deviation of top 20% Elo ratings"
    threshold: "< 50 points"
    duration: "Stable for 5 consecutive iterations"
    
  ranking_stability:
    metric: "Rank correlation between iterations"
    threshold: "> 0.95 Spearman correlation"
    duration: "3 consecutive iterations"
    
  match_saturation:
    metric: "New information per match"
    threshold: "< 0.1 bits information gain"
    duration: "10 consecutive matches"
```

### Termination Triggers

```yaml
tournament_termination:
  mandatory_termination:
    - "Maximum iteration limit reached"
    - "Resource budget exhausted"
    - "User-requested stop"
    
  quality_based_termination:
    - "Top 10 hypotheses Elo > 1600"
    - "Clear separation between tiers (gap > 200 points)"
    - "Convergence criteria met"
    
  efficiency_based_termination:
    - "Diminishing returns detected"
    - "All high-value matches completed"
    - "Proximity clusters fully evaluated"
```

### Incomplete Tournament Handling

```yaml
partial_completion:
  minimum_coverage:
    - "Each hypothesis compared at least 3 times"
    - "Top 30% compared at least 10 times"
    - "All proximity pairs evaluated"
    
  graceful_termination:
    - "Complete current match round"
    - "Finalize Elo updates"
    - "Mark confidence levels on rankings"
    - "Document coverage gaps"
```

## Conflict Resolution Protocols

### Concurrent Match Conflicts

```yaml
match_scheduling_conflicts:
  hypothesis_locking:
    - "Exclusive lock during comparison"
    - "Maximum lock duration: 5 minutes"
    - "Automatic release on timeout"
    
  elo_update_synchronization:
    - "Queue Elo updates sequentially"
    - "Batch updates every 30 seconds"
    - "Maintain update order consistency"
    
  parallel_tournament_handling:
    - "Separate Elo pools per tournament"
    - "Merge strategies for combined rankings"
    - "Conflict resolution via weighted average"
```

### Rating Consistency

```yaml
rating_integrity:
  update_atomicity:
    - "Both hypotheses updated together"
    - "Rollback on partial failure"
    - "Version tracking for updates"

  conflict_detection:
    - "Check for concurrent modifications"
    - "Alert on rating anomalies"
    - "Audit trail for all changes"
```

## Tool Calling Enhancement (Phase 11)

### Why Tool Calling for Ranking?

The Ranking Agent's tournament system involves:
1. **Context-heavy comparisons** - Each debate needs full hypothesis details, reviews, and similarity data
2. **Selective data retrieval** - LLM should only load what's needed for each specific comparison
3. **Dynamic match prioritization** - System should adapt based on proximity and rating data
4. **Iterative refinement** - Debates may need additional context mid-comparison

**Problem with BAML-only approach:**
```python
# Every comparison loads ALL context upfront
async def compare_hypotheses_baml_only(h1_id: str, h2_id: str):
    # MUST load everything - can't selectively fetch
    h1 = await context.get_hypothesis(h1_id)
    h1_reviews = await context.get_reviews(h1_id)  # Might not need
    h1_neighbors = await proximity.get_neighbors(h1_id)  # Might not need
    h2 = await context.get_hypothesis(h2_id)
    h2_reviews = await context.get_reviews(h2_id)  # Might not need
    h2_neighbors = await proximity.get_neighbors(h2_id)  # Might not need

    # Pass everything to LLM - wastes tokens on unused context
    result = await b.CompareHypotheses(h1, h1_reviews, h1_neighbors, h2, ...)
```

**Token waste:** 40-60% of loaded context unused in typical comparisons.

**With tool calling:**
```python
# LLM decides what context it needs during comparison
result = await b.CompareHypothesesWithTools(
    hypothesis_1_id=h1_id,
    hypothesis_2_id=h2_id,
    debate_depth="multi_turn"
)
# LLM calls tools only for context it actually needs:
# - get_hypothesis_details(h1_id) - always needed
# - get_hypothesis_details(h2_id) - always needed
# - get_hypothesis_reviews(h1_id) - only if controversy detected
# - get_similar_hypotheses(h1_id) - only if precedent needed
```

**Benefits:**
- **40-60% token reduction** - Load only required context
- **Adaptive depth** - LLM can deep-dive into specific aspects
- **Iterative reasoning** - Can request more data mid-debate
- **Context-aware** - Different comparisons need different data

### Tool Definitions

```python
tool get_hypothesis_details(
    hypothesis_id: string,
    include_embedding: bool = False
) -> Hypothesis {
    description: "Fetch full hypothesis details including content, Elo rating, and match history"
}

tool get_hypothesis_reviews(
    hypothesis_id: string,
    review_type: string? = None  # "novelty", "correctness", "testability", or None for all
) -> Review[] {
    description: "Fetch reviews for a hypothesis, optionally filtered by review type"
}

tool get_similar_hypotheses(
    hypothesis_id: string,
    min_similarity: float = 0.7,
    limit: int = 5
) -> Hypothesis[] {
    description: "Fetch hypotheses similar to given hypothesis using proximity graph"
}

tool get_match_history(
    hypothesis_id: string,
    limit: int = 10
) -> TournamentMatch[] {
    description: "Fetch recent tournament matches for a hypothesis to understand performance trends"
}

tool get_cluster_context(
    hypothesis_id: string
) -> ClusterInfo {
    description: "Get cluster membership and cluster statistics for context"
}

tool update_elo_rating(
    winner_id: string,
    loser_id: string,
    k_factor: int = 32
) -> EloUpdate {
    description: "Calculate and apply Elo rating updates for match result"
}

tool record_match_result(
    hypothesis_1_id: string,
    hypothesis_2_id: string,
    winner_id: string,
    debate_summary: string,
    rationale: string
) -> string {  # Returns match_id
    description: "Record tournament match result with debate details"
}
```

### Enhanced BAML Functions

#### Multi-Turn Debate with Tool Calling

```baml
function CompareHypothesesWithTools(
    hypothesis_1_id: string,
    hypothesis_2_id: string,
    debate_depth: DebateDepth
) -> ComparisonResult {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a scientific debate moderator conducting a tournament comparison.

        Available tools:
        - get_hypothesis_details: Fetch hypothesis content and metadata
        - get_hypothesis_reviews: Fetch existing reviews (novelty, correctness, testability)
        - get_similar_hypotheses: Find similar hypotheses for precedent/context
        - get_match_history: Check how hypothesis performed in past matches
        - get_cluster_context: Understand hypothesis's cluster membership

        Evaluation criteria (equal weight):
        - Novelty: Originality and innovation
        - Correctness: Scientific validity and feasibility
        - Testability: Experimental validation potential

        {{ _.role("user") }}
        Compare hypotheses and determine winner:
        - Hypothesis 1 ID: {{ hypothesis_1_id }}
        - Hypothesis 2 ID: {{ hypothesis_2_id }}
        - Debate depth: {{ debate_depth }}

        PROCESS:
        1. Fetch both hypothesis details
        2. For multi_turn debates:
           - Conduct structured 4-round debate
           - Fetch reviews/context as needed during debate
           - Check similar hypotheses if precedent needed
        3. For single_turn debates:
           - Quick head-to-head comparison
           - Fetch reviews only if evaluation is unclear
        4. Determine winner based on evaluation criteria
        5. Provide clear rationale

        OUTPUT FORMAT:
        - winner_id: The winning hypothesis ID
        - rationale: Clear explanation of decision
        - novelty_comparison: Which scored higher and why
        - correctness_comparison: Which scored higher and why
        - testability_comparison: Which scored higher and why
        - confidence: HIGH/MEDIUM/LOW
    "#
}
```

#### Match Prioritization with Tool Calling

```baml
function PrioritizeMatchesWithTools(
    hypothesis_pool: string[],  # List of hypothesis IDs
    max_comparisons: int,
    priority_threshold: float = 1300.0
) -> MatchSchedule {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a tournament scheduler optimizing match selection for maximum information gain.

        Available tools:
        - get_hypothesis_details: Check Elo ratings and match counts
        - get_similar_hypotheses: Find similarity relationships
        - get_cluster_context: Understand cluster structure
        - get_match_history: Check if hypotheses already competed

        Prioritization strategy:
        1. Similar hypotheses (similarity > 0.7) - highest information gain
        2. High-rated vs high-rated (both > priority_threshold) - multi-turn debates
        3. New hypotheses (< 3 matches) - establish baselines
        4. Cluster leaders vs cluster leaders - identify best clusters

        {{ _.role("user") }}
        Create match schedule for tournament:
        - Available hypotheses: {{ hypothesis_pool | length }} hypotheses
        - Max comparisons: {{ max_comparisons }}
        - Priority threshold for multi-turn: {{ priority_threshold }}

        PROCESS:
        1. Fetch details for all hypotheses (Elo, match count)
        2. Identify similarity clusters
        3. Create priority queue based on strategy
        4. Ensure minimum coverage (each hypothesis matched 3+ times)
        5. Balance between exploration and exploitation

        OUTPUT FORMAT:
        - matches: List of (h1_id, h2_id, debate_depth)
        - expected_info_gain: Estimated information per match
        - coverage_gaps: Hypotheses with insufficient matches
    "#
}
```

### Tool Handler Implementations

#### Context Retrieval Handlers

```python
class GetHypothesisDetailsTool(ToolHandler):
    """Fetch hypothesis details for comparison."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Fetch hypothesis details."""
        hypothesis_id = parameters["hypothesis_id"]
        include_embedding = parameters.get("include_embedding", False)

        try:
            hypothesis = await self.context.get_hypothesis(hypothesis_id)

            result = {
                "hypothesis_id": hypothesis.id,
                "content": hypothesis.content,
                "domain": hypothesis.domain,
                "elo_rating": hypothesis.elo_rating,
                "win_count": hypothesis.win_count,
                "loss_count": hypothesis.loss_count,
                "match_count": hypothesis.win_count + hypothesis.loss_count,
                "created_at": hypothesis.created_at.isoformat()
            }

            if include_embedding:
                result["embedding"] = hypothesis.embedding

            return result

        except Exception as e:
            return {
                "error": f"Failed to fetch hypothesis: {str(e)}",
                "hypothesis_id": hypothesis_id
            }


class GetHypothesisReviewsTool(ToolHandler):
    """Fetch reviews for hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Fetch reviews, optionally filtered by type."""
        hypothesis_id = parameters["hypothesis_id"]
        review_type = parameters.get("review_type")

        try:
            reviews = await self.context.get_reviews(hypothesis_id)

            # Filter by type if specified
            if review_type:
                reviews = [r for r in reviews if r.review_type == review_type]

            return [
                {
                    "review_id": r.id,
                    "review_type": r.review_type,
                    "score": r.score,
                    "critique": r.critique,
                    "strengths": r.strengths,
                    "weaknesses": r.weaknesses
                }
                for r in reviews
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch reviews: {str(e)}",
                "hypothesis_id": hypothesis_id
            }


class GetSimilarHypothesesTool(ToolHandler):
    """Fetch similar hypotheses using proximity graph."""

    def __init__(self, proximity_agent: ProximityAgent):
        self.proximity = proximity_agent

    async def execute(self, parameters: dict) -> List[dict]:
        """Find similar hypotheses."""
        hypothesis_id = parameters["hypothesis_id"]
        min_similarity = parameters.get("min_similarity", 0.7)
        limit = parameters.get("limit", 5)

        try:
            neighbors = await self.proximity.get_neighbors(
                hypothesis_id=hypothesis_id,
                min_similarity=min_similarity,
                limit=limit
            )

            return [
                {
                    "hypothesis_id": n.hypothesis_id,
                    "similarity_score": n.similarity,
                    "content_preview": n.content[:200]  # First 200 chars
                }
                for n in neighbors
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch similar hypotheses: {str(e)}",
                "hypothesis_id": hypothesis_id
            }


class GetMatchHistoryTool(ToolHandler):
    """Fetch tournament match history."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Fetch recent matches."""
        hypothesis_id = parameters["hypothesis_id"]
        limit = parameters.get("limit", 10)

        try:
            matches = await self.context.get_match_history(
                hypothesis_id=hypothesis_id,
                limit=limit
            )

            return [
                {
                    "match_id": m.id,
                    "opponent_id": m.opponent_id,
                    "result": "WIN" if m.winner_id == hypothesis_id else "LOSS",
                    "elo_before": m.elo_before,
                    "elo_after": m.elo_after,
                    "date": m.created_at.isoformat()
                }
                for m in matches
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch match history: {str(e)}",
                "hypothesis_id": hypothesis_id
            }
```

#### Tournament Action Handlers

```python
class UpdateEloRatingTool(ToolHandler):
    """Calculate and update Elo ratings."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Update Elo ratings for winner and loser."""
        winner_id = parameters["winner_id"]
        loser_id = parameters["loser_id"]
        k_factor = parameters.get("k_factor", 32)

        try:
            # Get current ratings
            winner = await self.context.get_hypothesis(winner_id)
            loser = await self.context.get_hypothesis(loser_id)

            # Calculate expected scores
            expected_winner = 1 / (1 + 10 ** ((loser.elo_rating - winner.elo_rating) / 400))
            expected_loser = 1 - expected_winner

            # Calculate new ratings
            new_winner_elo = winner.elo_rating + k_factor * (1 - expected_winner)
            new_loser_elo = loser.elo_rating + k_factor * (0 - expected_loser)

            # Update in context memory
            await self.context.update_elo_rating(winner_id, new_winner_elo)
            await self.context.update_elo_rating(loser_id, new_loser_elo)

            return {
                "winner": {
                    "hypothesis_id": winner_id,
                    "old_elo": winner.elo_rating,
                    "new_elo": new_winner_elo,
                    "change": new_winner_elo - winner.elo_rating
                },
                "loser": {
                    "hypothesis_id": loser_id,
                    "old_elo": loser.elo_rating,
                    "new_elo": new_loser_elo,
                    "change": new_loser_elo - loser.elo_rating
                }
            }

        except Exception as e:
            return {
                "error": f"Failed to update Elo ratings: {str(e)}",
                "winner_id": winner_id,
                "loser_id": loser_id
            }


class RecordMatchResultTool(ToolHandler):
    """Record tournament match result."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Save match result to context memory."""
        hypothesis_1_id = parameters["hypothesis_1_id"]
        hypothesis_2_id = parameters["hypothesis_2_id"]
        winner_id = parameters["winner_id"]
        debate_summary = parameters["debate_summary"]
        rationale = parameters["rationale"]

        try:
            match_result = TournamentMatch(
                hypothesis_1_id=hypothesis_1_id,
                hypothesis_2_id=hypothesis_2_id,
                winner_id=winner_id,
                debate_summary=debate_summary,
                rationale=rationale
            )

            match_id = await self.context.save_match_result(match_result)

            return {
                "match_id": match_id,
                "status": "recorded",
                "timestamp": match_result.created_at.isoformat()
            }

        except Exception as e:
            return {
                "error": f"Failed to record match: {str(e)}",
                "hypotheses": [hypothesis_1_id, hypothesis_2_id]
            }
```

### Integration with RankingAgent

```python
class RankingAgent:
    """Tournament-based hypothesis ranking with tool calling."""

    def __init__(
        self,
        context_memory: ContextMemory,
        proximity_agent: ProximityAgent,
        tool_registry: ToolRegistry
    ):
        self.context = context_memory
        self.proximity = proximity_agent
        self.tool_registry = tool_registry
        self._register_tools()

    def _register_tools(self):
        """Register ranking-specific tools."""
        self.tool_registry.register(
            "get_hypothesis_details",
            GetHypothesisDetailsTool(self.context)
        )
        self.tool_registry.register(
            "get_hypothesis_reviews",
            GetHypothesisReviewsTool(self.context)
        )
        self.tool_registry.register(
            "get_similar_hypotheses",
            GetSimilarHypothesesTool(self.proximity)
        )
        self.tool_registry.register(
            "get_match_history",
            GetMatchHistoryTool(self.context)
        )
        self.tool_registry.register(
            "update_elo_rating",
            UpdateEloRatingTool(self.context)
        )
        self.tool_registry.register(
            "record_match_result",
            RecordMatchResultTool(self.context)
        )

    async def compare_hypotheses(
        self,
        h1_id: str,
        h2_id: str,
        debate_depth: DebateDepth
    ) -> ComparisonResult:
        """Compare two hypotheses using tool-enhanced debate."""
        from baml_client import b

        # LLM handles comparison with selective context fetching
        result = await b.CompareHypothesesWithTools(
            hypothesis_1_id=h1_id,
            hypothesis_2_id=h2_id,
            debate_depth=debate_depth
        )

        return result

    async def run_tournament(
        self,
        hypothesis_ids: List[str],
        max_comparisons: int,
        priority_threshold: float = 1300.0
    ) -> TournamentResults:
        """Run tournament with tool-optimized match selection."""
        from baml_client import b

        # LLM creates optimal match schedule
        schedule = await b.PrioritizeMatchesWithTools(
            hypothesis_pool=hypothesis_ids,
            max_comparisons=max_comparisons,
            priority_threshold=priority_threshold
        )

        # Execute matches
        results = []
        for match in schedule.matches:
            comparison = await self.compare_hypotheses(
                h1_id=match.hypothesis_1_id,
                h2_id=match.hypothesis_2_id,
                debate_depth=match.debate_depth
            )
            results.append(comparison)

        # Return final rankings
        return await self._compile_tournament_results(results)
```

### Example Comparison Flow

#### Efficient Multi-Turn Debate

```
User requests: Compare hypothesis_A vs hypothesis_B (multi-turn)

LLM reasoning (via tool calls):
1. [Calls get_hypothesis_details(hypothesis_A)]
   -> Gets: content, Elo=1450, 12 wins, 8 losses

2. [Calls get_hypothesis_details(hypothesis_B)]
   -> Gets: content, Elo=1425, 10 wins, 7 losses

3. [Starts multi-turn debate - Round 1: Opening statements]
   -> Both hypotheses seem strong on novelty

4. [Calls get_hypothesis_reviews(hypothesis_A, "novelty")]
   -> Gets: Novelty score 0.85, praised for "innovative approach"

5. [Calls get_hypothesis_reviews(hypothesis_B, "novelty")]
   -> Gets: Novelty score 0.78, "builds on existing work"
   -> Decision: hypothesis_A wins on novelty

6. [Round 2: Correctness evaluation]
   -> hypothesis_B claims strong clinical precedent

7. [Calls get_similar_hypotheses(hypothesis_B)]
   -> Gets: 3 similar hypotheses with successful validation
   -> Decision: hypothesis_B wins on correctness

8. [Round 3: Testability - appears tied]

9. [Calls get_match_history(hypothesis_A)]
   -> Gets: Won 8/10 recent matches on testability
   -> Decision: hypothesis_A slightly ahead on testability

10. [Final decision: hypothesis_A wins 2-1]
    [Calls update_elo_rating(hypothesis_A, hypothesis_B)]
    [Calls record_match_result(...)]

Token savings: ~55%
- Only fetched novelty reviews (not correctness/testability)
- Only checked similar hypotheses for hypothesis_B (not A)
- Only checked match history for hypothesis_A (not B)
```

### Testing Strategy

#### Unit Tests

```python
# tests/unit/test_ranking_agent_tools.py

@pytest.mark.asyncio
async def test_get_hypothesis_details_tool():
    """Test hypothesis details retrieval."""
    context = MockContextMemory()
    tool = GetHypothesisDetailsTool(context)

    result = await tool.execute({
        "hypothesis_id": "hyp_123",
        "include_embedding": False
    })

    assert result["hypothesis_id"] == "hyp_123"
    assert "elo_rating" in result
    assert "embedding" not in result

@pytest.mark.asyncio
async def test_update_elo_rating_tool():
    """Test Elo rating calculation."""
    context = MockContextMemory()
    tool = UpdateEloRatingTool(context)

    # Setup: Winner=1400, Loser=1400 (equal ratings)
    result = await tool.execute({
        "winner_id": "hyp_winner",
        "loser_id": "hyp_loser",
        "k_factor": 32
    })

    # Winner gains ~16 points, loser loses ~16
    assert result["winner"]["new_elo"] > 1400
    assert result["loser"]["new_elo"] < 1400
    assert abs(result["winner"]["change"] + result["loser"]["change"]) < 0.01
```

#### Integration Tests

```python
# tests/integration/test_phase11_ranking_real.py

@pytest.mark.real_llm
async def test_ranking_comparison_with_tools():
    """Test tool-enhanced hypothesis comparison."""
    ranking_agent = RankingAgent(context, proximity, tool_registry)

    # Real LLM comparison with tools
    result = await ranking_agent.compare_hypotheses(
        h1_id="hyp_cancer_A",
        h2_id="hyp_cancer_B",
        debate_depth=DebateDepth.MULTI_TURN
    )

    # Verify LLM made sensible decision
    assert result.winner_id in ["hyp_cancer_A", "hyp_cancer_B"]
    assert result.confidence in [Confidence.HIGH, Confidence.MEDIUM, Confidence.LOW]
    assert len(result.rationale) > 100  # Substantive explanation

    # Verify tool usage
    assert result.tool_calls_made > 2  # At least fetched both hypotheses
    assert "get_hypothesis_details" in result.tools_used

@pytest.mark.real_llm
async def test_tournament_prioritization_with_tools():
    """Test tool-enhanced match scheduling."""
    ranking_agent = RankingAgent(context, proximity, tool_registry)

    # Create match schedule
    schedule = await ranking_agent._prioritize_matches_with_tools(
        hypothesis_pool=["hyp_1", "hyp_2", "hyp_3", "hyp_4", "hyp_5"],
        max_comparisons=10
    )

    # Verify intelligent prioritization
    assert len(schedule.matches) <= 10
    assert schedule.expected_info_gain > 0.5  # Reasonable efficiency

    # Check that similar hypotheses prioritized
    similar_pairs = [m for m in schedule.matches if m.similarity > 0.7]
    assert len(similar_pairs) > 0  # Should prioritize similar pairs
```

### Performance Metrics

#### Token Reduction

```
Without tools (BAML-only):
- Average tokens per comparison: 3,500
- Context loaded: Full hypothesis + all reviews + all neighbors
- Usage: 40-60% context unused

With tools:
- Average tokens per comparison: 1,800 (-48%)
- Context loaded: Only what LLM requests
- Usage: 90%+ context utilized
```

#### Quality Metrics

```
Success criteria:
- Ranking correlation with BAML-only: >0.95 (same quality)
- Tool call efficiency: <10 tool calls per comparison
- Debate coherence: Human evaluators rate >4/5
- Elo convergence: Same rate as BAML-only
```

### Migration Plan

#### Week 1-2: Tool Infrastructure
- Implement all 7 tool handlers
- Register tools in RankingAgent
- Write unit tests for each tool
- Validate tool execution independently

#### Week 3-4: BAML Integration
- Implement CompareHypothesesWithTools BAML function
- Implement PrioritizeMatchesWithTools BAML function
- Test with mocked tools
- Verify prompt engineering for tool selection

#### Week 5-6: Integration & Testing
- Real LLM testing with o3-mini (cost-effective)
- Compare rankings with BAML-only baseline
- Measure token reduction
- Tune tool selection prompts

#### Week 7-8: Production Deployment
- Deploy tool-enhanced ranking
- Run A/B test: 50% BAML-only, 50% tools
- Monitor quality metrics
- Full migration if metrics satisfied

### Success Metrics

```yaml
phase_11_success_criteria:
  token_efficiency:
    target: "40-60% reduction in tokens per comparison"
    measurement: "Average tokens per CompareHypothesesWithTools call"

  quality_preservation:
    target: ">0.95 correlation with BAML-only rankings"
    measurement: "Spearman correlation of final Elo rankings"

  tool_usage:
    target: "Intelligent, context-aware tool selection"
    measurement: "Tools called only when needed, not exhaustively"

  convergence:
    target: "Same or better convergence rate"
    measurement: "Iterations to stable rankings"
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

### 029 scientific literature search

# Specification 029: Scientific Literature Search Integration

**Status:** Draft
**Version:** 1.0
**Last Updated:** 2025-10-21
**Dependencies:** 009-generation-agent.md, 007-baml-infrastructure.md

## Overview

This specification defines integration of scientific literature search capabilities to ground hypothesis generation in existing research. The system uses a hybrid approach combining Semantic Scholar API (fast, free, breadth) with optional paper-qa integration (slow, expensive, depth) for verification.

## Motivation

**Current Limitation:** GenerationAgent creates hypotheses without grounding in actual scientific literature. This leads to:
- Lack of real citations in generated hypotheses
- No validation against existing research
- Missed opportunities to build on recent findings
- Difficulty verifying novelty claims

**Solution:** Integrate literature search directly into hypothesis generation workflow to:
- Ground hypotheses in real scientific papers
- Provide verifiable citations
- Detect overlaps with existing work
- Identify research gaps in literature

## Architecture

### Two-Tier Search System

**Tier 1: Semantic Scholar (Fast, Breadth)**
- **What:** Free API searching 200M+ papers by keyword
- **Returns:** Paper metadata (title, abstract, authors, citations, URLs)
- **Use case:** Fast literature survey, find recent research trends
- **Speed:** ~200-500ms per query
- **Cost:** FREE (5,000 requests per 5 minutes)

**Tier 2: paper-qa (Slow, Depth)**
- **What:** RAG (Retrieval-Augmented Generation) for deep Q&A from PDFs
- **Process:** Downloads PDFs → Chunks → Embeddings → Vector DB → Evidence extraction
- **Use case:** Answer specific questions with exact quotes and citations
- **Speed:** ~10-30 seconds per query (depending on paper count)
- **Cost:** FREE (uses Argo models, not OpenAI)

**Key Difference:**
- **Semantic Scholar:** Searches paper abstracts (surface-level)
- **paper-qa:** Searches full paper text (deep analysis)

**When to use each:**
- **Semantic Scholar ONLY:** Hypothesis generation (abstracts sufficient)
- **paper-qa ONLY:** Deep verification, answering user questions ("Why?")
- **BOTH:** Semantic Scholar finds papers → paper-qa downloads and analyzes them

**Example workflow:**
```python
# Step 1: Semantic Scholar - Find relevant papers (fast)
papers = await semantic_scholar.search("liver fibrosis treatments", limit=50)

# Step 2: Generate hypotheses from abstracts (fast)
hypotheses = await generate_hypotheses_from_papers(papers)

# Step 3: paper-qa - Deep verification of top hypotheses (slow, optional)
for hyp in top_hypotheses[:5]:
    # Download PDFs for papers cited in hypothesis
    pdf_papers = await download_pdfs([p for p in papers if p.id in hyp.citations])

    # Use paper-qa for deep Q&A
    docs = Docs()
    docs.add(pdf_papers)

    evidence = await docs.aquery(
        f"What evidence supports: {hyp.claim}?"
    )
    # Returns: Exact quotes with page numbers, zero hallucination
```

**Architecture:**
```
┌─────────────────────────────────────────────────────┐
│           Hypothesis Generation Request             │
└────────────────────┬────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Tier 1: Semantic     │
         │  Scholar Search       │
         │  (Fast, Breadth)      │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Extract Key Concepts │
         │  from Abstracts       │
         │  (BAML Function)      │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Generate Hypothesis  │
         │  with Citations       │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Tier 2: paper-qa     │
         │  Deep Verification    │
         │  (Slow, Depth)        │
         │  [Optional, top 5-10] │
         └───────────────────────┘
```

### Phase 1: Semantic Scholar Integration (Required)

**Purpose:** Fast, broad literature search for hypothesis generation

**API Endpoint:** `https://api.semanticscholar.org/graph/v1/paper/search`

**Rate Limits:** 5,000 requests per 5 minutes (free tier)

**Search Flow:**
1. Extract search keywords from research goal
2. Query Semantic Scholar with relevance ranking
3. Retrieve top 20-50 papers with abstracts
4. Extract key concepts and findings via BAML
5. Use findings to inform hypothesis generation
6. Include paper citations in hypothesis

### Phase 2: paper-qa Integration (Optional)

**Purpose:** Deep verification for top-ranked hypotheses

**Cost:** $1-3 per query (LLM costs for evidence extraction)

**When to Use:**
- After initial ranking identifies top 10 hypotheses
- For final verification before presenting to user
- When user explicitly requests deep literature review
- For meta-review synthesis phase

**Verification Flow:**
1. For each top hypothesis, construct verification query
2. paper-qa searches relevant papers in domain collection
3. Extract evidence supporting/refuting hypothesis
4. Generate evidence summary with exact quotes
5. Update hypothesis with verification status

## Component Details

### 1. Literature Search Client

**File:** `src/literature/search_client.py`

```python
from dataclasses import dataclass
from typing import List, Optional
import httpx


@dataclass
class Paper:
    """Scientific paper metadata."""
    paper_id: str
    title: str
    authors: List[str]
    year: int
    abstract: str
    citation_count: int
    url: str
    fields_of_study: List[str]


class SemanticScholarClient:
    """Client for Semantic Scholar API."""

    BASE_URL = "https://api.semanticscholar.org/graph/v1"

    def __init__(self, api_key: Optional[str] = None):
        """Initialize client with optional API key for higher rate limits."""
        self.api_key = api_key
        self.client = httpx.AsyncClient(timeout=30.0)

    async def search_papers(
        self,
        query: str,
        limit: int = 20,
        fields: Optional[List[str]] = None,
        year_filter: Optional[str] = None,
        min_citations: int = 0
    ) -> List[Paper]:
        """
        Search for papers using Semantic Scholar API.

        Args:
            query: Search query string
            limit: Maximum number of papers to return (max 100)
            fields: Paper fields to retrieve (default: basic metadata)
            year_filter: Year range filter (e.g., "2020-2024")
            min_citations: Minimum citation count filter

        Returns:
            List of Paper objects with metadata
        """
        if fields is None:
            fields = [
                "paperId", "title", "authors", "year",
                "abstract", "citationCount", "url", "fieldsOfStudy"
            ]

        params = {
            "query": query,
            "limit": limit,
            "fields": ",".join(fields)
        }

        if year_filter:
            params["year"] = year_filter

        if min_citations > 0:
            params["minCitationCount"] = min_citations

        headers = {}
        if self.api_key:
            headers["x-api-key"] = self.api_key

        response = await self.client.get(
            f"{self.BASE_URL}/paper/search",
            params=params,
            headers=headers
        )
        response.raise_for_status()

        data = response.json()
        return [self._parse_paper(p) for p in data.get("data", [])]

    def _parse_paper(self, data: dict) -> Paper:
        """Parse API response into Paper object."""
        return Paper(
            paper_id=data["paperId"],
            title=data["title"],
            authors=[a["name"] for a in data.get("authors", [])],
            year=data.get("year", 0),
            abstract=data.get("abstract", ""),
            citation_count=data.get("citationCount", 0),
            url=data.get("url", ""),
            fields_of_study=data.get("fieldsOfStudy", [])
        )

    async def get_paper_details(self, paper_id: str) -> Paper:
        """Get detailed information for a specific paper."""
        fields = [
            "paperId", "title", "authors", "year",
            "abstract", "citationCount", "url", "fieldsOfStudy",
            "references", "citations"
        ]

        headers = {}
        if self.api_key:
            headers["x-api-key"] = self.api_key

        response = await self.client.get(
            f"{self.BASE_URL}/paper/{paper_id}",
            params={"fields": ",".join(fields)},
            headers=headers
        )
        response.raise_for_status()

        return self._parse_paper(response.json())
```

### 2. Tool Calling Integration (Argo Native Functions)

**Approach:** Hybrid - BAML handles analysis, tools handle API interactions

**Dependencies:** Phase 7.5 (Tool Calling Infrastructure)

#### Why Tool Calling for Literature Search?

Literature search is **THE perfect use case** for tool calling:
1. **External API interactions** (Semantic Scholar)
2. **Iterative query refinement** (LLM can refine search based on results)
3. **Citation validation** (LLM can verify papers exist before citing)
4. **On-demand fetching** (LLM only retrieves papers it needs)

#### Tool Definitions

**1. `search_semantic_scholar`**
```python
tool search_semantic_scholar(
    query: string,
    limit: int = 20,
    year_filter: string? = None,
    min_citations: int = 5
) -> Paper[] {
    description: "Search Semantic Scholar API for research papers matching query"

    # Handler implementation in src/literature/tool_handlers.py
}
```

**2. `get_paper_details`**
```python
tool get_paper_details(paper_id: string) -> Paper {
    description: "Fetch full metadata for a specific paper including references and citations"

    # Useful for: Getting detailed info about a specific paper
}
```

**3. `verify_citation`**
```python
tool verify_citation(doi: string) -> bool {
    description: "Check if a citation with given DOI exists in Semantic Scholar database"

    # Useful for: Preventing hallucinated citations
}
```

**4. `download_pdf`** (paper-qa integration, optional)
```python
tool download_pdf(paper_id: string) -> string {
    description: "Download and index paper PDF for deep analysis, returns local_path"

    # Useful for: Deep verification with paper-qa
}
```

#### Tool-Enhanced BAML Function

**File:** `baml_src/literature_search.baml`

```baml
// Tool-enhanced hypothesis generation with literature
function GenerateHypothesisFromLiteratureWithTools(
    research_goal: string,
    domain: string,
    constraints: string[]
) -> HypothesisWithEvidence {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert scientific hypothesis generator with access to literature search tools.

        Your task is to generate novel, evidence-based hypotheses grounded in recent scientific literature.

        Available tools:
        - search_semantic_scholar: Search for papers (supports year_filter, min_citations)
        - get_paper_details: Get full metadata for specific papers
        - verify_citation: Validate that a paper/DOI exists (use before finalizing citations)

        {{ _.role("user") }}
        Generate a hypothesis for this research:

        Research Goal: {{ research_goal }}
        Domain: {{ domain }}
        Constraints: {{ constraints }}

        PROCESS:
        1. Use search_semantic_scholar to find relevant papers
           - Start with broad query, then refine if needed
           - Filter: year_filter="2020-2024" for recent research
           - Filter: min_citations=10 for established work

        2. Analyze the papers to extract key findings
           - Identify gaps in current knowledge
           - Note promising methodologies
           - Find contradictions or debates

        3. Generate a hypothesis that:
           - Builds on existing findings but proposes something novel
           - Addresses a gap or resolves a contradiction
           - Is testable with current methods

        4. Cite specific papers as evidence
           - Include direct quotes when relevant
           - Use verify_citation to ensure all citations are valid

        5. Rate evidence strength honestly:
           - STRONG: Multiple high-quality papers support this
           - MODERATE: Some evidence, but limited
           - WEAK: Speculative, minimal direct evidence
           - SPECULATIVE: Novel connection, indirect evidence only

        Return structured HypothesisWithEvidence with:
        - hypothesis_summary: Clear, concise hypothesis statement
        - supporting_papers: Array of PaperCitation objects
        - evidence_strength: Honest assessment
        - novelty_vs_literature: How this extends current knowledge
    "#
}
```

#### Benefits Over BAML-Only Approach

**BAML-Only Approach (Current):**
```python
# Step 1: Python fetches all papers
papers = await semantic_scholar.search("liver fibrosis", limit=50)

# Step 2: Python passes ALL papers to BAML (huge token usage)
papers_json = json.dumps([p.to_dict() for p in papers])  # 20,000-40,000 tokens!

# Step 3: BAML analyzes papers (can't refine search)
hypothesis = await b.GenerateHypothesisFromLiterature(
    papers=papers_json,  # Fixed list, can't iterate
    research_goal=goal
)

# Step 4: Python validates citations manually (after generation)
```

**Tool-Enhanced Approach (New):**
```python
# BAML function has direct access to tools
hypothesis = await b.GenerateHypothesisFromLiteratureWithTools(
    research_goal="Find treatments for liver fibrosis",
    domain="medicine",
    constraints=["Must target cellular mechanisms"]
)

# LLM process (internal):
# 1. LLM calls: search_semantic_scholar("liver fibrosis treatments", limit=20, year_filter="2020-2024")
#    → Returns 20 papers (2,000 tokens vs 40,000)
#
# 2. LLM analyzes results, notices gap in epigenetic approaches
#    Calls: search_semantic_scholar("epigenetic liver fibrosis", limit=10)
#    → Refines search iteratively
#
# 3. LLM generates hypothesis citing specific papers
#
# 4. LLM calls: verify_citation(doi="10.1038/s41586-023-12345-6")
#    → Validates citation before returning
#
# Result: Zero hallucinated citations, 60-80% token reduction, iterative refinement
```

**Concrete Benefits:**

1. **Zero Hallucinated Citations**
   - LLM verifies each citation with `verify_citation` before returning
   - Current: ~5-10% hallucination rate in citations
   - With tools: 0% hallucination (validated before output)

2. **Iterative Query Refinement**
   - LLM can refine search based on initial results
   - Current: Stuck with initial 20-50 papers from Python
   - With tools: LLM explores multiple search angles

3. **60-80% Token Reduction**
   - LLM only fetches papers it actually needs
   - Current: All 50 papers passed to BAML (40K tokens)
   - With tools: LLM fetches 5-10 relevant papers (2-4K tokens)

4. **On-Demand Paper Fetching**
   - LLM can get full details for specific papers of interest
   - Current: All or nothing (either all abstracts or none)
   - With tools: Selective deep dive on promising papers

#### Tool Handler Implementation

**File:** `src/literature/tool_handlers.py`

```python
from typing import List
from src.llm.tool_registry import ToolHandler
from src.literature.search_client import SemanticScholarClient, Paper


class SearchSemanticScholarTool(ToolHandler):
    """Tool handler for Semantic Scholar search."""

    def __init__(self, search_client: SemanticScholarClient):
        self.search_client = search_client

    async def execute(self, parameters: dict) -> List[dict]:
        """Execute Semantic Scholar search."""
        query = parameters["query"]
        limit = parameters.get("limit", 20)
        year_filter = parameters.get("year_filter")
        min_citations = parameters.get("min_citations", 5)

        try:
            papers = await self.search_client.search_papers(
                query=query,
                limit=limit,
                year_filter=year_filter,
                min_citations=min_citations
            )

            # Convert to dict for LLM consumption
            return [
                {
                    "paper_id": p.paper_id,
                    "title": p.title,
                    "authors": p.authors,
                    "year": p.year,
                    "abstract": p.abstract,
                    "citation_count": p.citation_count,
                    "url": p.url
                }
                for p in papers
            ]
        except Exception as e:
            # Return LLM-readable error
            return {
                "error": f"Search failed: {str(e)}",
                "suggestion": "Try a different query or broaden search parameters"
            }


class VerifyCitationTool(ToolHandler):
    """Tool handler for citation validation."""

    def __init__(self, search_client: SemanticScholarClient):
        self.search_client = search_client

    async def execute(self, parameters: dict) -> dict:
        """Verify citation exists."""
        doi = parameters["doi"]

        try:
            # Try to fetch paper by DOI
            paper = await self.search_client.get_paper_details(doi)
            return {
                "valid": True,
                "paper_id": paper.paper_id,
                "title": paper.title
            }
        except Exception:
            return {
                "valid": False,
                "error": f"DOI {doi} not found in Semantic Scholar"
            }
```

#### Integration with GenerationAgent

**Update:** `src/agents/generation.py`

```python
class GenerationAgent:
    """Agent responsible for generating novel hypotheses."""

    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        llm_provider: LLMProvider,
        tool_registry: ToolRegistry,  # NEW: Tool registry for function calling
        literature_search_enabled: bool = True
    ):
        self.task_queue = task_queue
        self.context_memory = context_memory
        self.llm_provider = llm_provider
        self.tool_registry = tool_registry
        self.literature_search_enabled = literature_search_enabled

        # Register literature search tools
        if literature_search_enabled:
            self._register_literature_tools()

    def _register_literature_tools(self):
        """Register literature search tools."""
        from src.literature.tool_handlers import (
            SearchSemanticScholarTool,
            VerifyCitationTool
        )
        from src.literature.search_client import SemanticScholarClient

        search_client = SemanticScholarClient()

        # Register tools
        self.tool_registry.register(
            "search_semantic_scholar",
            SearchSemanticScholarTool(search_client)
        )
        self.tool_registry.register(
            "verify_citation",
            VerifyCitationTool(search_client)
        )

    async def generate_hypothesis(
        self,
        research_goal: ResearchGoal,
        generation_method: str = "literature_based"
    ) -> Hypothesis:
        """
        Generate hypothesis with tool-enhanced literature search.

        Uses Argo native tool calling for:
        - Dynamic literature search
        - Citation validation
        - Iterative query refinement
        """

        # Use tool-enhanced BAML function
        hypothesis_with_evidence = await b.GenerateHypothesisFromLiteratureWithTools(
            research_goal=research_goal.description,
            domain=research_goal.domain or "general",
            constraints=research_goal.constraints
        )

        # Convert to Hypothesis model
        hypothesis = self._create_hypothesis_from_evidence(
            research_goal=research_goal,
            evidence=hypothesis_with_evidence
        )

        # Store in context memory
        await self.context_memory.store_hypothesis(hypothesis)

        return hypothesis
```

#### Testing Tool-Enhanced Approach

**File:** `tests/integration/test_phase29_tool_calling.py`

```python
import pytest
from src.agents.generation import GenerationAgent
from src.core.models import ResearchGoal


@pytest.mark.asyncio
async def test_tool_search_semantic_scholar():
    """Test search_semantic_scholar tool execution."""
    from src.literature.tool_handlers import SearchSemanticScholarTool
    from src.literature.search_client import SemanticScholarClient

    tool = SearchSemanticScholarTool(SemanticScholarClient())

    result = await tool.execute({
        "query": "CRISPR gene editing",
        "limit": 5,
        "year_filter": "2023-2024",
        "min_citations": 10
    })

    assert isinstance(result, list)
    assert len(result) > 0
    assert all("paper_id" in paper for paper in result)
    assert all(paper["year"] >= 2023 for paper in result)


@pytest.mark.asyncio
async def test_tool_verify_citation():
    """Test verify_citation tool execution."""
    from src.literature.tool_handlers import VerifyCitationTool
    from src.literature.search_client import SemanticScholarClient

    tool = VerifyCitationTool(SemanticScholarClient())

    # Test with real DOI (should exist)
    result = await tool.execute({
        "doi": "10.1038/s41586-012-0001-x"  # Example DOI
    })

    # Should either validate or indicate not found
    assert "valid" in result


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_iterative_query_refinement_real():
    """Test that LLM can refine search queries iteratively."""
    generation_agent = GenerationAgent(
        task_queue=TaskQueue(),
        context_memory=ContextMemory(),
        llm_provider=ArgoLLMProvider(),
        tool_registry=ToolRegistry(),
        literature_search_enabled=True
    )

    research_goal = ResearchGoal(
        description="Find novel epigenetic treatments for liver fibrosis",
        domain="medicine",
        constraints=["Must target histone modifications"]
    )

    hypothesis = await generation_agent.generate_hypothesis(
        research_goal=research_goal,
        generation_method="literature_based"
    )

    # Behavioral expectations
    assert hypothesis.citations, "Should have citations"
    assert len(hypothesis.citations) >= 3, "Should cite multiple papers"
    assert "epigenetic" in hypothesis.summary.lower(), "Should address epigenetics"

    # Key test: Citations should be validated (no hallucinations)
    # In tool-enhanced approach, LLM calls verify_citation before returning
    # So all citations MUST be real
    assert all(citation for citation in hypothesis.citations), "All citations must be valid"
```

#### Migration Strategy

**Phase 1: Infrastructure** (Week 1)
1. Implement tool registry and handlers (Phase 7.5)
2. Create literature search tools
3. Test tools independently

**Phase 2: BAML Integration** (Week 2)
1. Create `GenerateHypothesisFromLiteratureWithTools` function
2. Test with mock tool responses
3. Update GenerationAgent to use tool-enhanced function

**Phase 3: Validation** (Week 3)
1. A/B test: 50 hypotheses with tools vs 50 without
2. Measure: Citation accuracy, token usage, query refinement behavior
3. Migrate if metrics show improvement (expected: 0% hallucination, 60% token reduction)

**Phase 4: Optimization** (Week 4)
1. Add intelligent caching for tool responses
2. Implement rate limiting for Semantic Scholar API
3. Monitor tool call patterns and optimize

#### Success Metrics

- **Citation Accuracy:** 100% valid citations (0% hallucination)
- **Token Reduction:** 60-80% fewer tokens vs BAML-only
- **Query Refinement:** LLM makes 2-3 search calls per hypothesis (evidence of iteration)
- **Relevance:** >90% of cited papers directly support hypothesis claims

### 3. BAML Functions for Literature Search

**File:** `baml_src/literature_search.baml`

```baml
class LiteratureSearchQuery {
    primary_keywords string[]
    domain string
    constraints string[]
    year_range string?
}

class PaperInsights {
    key_findings string[]
    methodologies string[]
    gaps_identified string[]
    relevant_mechanisms string[]
    citation_context string
}

class HypothesisWithEvidence {
    hypothesis_summary string
    supporting_papers PaperCitation[]
    evidence_strength enum {
        STRONG
        MODERATE
        WEAK
        SPECULATIVE
    }
    novelty_vs_literature string
}

class PaperCitation {
    paper_id string
    title string
    authors string[]
    year int
    relevant_finding string
    quote string?
}

// Extract search query from research goal
function ExtractLiteratureSearchQuery(
    research_goal: string,
    domain: string,
    constraints: string[]
) -> LiteratureSearchQuery {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert at formulating scientific literature search queries.
        Your task is to extract optimal search keywords from research goals.

        {{ _.role("user") }}
        Extract search keywords for this research:

        Research Goal: {{ research_goal }}
        Domain: {{ domain }}
        Constraints: {{ constraints }}

        Identify:
        1. Primary keywords (3-7 most important terms)
        2. Domain classification (for filtering)
        3. Any date constraints mentioned

        Focus on terms that would find relevant scientific papers.
    "#
}

// Analyze papers to extract insights
function AnalyzePapersForHypothesis(
    papers: string,  // JSON string of papers
    research_goal: string,
    generation_method: string
) -> PaperInsights {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a scientific literature analyst.
        Analyze papers to extract insights for hypothesis generation.

        {{ _.role("user") }}
        Research Goal: {{ research_goal }}
        Generation Method: {{ generation_method }}

        Papers Found:
        {{ papers }}

        Extract:
        1. Key findings relevant to the research goal
        2. Methodologies that could be adapted
        3. Gaps or limitations mentioned in papers
        4. Mechanisms or pathways discussed
        5. How these insights relate to the research goal

        Focus on actionable insights for hypothesis generation.
    "#
}

// Generate hypothesis grounded in literature
function GenerateHypothesisFromLiterature(
    research_goal: string,
    paper_insights: string,
    generation_method: string,
    domain: string
) -> HypothesisWithEvidence {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert scientific hypothesis generator.
        Create novel hypotheses grounded in existing literature.

        {{ _.role("user") }}
        Generate a hypothesis for this research:

        Research Goal: {{ research_goal }}
        Domain: {{ domain }}
        Method: {{ generation_method }}

        Literature Insights:
        {{ paper_insights }}

        Requirements:
        1. Build on existing findings but propose something novel
        2. Cite specific papers as evidence
        3. Explain how this extends current knowledge
        4. Include direct quotes when possible
        5. Rate evidence strength honestly

        The hypothesis should be testable and grounded in the literature.
    "#
}

// Verify hypothesis against literature (paper-qa integration)
function VerifyHypothesisWithDeepSearch(
    hypothesis_summary: string,
    domain: string,
    evidence_sources: string
) -> HypothesisWithEvidence {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a scientific fact-checker.
        Verify hypotheses against deep literature evidence.

        {{ _.role("user") }}
        Verify this hypothesis:

        Hypothesis: {{ hypothesis_summary }}
        Domain: {{ domain }}

        Evidence from Literature:
        {{ evidence_sources }}

        Provide:
        1. Supporting evidence with citations
        2. Contradicting evidence (if any)
        3. Strength of evidence assessment
        4. Novelty vs existing literature
        5. Direct quotes supporting/refuting claims

        Be rigorous and cite specific papers.
    "#
}
```

### 3. Integration with GenerationAgent

**Update:** `src/agents/generation.py`

Add literature search before hypothesis generation:

```python
from src.literature.search_client import SemanticScholarClient, Paper
from baml_client import b
from baml_client.types import LiteratureSearchQuery, PaperInsights


class GenerationAgent:
    """Agent responsible for generating novel hypotheses."""

    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        llm_provider: LLMProvider,
        literature_search_enabled: bool = True
    ):
        self.task_queue = task_queue
        self.context_memory = context_memory
        self.llm_provider = llm_provider
        self.literature_search_enabled = literature_search_enabled

        # Initialize literature search client
        self.search_client = SemanticScholarClient() if literature_search_enabled else None

    async def generate_hypothesis(
        self,
        research_goal: ResearchGoal,
        generation_method: str = "literature_based"
    ) -> Hypothesis:
        """
        Generate hypothesis with literature grounding.

        Process:
        1. Extract search query from research goal
        2. Search Semantic Scholar for relevant papers
        3. Analyze papers to extract insights
        4. Generate hypothesis grounded in findings
        5. Include citations in hypothesis
        """

        # Step 1: Extract search query
        search_query = await self._extract_search_query(research_goal)

        # Step 2: Search literature
        papers = await self._search_literature(search_query)

        # Step 3: Analyze papers
        insights = await self._analyze_papers(
            papers=papers,
            research_goal=research_goal,
            generation_method=generation_method
        )

        # Step 4: Generate hypothesis with citations
        hypothesis_with_evidence = await self._generate_from_literature(
            research_goal=research_goal,
            insights=insights,
            generation_method=generation_method
        )

        # Step 5: Convert to Hypothesis model with citations
        hypothesis = self._create_hypothesis_with_citations(
            research_goal=research_goal,
            evidence=hypothesis_with_evidence,
            papers=papers
        )

        # Store in context memory
        await self.context_memory.store_hypothesis(hypothesis)

        return hypothesis

    async def _extract_search_query(
        self,
        research_goal: ResearchGoal
    ) -> LiteratureSearchQuery:
        """Extract optimal search query from research goal."""
        return await b.ExtractLiteratureSearchQuery(
            research_goal=research_goal.description,
            domain=research_goal.domain or "general",
            constraints=research_goal.constraints
        )

    async def _search_literature(
        self,
        query: LiteratureSearchQuery,
        limit: int = 20
    ) -> List[Paper]:
        """Search Semantic Scholar for relevant papers."""
        if not self.search_client:
            return []

        # Construct search string from keywords
        search_string = " ".join(query.primary_keywords)

        # Search with filters
        papers = await self.search_client.search_papers(
            query=search_string,
            limit=limit,
            year_filter=query.year_range,
            min_citations=5  # Filter low-quality papers
        )

        return papers

    async def _analyze_papers(
        self,
        papers: List[Paper],
        research_goal: ResearchGoal,
        generation_method: str
    ) -> PaperInsights:
        """Analyze papers to extract insights for hypothesis generation."""

        # Convert papers to JSON for BAML
        papers_json = json.dumps([
            {
                "title": p.title,
                "authors": p.authors,
                "year": p.year,
                "abstract": p.abstract,
                "citations": p.citation_count
            }
            for p in papers
        ], indent=2)

        insights = await b.AnalyzePapersForHypothesis(
            papers=papers_json,
            research_goal=research_goal.description,
            generation_method=generation_method
        )

        return insights

    async def _generate_from_literature(
        self,
        research_goal: ResearchGoal,
        insights: PaperInsights,
        generation_method: str
    ) -> HypothesisWithEvidence:
        """Generate hypothesis grounded in literature insights."""

        # Convert insights to string for BAML
        insights_str = json.dumps({
            "key_findings": insights.key_findings,
            "methodologies": insights.methodologies,
            "gaps": insights.gaps_identified,
            "mechanisms": insights.relevant_mechanisms,
            "context": insights.citation_context
        }, indent=2)

        hypothesis = await b.GenerateHypothesisFromLiterature(
            research_goal=research_goal.description,
            paper_insights=insights_str,
            generation_method=generation_method,
            domain=research_goal.domain or "general"
        )

        return hypothesis

    def _create_hypothesis_with_citations(
        self,
        research_goal: ResearchGoal,
        evidence: HypothesisWithEvidence,
        papers: List[Paper]
    ) -> Hypothesis:
        """Create Hypothesis object with citations from evidence."""

        # Create citation map
        paper_map = {p.paper_id: p for p in papers}

        # Format citations
        citations = []
        for citation in evidence.supporting_papers:
            if citation.paper_id in paper_map:
                paper = paper_map[citation.paper_id]
                citations.append(
                    f"{', '.join(paper.authors[:3])} et al. ({paper.year}). "
                    f"{paper.title}. {paper.url}"
                )

        # Create hypothesis with literature grounding
        hypothesis = Hypothesis(
            research_goal_id=research_goal.id,
            summary=evidence.hypothesis_summary,
            category="literature_based",
            confidence_score=self._evidence_to_confidence(evidence.evidence_strength),
            novelty_claim=evidence.novelty_vs_literature,
            assumptions=[],  # Extract from summary if needed
            testable_predictions=[],  # Extract from summary if needed
            required_resources=[],  # Extract from summary if needed
            citations=citations,
            metadata={
                "literature_search": True,
                "papers_analyzed": len(papers),
                "evidence_strength": evidence.evidence_strength,
                "generation_method": "literature_based"
            }
        )

        return hypothesis

    def _evidence_to_confidence(self, strength: str) -> float:
        """Convert evidence strength to confidence score."""
        mapping = {
            "STRONG": 0.9,
            "MODERATE": 0.7,
            "WEAK": 0.5,
            "SPECULATIVE": 0.3
        }
        return mapping.get(strength, 0.5)
```

### 4. Optional: paper-qa Integration

**File:** `src/literature/paperqa_client.py`

```python
from typing import Optional
from paperqa import Docs, Settings, Answer


class PaperQAClient:
    """Client for deep literature verification using paper-qa."""

    def __init__(self, paper_directory: str, llm_model: str = "gpt-4"):
        """
        Initialize paper-qa client.

        Args:
            paper_directory: Directory containing PDF papers
            llm_model: LLM model to use for evidence extraction
        """
        self.settings = Settings(
            paper_directory=paper_directory,
            llm=llm_model,
            summary_llm=llm_model
        )
        self.docs = Docs()

    async def verify_hypothesis(
        self,
        hypothesis_summary: str,
        max_sources: int = 5
    ) -> Answer:
        """
        Verify hypothesis against literature using paper-qa.

        Args:
            hypothesis_summary: Hypothesis to verify
            max_sources: Maximum number of source papers to cite

        Returns:
            Answer object with evidence and citations
        """

        # Construct verification query
        query = f"What evidence exists for or against this claim: {hypothesis_summary}"

        # Search papers and extract evidence
        answer = await self.docs.aquery(
            query=query,
            settings=self.settings,
            max_sources=max_sources
        )

        return answer

    def format_evidence(self, answer: Answer) -> dict:
        """Format paper-qa answer for hypothesis verification."""
        return {
            "answer": answer.answer,
            "citations": [
                {
                    "text": ref.text,
                    "source": ref.source,
                    "page": ref.page
                }
                for ref in answer.references
            ],
            "confidence": answer.confidence,
            "evidence_summary": answer.summary
        }
```

**Integration with ReflectionAgent for deep verification:**

```python
class ReflectionAgent:
    """Agent responsible for reviewing and critiquing hypotheses."""

    def __init__(
        self,
        # ... existing params ...
        paperqa_client: Optional[PaperQAClient] = None
    ):
        # ... existing init ...
        self.paperqa_client = paperqa_client

    async def review_hypothesis_with_verification(
        self,
        hypothesis: Hypothesis,
        use_deep_search: bool = False
    ) -> Review:
        """
        Review hypothesis with optional deep literature verification.

        Args:
            hypothesis: Hypothesis to review
            use_deep_search: Whether to use paper-qa for deep verification
        """

        # Standard review
        review = await self.review_hypothesis(hypothesis)

        # Optional deep verification for top hypotheses
        if use_deep_search and self.paperqa_client:
            verification = await self.paperqa_client.verify_hypothesis(
                hypothesis_summary=hypothesis.summary
            )

            evidence = self.paperqa_client.format_evidence(verification)

            # Update review with deep evidence
            review.metadata["deep_verification"] = evidence
            review.metadata["verification_confidence"] = evidence["confidence"]

            # Adjust review scores based on verification
            if evidence["confidence"] > 0.8:
                review.scores["scientific_validity"] = min(
                    review.scores["scientific_validity"] + 0.1,
                    1.0
                )

        return review
```

## Configuration

**File:** `src/config.py`

Add literature search configuration:

```python
@dataclass
class LiteratureSearchConfig:
    """Configuration for literature search integration."""

    # Semantic Scholar settings
    enabled: bool = True
    semantic_scholar_api_key: Optional[str] = None  # For higher rate limits
    max_papers_per_search: int = 20
    min_citations: int = 5
    year_filter: Optional[str] = None  # e.g., "2020-2024"

    # paper-qa settings (optional)
    paperqa_enabled: bool = False
    paperqa_directory: Optional[str] = None
    paperqa_llm_model: str = "gpt-4"
    paperqa_max_sources: int = 5

    # Performance settings
    cache_enabled: bool = True
    cache_ttl_hours: int = 24
    rate_limit_delay_ms: int = 200  # Delay between requests


# Environment variable loading
def load_literature_config() -> LiteratureSearchConfig:
    """Load literature search config from environment."""
    return LiteratureSearchConfig(
        enabled=os.getenv("LITERATURE_SEARCH_ENABLED", "true").lower() == "true",
        semantic_scholar_api_key=os.getenv("SEMANTIC_SCHOLAR_API_KEY"),
        max_papers_per_search=int(os.getenv("MAX_PAPERS_PER_SEARCH", "20")),
        min_citations=int(os.getenv("MIN_PAPER_CITATIONS", "5")),
        year_filter=os.getenv("PAPER_YEAR_FILTER"),

        paperqa_enabled=os.getenv("PAPERQA_ENABLED", "false").lower() == "true",
        paperqa_directory=os.getenv("PAPERQA_PAPER_DIR"),
        paperqa_llm_model=os.getenv("PAPERQA_LLM_MODEL", "gpt-4"),
        paperqa_max_sources=int(os.getenv("PAPERQA_MAX_SOURCES", "5")),

        cache_enabled=os.getenv("LITERATURE_CACHE_ENABLED", "true").lower() == "true",
        cache_ttl_hours=int(os.getenv("LITERATURE_CACHE_TTL_HOURS", "24")),
        rate_limit_delay_ms=int(os.getenv("LITERATURE_RATE_LIMIT_MS", "200"))
    )
```

## Testing Requirements

### Unit Tests

**File:** `tests/unit/test_literature_search.py`

```python
import pytest
from src.literature.search_client import SemanticScholarClient, Paper


@pytest.mark.asyncio
async def test_semantic_scholar_search():
    """Test Semantic Scholar API integration."""
    client = SemanticScholarClient()

    papers = await client.search_papers(
        query="CRISPR gene editing",
        limit=5
    )

    assert len(papers) > 0
    assert all(isinstance(p, Paper) for p in papers)
    assert all(p.title for p in papers)
    assert all(p.abstract for p in papers)


@pytest.mark.asyncio
async def test_search_with_filters():
    """Test search with year and citation filters."""
    client = SemanticScholarClient()

    papers = await client.search_papers(
        query="machine learning",
        limit=10,
        year_filter="2020-2024",
        min_citations=50
    )

    assert all(p.year >= 2020 for p in papers)
    assert all(p.citation_count >= 50 for p in papers)


@pytest.mark.asyncio
async def test_literature_search_baml_functions():
    """Test BAML functions for literature search."""
    from baml_client import b

    # Test query extraction
    query = await b.ExtractLiteratureSearchQuery(
        research_goal="Find treatments for liver fibrosis",
        domain="medicine",
        constraints=["Must be drug-based", "Published after 2020"]
    )

    assert len(query.primary_keywords) >= 3
    assert query.domain == "medicine"

    # Test paper analysis
    papers_json = json.dumps([{
        "title": "Novel HDAC inhibitor for fibrosis",
        "abstract": "We discovered a new compound...",
        "year": 2023
    }])

    insights = await b.AnalyzePapersForHypothesis(
        papers=papers_json,
        research_goal="Find treatments for liver fibrosis",
        generation_method="literature_based"
    )

    assert len(insights.key_findings) > 0
```

### Integration Tests

**File:** `tests/integration/test_phase29_literature_search.py`

```python
import pytest
from src.agents.generation import GenerationAgent
from src.core.models import ResearchGoal


@pytest.mark.asyncio
async def test_generation_with_literature_search(
    generation_agent: GenerationAgent,
    mock_task_queue,
    mock_context_memory
):
    """Test hypothesis generation with literature search."""

    research_goal = ResearchGoal(
        description="Find novel treatments for Alzheimer's disease",
        domain="neuroscience",
        constraints=["Must target amyloid beta", "Published after 2020"]
    )

    hypothesis = await generation_agent.generate_hypothesis(
        research_goal=research_goal,
        generation_method="literature_based"
    )

    # Verify hypothesis has literature grounding
    assert hypothesis.citations
    assert len(hypothesis.citations) >= 3
    assert hypothesis.metadata.get("literature_search") is True
    assert hypothesis.metadata.get("papers_analyzed", 0) > 0

    # Verify citations are properly formatted
    for citation in hypothesis.citations:
        assert "et al." in citation or len(citation.split(",")) >= 2
        assert any(str(year) in citation for year in range(2020, 2025))


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_literature_search_real_api():
    """Test actual Semantic Scholar API (real LLM test)."""
    from src.literature.search_client import SemanticScholarClient

    client = SemanticScholarClient()

    papers = await client.search_papers(
        query="CRISPR Cas9 gene editing",
        limit=10,
        year_filter="2023-2024",
        min_citations=10
    )

    # Behavioral expectations
    assert len(papers) > 0, "Should find recent CRISPR papers"
    assert all(p.citation_count >= 10 for p in papers), "All papers should meet citation threshold"
    assert all(2023 <= p.year <= 2024 for p in papers), "All papers should be recent"
    assert any("CRISPR" in p.title for p in papers), "Results should be relevant"


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_hypothesis_generation_with_real_literature():
    """Test end-to-end hypothesis generation with real literature (real LLM test)."""
    # Initialize with real clients
    generation_agent = GenerationAgent(
        task_queue=TaskQueue(),
        context_memory=ContextMemory(),
        llm_provider=ArgoLLMProvider(),
        literature_search_enabled=True
    )

    research_goal = ResearchGoal(
        description="Discover novel approaches to reverse aging in humans",
        domain="biology",
        constraints=["Must be evidence-based", "Focus on cellular mechanisms"]
    )

    hypothesis = await generation_agent.generate_hypothesis(
        research_goal=research_goal,
        generation_method="literature_based"
    )

    # Behavioral expectations
    assert hypothesis.citations, "Should include citations"
    assert len(hypothesis.citations) >= 3, "Should cite multiple papers"
    assert "aging" in hypothesis.summary.lower(), "Should address aging"
    assert hypothesis.confidence_score > 0.5, "Should have reasonable confidence"

    # Verify citations are real papers
    for citation in hypothesis.citations[:3]:
        assert any(str(year) in citation for year in range(2015, 2025))
        assert "et al." in citation or "," in citation  # Author format
```

## Cost Analysis

**With Argonne Network Access (Your Situation):**

**Semantic Scholar API:**
- Cost: FREE (5,000 requests per 5 minutes)
- Speed: ~200-500ms per request
- Coverage: 200M+ papers

**Argo LLM Models:**
- Cost: FREE (on Argonne network)
- Models: gpt4o, claude-opus-4, gemini-2.5-pro, etc.

**paper-qa with Argo:**
- Paper access: FREE (Argonne lab subscriptions)
- LLM calls: FREE (uses Argo models, not OpenAI)
- Embeddings: FREE (Argo supports embeddings endpoint)

**Per 100 Hypotheses:**
- Semantic Scholar search: FREE
- BAML analysis (Argo): FREE
- paper-qa verification (Argo): FREE
- **Total cost: $0.00** 🎉

**Recommendation:** Use BOTH Semantic Scholar AND paper-qa liberally since both are free for you!

**Without Argonne Access (General Users):**
- Semantic Scholar + BAML (OpenAI): ~$6 per 100 hypotheses
- With paper-qa verification: ~$16-36 per 100 hypotheses
- paper-qa only: ~$100-300 per 100 hypotheses

## Implementation Phases

### Phase 1: Semantic Scholar Integration (Required)
**Estimated Time:** 2-3 weeks

Tasks:
1. Implement SemanticScholarClient with async HTTP client
2. Add BAML functions for literature search
3. Update GenerationAgent to use literature search
4. Add configuration for literature search settings
5. Implement caching to avoid redundant API calls
6. Write unit tests for search client
7. Write integration tests for generation with literature
8. Add real LLM tests for API validation

### Phase 2: paper-qa Integration (Optional)
**Estimated Time:** 1-2 weeks

Tasks:
1. Implement PaperQAClient wrapper
2. Add paper collection/indexing workflow
3. Update ReflectionAgent with deep verification option
4. Add selective verification for top hypotheses
5. Write tests for paper-qa integration
6. Document paper collection best practices

### Phase 3: Optimization (Future)
**Estimated Time:** 1 week

Tasks:
1. Implement intelligent caching strategy
2. Add paper relevance scoring
3. Optimize search query construction
4. Add citation validation
5. Implement paper recommendation system

## Success Criteria

1. **Literature Grounding:** 100% of hypotheses include real paper citations
2. **Citation Quality:** Average 3-5 citations per hypothesis
3. **Search Relevance:** >80% of retrieved papers relevant to research goal
4. **Performance:** Literature search adds <5 seconds to generation time
5. **Cost:** <$0.10 per hypothesis with Semantic Scholar
6. **Accuracy:** >90% of citations are valid (no hallucinated papers)
7. **Coverage:** Search finds papers published in last 5 years when available

## Open Questions

1. Should we implement citation validation (check paper IDs actually exist)?
2. How to handle domains with limited literature (emerging fields)?
3. Should we cache paper abstracts locally to reduce API calls?
4. How to prioritize recent papers vs highly-cited papers?
5. Should paper-qa be integrated in Phase 1 or deferred to Phase 2?

## References

- Semantic Scholar API: https://api.semanticscholar.org/
- paper-qa: https://github.com/Future-House/paper-qa
- Research findings: `specs-source/references/RESEARCH_SUMMARY.md`
- Cost analysis: `specs-source/references/RESEARCH_SUMMARY.md` (Section 1.4)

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

Generated at: Thu Oct 23 01:56:50 CDT 2025
Task: Phase 11: Create src/tools/ranking/ directory
Selected specifications:        9 of       39 total

# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 16: Phase 16b: CLI Interface (Typer) - 36 tasks (Implement hypotheses submit command (custom hypothesis), ...)

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Implement hypotheses submit command (custom hypothesis)
- [ ] Write tests/unit/test_cli_hypothesis_commands.py
- [ ] Create src/cli/commands/review.py
- [ ] Implement review submit command
- [ ] Implement review list command
- [ ] Implement review stats command
- [ ] Write tests/unit/test_cli_review_commands.py
- [ ] Create src/cli/commands/results.py
- [ ] Implement results top command
- [ ] Implement results export command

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

### 007 generation agent

# Generation Agent Specification

**Type**: Agent  
**Interactions**: Supervisor Agent, Context Memory, Web Search, Meta-review Agent

## Prerequisites
- Read: [001-system-overview.md] (for understanding system goals)
- Read: [004-multi-agent-architecture.md] (for agent collaboration patterns)
- Read: [005-supervisor-agent.md] (for task assignment and orchestration)
- Understand: Research plan configuration from Supervisor Agent

## Overview

The Generation Agent initiates the research process by creating novel hypotheses and research proposals that address a given research goal. It employs multiple strategies including literature exploration, scientific debates, and iterative refinement to produce scientifically grounded and potentially groundbreaking hypotheses.

## Behavior

The Generation Agent operates as an asynchronous worker process, receiving tasks from the Supervisor Agent's queue. It generates initial focus areas and iteratively extends them into concrete hypotheses with experimental protocols.

### Core Responsibilities
1. Parse research goals and constraints from the research plan configuration
2. Generate initial research focus areas based on the goal
3. Create novel hypotheses through multiple generation strategies
4. Ground hypotheses in existing literature while identifying gaps
5. Produce structured outputs with summaries and experimental protocols
6. Iterate based on feedback from the Meta-review Agent

### Generation Strategies

#### Literature Exploration via Web Search
- Iteratively search for relevant research articles
- Retrieve and analyze scientific publications
- Summarize existing work to identify knowledge gaps
- Build upon prior findings to propose novel directions
- Maintain citations and evidence trails

#### Simulated Scientific Debates
- Employ self-play techniques to refine hypotheses
- Simulate expert discussions with multiple perspectives
- Conduct multi-turn debates leading to refined outputs
- Challenge assumptions through dialectical reasoning
- Synthesize opposing viewpoints into stronger hypotheses

#### Iterative Assumptions Identification
- Identify testable intermediate assumptions
- Decompose complex hypotheses into sub-assumptions
- Use conditional reasoning to explore implications
- Aggregate plausible assumptions into complete hypotheses
- Ensure each assumption can lead to scientific discovery

#### Research Expansion
- Review existing hypotheses in Context Memory
- Analyze feedback from Meta-review Agent
- Identify unexplored areas of the hypothesis space
- Generate complementary or alternative approaches
- Avoid redundancy while maintaining diversity

## Inputs

### From Supervisor Agent
```
ResearchPlanConfiguration:
  - goal: string (natural language research objective)
  - constraints: list[string] (laboratory, ethical, resource constraints)
  - preferences: dict (novelty weight, feasibility requirements)
  - evaluation_criteria: list[string] (what constitutes success)
  - prior_work: optional[list[document]] (PDFs, papers to consider)
```

### From Context Memory
```
SystemState:
  - existing_hypotheses: list[Hypothesis]
  - meta_review_feedback: optional[string]
  - generation_statistics: dict
  - iteration_count: int
```

### From Web Search Tool
```
SearchResults:
  - articles: list[ScientificArticle]
  - relevance_scores: list[float]
  - abstracts: list[string]
  - full_text_available: list[bool]
```

## Outputs

### Generated Hypothesis Structure
```
Hypothesis:
  - id: string (unique identifier)
  - summary: string (concise one-sentence description)
  - category: string (mechanistic, therapeutic, diagnostic, etc.)
  - full_description: string (detailed explanation)
  - novelty_claim: string (what makes this novel)
  - assumptions: list[string] (key assumptions made)
  - experimental_protocol: ExperimentalProtocol
  - supporting_evidence: list[Citation]
  - confidence_score: float (0-1)
  - generation_method: string (which strategy was used)
```

### Experimental Protocol Structure
```
ExperimentalProtocol:
  - objective: string
  - methodology: string (step-by-step approach)
  - required_resources: list[string]
  - timeline: string (estimated duration)
  - success_metrics: list[string]
  - potential_challenges: list[string]
  - safety_considerations: list[string]
```

### Summary Output for Scientists
```
HypothesisSummary:
  - core_idea: string (accessible explanation)
  - scientific_impact: string (why this matters)
  - feasibility_assessment: string
  - next_steps: list[string]
```

## Behavior Contracts

### Quality Guarantees
1. Every hypothesis MUST be grounded in scientific literature
2. All assumptions MUST be explicitly stated
3. Experimental protocols MUST be actionable and specific
4. Novel aspects MUST be clearly differentiated from existing work
5. Citations MUST be provided for all claims

### Iteration Behavior
1. WHEN receiving meta-review feedback, incorporate insights into new generations
2. WHEN hypothesis space is saturated, explore alternative generation strategies
3. WHEN confidence is low, conduct additional literature exploration
4. WHEN debates reach impasse, synthesize opposing views into new hypothesis

### Error Handling
1. IF web search fails, continue with cached literature knowledge
2. IF hypothesis generation produces duplicates, filter and regenerate
3. IF constraints conflict, prioritize safety and ethics
4. IF no novel hypotheses emerge, report saturation to Supervisor

## Interaction Protocols

### With Supervisor Agent
- RECEIVE: Task assignment with research plan configuration
- SEND: Generated hypotheses batch
- SEND: Progress updates and statistics
- RECEIVE: Resource allocation adjustments

### With Context Memory
- READ: Previous hypotheses and system state
- WRITE: New hypotheses and generation metadata
- READ: Meta-review feedback from previous iterations

### With Web Search Tool
- SEND: Targeted queries for specific topics
- RECEIVE: Relevant articles and abstracts
- SEND: Follow-up queries based on findings

### With Meta-review Agent (Indirect)
- RECEIVE: Synthesized feedback via Context Memory
- ADAPT: Generation strategies based on patterns identified

## Performance Characteristics

### Success Metrics
- Number of novel hypotheses generated per iteration
- Hypothesis quality scores from reviews
- Diversity of hypothesis categories
- Grounding quality (citation density and relevance)
- Iteration-over-iteration improvement rate

### Resource Usage
- Computation scales with literature search depth
- Memory usage proportional to hypothesis count
- API calls for web search (rate-limited)
- LLM tokens for generation and debates

## Examples

### Example 1: Drug Repurposing for AML
**Input**: "Identify existing FDA-approved drugs that could be repurposed for acute myeloid leukemia treatment"

**Output**: Hypothesis proposing KIRA6 (an IRE1α inhibitor) for AML treatment based on:
- Literature showing ER stress in AML cells
- KIRA6's mechanism targeting this pathway
- Experimental protocol for in vitro validation
- IC50 predictions in AML cell lines

### Example 2: Liver Fibrosis Target Discovery
**Input**: "Discover novel epigenetic targets for treating liver fibrosis"

**Output**: Multiple hypotheses identifying specific histone deacetylases and methyltransferases with:
- Mechanistic rationale for anti-fibrotic activity
- Human hepatic organoid experimental protocols
- Literature support from related fibrotic diseases

### Example 3: AMR Mechanism Explanation
**Input**: "Explain how cf-PICIs exist across multiple bacterial species"

**Output**: Hypothesis proposing cf-PICI interaction with diverse phage tails:
- Mechanism for expanded host range
- Evolutionary advantages explained
- Experimental validation approach
- Predictions for specific bacterial species

## Safety Considerations

1. All generated hypotheses undergo initial safety screening
2. Experimental protocols include safety warnings
3. Potentially dangerous research directions are flagged
4. Ethical considerations are embedded in all outputs
5. Dual-use research concerns trigger additional review

## Natural Language Examples

### Scientist Input
"I want to understand why certain cancer cells become resistant to immunotherapy. Focus on metabolic changes that might be involved."

### Generation Agent Process
1. Searches literature on immunotherapy resistance
2. Identifies metabolic pathways altered in resistant cells
3. Conducts debate on competing mechanisms
4. Generates hypothesis about specific metabolite accumulation
5. Designs experimental protocol using patient-derived samples
6. Outputs structured hypothesis with literature support

### Output Summary
"Hypothesis: Resistant cancer cells upregulate tryptophan metabolism, producing kynurenine that creates an immunosuppressive microenvironment. This can be validated by measuring metabolite levels in resistant vs. sensitive tumors and testing IDO inhibitors to restore immunotherapy response."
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

Generated at: Thu Oct 16 23:46:31 CDT 2025
Task: Phase 16: Phase 16b: CLI Interface (Typer) - 36 tasks (Implement hypotheses submit command (custom hypothesis), ...)
Selected specifications:        8 of       32 total

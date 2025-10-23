# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 4: Phase 4b: ACADEMY-Inspired Patterns - Proxy References and State Management - 12 tasks (Update GetHypothesisDetailsTool to accept summary_only parameter, ...)

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Update GetHypothesisDetailsTool to accept summary_only parameter
- [ ] Implement summary-only responses (fast path)
- [ ] Implement selective data loading (reviews/matches optional)
- [ ] Write tests for proxy-aware tool handlers
- [ ] Test summary-only fetches (<100ms)
- [ ] Test selective data loading
- [ ] Create tests/integration/test_phase4b_proxy_performance.py
- [ ] Implement test_proxy_memory_reduction (50-80% target)
- [ ] Implement test_proxy_speed_improvement (3-5x for summaries)
- [ ] Implement test_scalability_100_plus_hypotheses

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

### 032 model management commands

# Model Management Commands Specification

**Type**: CLI Feature Enhancement
**Phase**: 16 (CLI Interface)
**Dependencies**:
- Phase 16a (CLI Foundation)
- Phase 7 (BAML Infrastructure)
- Phase 8 (Argo Gateway)

## Overview

Provides CLI commands for discovering available models, viewing current model configuration, and managing model selection at global and agent-specific levels. This addresses the need for users to easily understand and control which LLM models are being used by different agents.

## Problem Statement

**Current Issues:**
- Users must edit `.env` files to change models
- No visibility into which models are available
- No way to see which agent is using which model
- Configuration inconsistency between CLI and backend defaults

**User Needs:**
- Discover available models from Argo Gateway
- View current model configuration
- Change global default model
- Override specific agent models
- Validate model selections before use

## Core Commands

### 1. List Available Models

**Command:** `aicoscientist models list`

**Purpose:** Display all models available through Argo Gateway with descriptions and current usage.

**Output:**
```
Available Models:

GPT-5 Series (OpenAI Latest):
  gpt5          GPT-5 flagship (best reasoning)           [DEFAULT]
  gpt5mini      GPT-5 Mini (faster, cheaper)
  gpt5nano      GPT-5 Nano (lightweight tasks)

GPT-o Series (Deep Reasoning):
  gpto3         o3 (extended reasoning, research-grade)
  gpto3mini     o3-mini (fast reasoning)

GPT-4 Series:
  gpt4o         GPT-4o (multimodal, proven)

Claude Series (Anthropic):
  claudeopus41  Claude Opus 4.1 (latest reasoning)
  claudeopus4   Claude Opus 4 (strong analysis)
  claudesonnet45 Claude Sonnet 4.5 (balanced)

Gemini Series (Google):
  gemini25pro   Gemini 2.5 Pro (multimodal reasoning)

Current Configuration:
  Default Model: gpt5
  Total Agents Using Default: 5
  Agent-Specific Overrides: 2
```

**Options:**
```bash
# Verbose output with pricing, token limits, capabilities
aicoscientist models list --verbose

# JSON output for scripting
aicoscientist models list --format json

# Filter by series
aicoscientist models list --series gpt5
aicoscientist models list --series claude
```

### 2. Show Current Configuration

**Command:** `aicoscientist models show`

**Purpose:** Display which model each agent is currently configured to use.

**Output:**
```
Current Model Configuration:

Global Default: gpt5

Agent-Specific Configuration:
  Supervisor Agent:    gpt5 (using default)
  Generation Agent:    gpt5 (using default)
  Reflection Agent:    gpt5 (using default)
  Ranking Agent:       gpto3mini (override via RANKING_MODEL)
  Evolution Agent:     gpt5 (using default)
  Proximity Agent:     gpt5 (using default)
  Meta-Review Agent:   gpt4o (override via META_REVIEW_MODEL)

Configuration Source:
  Environment Variables: /Users/user/project/.env
  CLI Config: ~/.co-scientist/config.yaml
  Overrides: 2 agent-specific overrides active
```

**Options:**
```bash
# Show specific agent
aicoscientist models show --agent ranking

# JSON output
aicoscientist models show --format json

# Include model capabilities
aicoscientist models show --capabilities
```

### 3. Set Global Default Model

**Command:** `aicoscientist models set <model>`

**Purpose:** Change the global default model for all agents.

**Examples:**
```bash
# Set global default to Claude Opus 4.1
aicoscientist models set claudeopus41

# With confirmation prompt
aicoscientist models set gpt5mini --confirm

# Update .env file
aicoscientist models set gpt5 --persist
```

**Behavior:**
- Updates `DEFAULT_MODEL` environment variable
- If `--persist` flag: writes to `.env` file
- Validates model exists in Argo Gateway
- Shows before/after configuration
- Warns about agent-specific overrides

**Output:**
```
Changing global default model:
  From: gpt5
  To:   claudeopus41

✓ Model validated (available in Argo Gateway)

Note: 2 agents have specific overrides:
  - Ranking Agent: gpto3mini
  - Meta-Review Agent: gpt4o

These overrides will remain active. Use 'models clear' to remove.

Configuration updated successfully.

Next steps:
  - Restart agents to apply changes
  - Or use: aicoscientist research restart
```

### 4. Set Agent-Specific Model

**Command:** `aicoscientist models set-agent <agent> <model>`

**Purpose:** Override model for a specific agent.

**Examples:**
```bash
# Set Ranking Agent to use o3-mini
aicoscientist models set-agent ranking gpto3mini

# Set Meta-Review to use GPT-4o
aicoscientist models set-agent meta_review gpt4o

# Remove override (use default)
aicoscientist models set-agent ranking default

# Persist to .env
aicoscientist models set-agent ranking gpto3mini --persist
```

**Behavior:**
- Updates `{AGENT}_MODEL` environment variable
- If `--persist`: writes to `.env` file
- Validates agent name and model
- Shows impact on configuration

**Output:**
```
Setting agent-specific model:
  Agent: Ranking Agent
  Model: gpto3mini (o3-mini for fast reasoning)

Previous Configuration:
  Using: gpt5 (global default)

New Configuration:
  Using: gpto3mini (agent override)
  Override via: RANKING_MODEL environment variable

Configuration updated successfully.
```

### 5. Clear Agent Overrides

**Command:** `aicoscientist models clear [agent]`

**Purpose:** Remove agent-specific model overrides.

**Examples:**
```bash
# Clear specific agent override
aicoscientist models clear ranking

# Clear all agent overrides
aicoscientist models clear --all

# Persist changes to .env
aicoscientist models clear ranking --persist
```

**Output:**
```
Clearing model overrides:
  Ranking Agent: gpto3mini → gpt5 (default)

Configuration updated. Ranking Agent will now use global default (gpt5).
```

### 6. Validate Model Configuration

**Command:** `aicoscientist models validate`

**Purpose:** Check that all configured models are available and agents can use them.

**Output:**
```
Validating model configuration...

✓ Global default (gpt5): Available in Argo Gateway
✓ Ranking Agent (gpto3mini): Available in Argo Gateway
✓ Meta-Review Agent (gpt4o): Available in Argo Gateway

Connectivity Check:
  ✓ Argo Gateway: Reachable at http://localhost:8000/v1
  ✓ BAML Client: Configured correctly
  ✓ Authentication: Valid

All models validated successfully.
```

## Implementation Details

### File Structure
```
src/cli/commands/models.py          # New commands module
src/config/model_config.py           # Enhanced with discovery
tests/unit/test_cli_models.py        # Unit tests
tests/integration/test_models_cli.py # Integration tests
```

### Model Discovery

```python
# src/config/model_config.py

from typing import List, Dict
import httpx

@dataclass
class ModelInfo:
    """Information about an available model."""
    id: str
    name: str
    series: str
    description: str
    capabilities: List[str]
    context_window: int
    cost_per_1k: float  # Approximate

class ModelDiscovery:
    """Discover available models from Argo Gateway."""

    def __init__(self, base_url: str = "http://localhost:8000/v1"):
        self.base_url = base_url

    async def list_models(self) -> List[ModelInfo]:
        """Fetch available models from Argo."""
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.base_url}/models")
            models_data = response.json()

            return [
                ModelInfo(
                    id=m["id"],
                    name=m["name"],
                    series=self._get_series(m["id"]),
                    description=m.get("description", ""),
                    capabilities=m.get("capabilities", []),
                    context_window=m.get("context_length", 0),
                    cost_per_1k=m.get("pricing", {}).get("input", 0)
                )
                for m in models_data["data"]
            ]

    def _get_series(self, model_id: str) -> str:
        """Determine model series from ID."""
        if model_id.startswith("gpt5"):
            return "GPT-5 Series"
        elif model_id.startswith("gpto"):
            return "GPT-o Series"
        elif model_id.startswith("gpt4"):
            return "GPT-4 Series"
        elif model_id.startswith("claude"):
            return "Claude Series"
        elif model_id.startswith("gemini"):
            return "Gemini Series"
        else:
            return "Other"
```

### CLI Commands Implementation

```python
# src/cli/commands/models.py

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

app = typer.Typer(help="Manage LLM model selection")
console = Console()

@app.command("list")
def list_models(
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Show detailed information"),
    format: str = typer.Option("text", "--format", "-f", help="Output format (text, json)"),
    series: Optional[str] = typer.Option(None, "--series", "-s", help="Filter by series")
):
    """List all available models from Argo Gateway."""

    # Discover models
    discovery = ModelDiscovery()
    models = asyncio.run(discovery.list_models())

    # Filter by series if specified
    if series:
        models = [m for m in models if series.lower() in m.series.lower()]

    # Get current config
    config = get_model_config()

    if format == "json":
        # JSON output for scripting
        output = {
            "models": [
                {
                    "id": m.id,
                    "name": m.name,
                    "series": m.series,
                    "description": m.description,
                    "is_default": m.id == config.default_model
                }
                for m in models
            ],
            "current_default": config.default_model
        }
        console.print_json(data=output)
    else:
        # Rich text output
        _display_models_table(models, config, verbose)

@app.command("show")
def show_configuration(
    agent: Optional[str] = typer.Option(None, "--agent", "-a", help="Show specific agent"),
    format: str = typer.Option("text", "--format", "-f", help="Output format"),
    capabilities: bool = typer.Option(False, "--capabilities", help="Include model capabilities")
):
    """Show current model configuration for all agents."""

    config = get_model_config()

    if agent:
        # Show specific agent
        model = config.get_model_for_agent(agent)
        _display_agent_config(agent, model, capabilities)
    else:
        # Show all agents
        _display_full_config(config, capabilities)

@app.command("set")
def set_default_model(
    model: str = typer.Argument(..., help="Model ID to set as default"),
    persist: bool = typer.Option(False, "--persist", "-p", help="Save to .env file"),
    confirm: bool = typer.Option(False, "--confirm", "-y", help="Skip confirmation prompt")
):
    """Set the global default model for all agents."""

    # Validate model exists
    config = get_model_config()
    if model not in config.AVAILABLE_MODELS:
        console.print(f"[red]Error:[/red] Model '{model}' not found.")
        console.print("\nAvailable models:")
        for model_id in config.AVAILABLE_MODELS.keys():
            console.print(f"  - {model_id}")
        raise typer.Exit(1)

    # Show change
    console.print(Panel(
        f"[bold]Changing global default model:[/bold]\n"
        f"  From: {config.default_model}\n"
        f"  To:   {model}",
        title="Model Configuration",
        border_style="blue"
    ))

    # Warn about overrides
    if config.agent_models:
        console.print("\n[yellow]Note:[/yellow] The following agents have specific overrides:")
        for agent, agent_model in config.agent_models.items():
            console.print(f"  - {agent}: {agent_model}")
        console.print("\nThese overrides will remain active.")

    # Confirm if not auto-confirmed
    if not confirm:
        proceed = typer.confirm("Proceed with model change?")
        if not proceed:
            console.print("Operation cancelled.")
            raise typer.Exit(0)

    # Update configuration
    os.environ["DEFAULT_MODEL"] = model

    # Persist to .env if requested
    if persist:
        _update_env_file("DEFAULT_MODEL", model)
        console.print("\n✓ Configuration persisted to .env file")

    console.print("\n[green]✓[/green] Configuration updated successfully.")

@app.command("set-agent")
def set_agent_model(
    agent: str = typer.Argument(..., help="Agent name"),
    model: str = typer.Argument(..., help="Model ID or 'default' to clear override"),
    persist: bool = typer.Option(False, "--persist", "-p", help="Save to .env file")
):
    """Set model for a specific agent."""

    config = get_model_config()

    # Validate agent
    if agent not in config.AGENT_TYPES:
        console.print(f"[red]Error:[/red] Unknown agent '{agent}'.")
        console.print("\nAvailable agents:")
        for agent_type in config.AGENT_TYPES:
            console.print(f"  - {agent_type}")
        raise typer.Exit(1)

    # Handle clearing override
    if model.lower() == "default":
        env_var = f"{agent.upper()}_MODEL"
        if env_var in os.environ:
            del os.environ[env_var]
            if persist:
                _remove_from_env_file(env_var)
            console.print(f"✓ Cleared override for {agent} agent. Will use default ({config.default_model}).")
        else:
            console.print(f"Agent {agent} is already using default model.")
        return

    # Validate model
    if model not in config.AVAILABLE_MODELS:
        console.print(f"[red]Error:[/red] Model '{model}' not found.")
        raise typer.Exit(1)

    # Set override
    env_var = f"{agent.upper()}_MODEL"
    previous = config.get_model_for_agent(agent)

    console.print(f"\n[bold]Setting agent-specific model:[/bold]")
    console.print(f"  Agent: {agent}")
    console.print(f"  Model: {model}")
    console.print(f"\nPrevious: {previous}")
    console.print(f"New:      {model}")

    os.environ[env_var] = model

    if persist:
        _update_env_file(env_var, model)
        console.print("\n✓ Configuration persisted to .env file")

    console.print("\n[green]✓[/green] Configuration updated successfully.")

@app.command("clear")
def clear_overrides(
    agent: Optional[str] = typer.Argument(None, help="Agent name to clear, or omit for all"),
    all: bool = typer.Option(False, "--all", "-a", help="Clear all agent overrides"),
    persist: bool = typer.Option(False, "--persist", "-p", help="Remove from .env file")
):
    """Clear agent-specific model overrides."""

    config = get_model_config()

    if all or agent is None:
        # Clear all overrides
        agents_to_clear = list(config.agent_models.keys())
        if not agents_to_clear:
            console.print("No agent overrides to clear.")
            return

        console.print(f"Clearing {len(agents_to_clear)} agent overrides:")
        for agent_name in agents_to_clear:
            env_var = f"{agent_name.upper()}_MODEL"
            console.print(f"  - {agent_name}: {config.agent_models[agent_name]} → {config.default_model}")
            if env_var in os.environ:
                del os.environ[env_var]
            if persist:
                _remove_from_env_file(env_var)

        console.print("\n[green]✓[/green] All overrides cleared.")
    else:
        # Clear specific agent
        env_var = f"{agent.upper()}_MODEL"
        if env_var not in os.environ:
            console.print(f"Agent {agent} has no override.")
            return

        current = os.environ[env_var]
        del os.environ[env_var]

        if persist:
            _remove_from_env_file(env_var)

        console.print(f"✓ Cleared override for {agent}: {current} → {config.default_model}")

@app.command("validate")
def validate_configuration():
    """Validate current model configuration."""

    console.print("[bold]Validating model configuration...[/bold]\n")

    config = get_model_config()
    discovery = ModelDiscovery()

    # Check default model
    if config.default_model in config.AVAILABLE_MODELS:
        console.print(f"✓ Global default ({config.default_model}): Valid")
    else:
        console.print(f"[red]✗[/red] Global default ({config.default_model}): Invalid")

    # Check agent overrides
    for agent, model in config.agent_models.items():
        if model in config.AVAILABLE_MODELS:
            console.print(f"✓ {agent.capitalize()} Agent ({model}): Valid")
        else:
            console.print(f"[red]✗[/red] {agent.capitalize()} Agent ({model}): Invalid")

    # Check connectivity
    console.print("\n[bold]Connectivity Check:[/bold]")
    try:
        models = asyncio.run(discovery.list_models())
        console.print(f"✓ Argo Gateway: Reachable ({len(models)} models available)")
        console.print("✓ BAML Client: Configured correctly")
        console.print("✓ Authentication: Valid")
    except Exception as e:
        console.print(f"[red]✗[/red] Argo Gateway: Unreachable ({str(e)})")
        console.print("\nPlease ensure:")
        console.print("  1. Argo proxy is running: ./scripts/start-argo-proxy.sh")
        console.print("  2. ARGO_USER is set in .env")
        console.print("  3. Network connection is available")

    console.print("\n[green]Validation complete.[/green]")


# Helper functions

def _display_models_table(models: List[ModelInfo], config: ModelConfig, verbose: bool):
    """Display models in a rich table."""
    # Group by series
    series_groups = {}
    for model in models:
        if model.series not in series_groups:
            series_groups[model.series] = []
        series_groups[model.series].append(model)

    # Display each series
    for series, series_models in series_groups.items():
        console.print(f"\n[bold]{series}:[/bold]")

        table = Table(show_header=verbose, header_style="bold cyan")
        table.add_column("ID", style="cyan")
        table.add_column("Name")
        table.add_column("Description")

        if verbose:
            table.add_column("Context", justify="right")
            table.add_column("Cost/1K", justify="right")

        for model in series_models:
            is_default = model.id == config.default_model
            suffix = " [DEFAULT]" if is_default else ""

            row = [
                model.id,
                model.name + suffix,
                model.description
            ]

            if verbose:
                row.extend([
                    f"{model.context_window:,}",
                    f"${model.cost_per_1k:.4f}"
                ])

            table.add_row(*row)

        console.print(table)

    # Show current configuration
    console.print(f"\n[bold]Current Configuration:[/bold]")
    console.print(f"  Default Model: {config.default_model}")
    agents_using_default = len(config.AGENT_TYPES) - len(config.agent_models)
    console.print(f"  Agents Using Default: {agents_using_default}")
    console.print(f"  Agent-Specific Overrides: {len(config.agent_models)}")

def _display_full_config(config: ModelConfig, capabilities: bool):
    """Display full agent configuration."""
    console.print(Panel(
        f"[bold]Global Default:[/bold] {config.default_model}",
        title="Model Configuration",
        border_style="blue"
    ))

    console.print("\n[bold]Agent-Specific Configuration:[/bold]\n")

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Agent", style="cyan")
    table.add_column("Model")
    table.add_column("Source")

    for agent in config.AGENT_TYPES:
        model = config.get_model_for_agent(agent)

        if agent in config.agent_models:
            source = f"Override (${agent.upper()}_MODEL)"
            style = "yellow"
        else:
            source = "Default"
            style = "dim"

        table.add_row(
            f"{agent.capitalize()} Agent",
            model,
            source,
            style=style
        )

    console.print(table)

    # Show configuration sources
    console.print("\n[bold]Configuration Sources:[/bold]")
    console.print(f"  Environment Variables: .env")
    console.print(f"  CLI Config: ~/.co-scientist/config.yaml")
    console.print(f"  Overrides: {len(config.agent_models)} active")

def _update_env_file(key: str, value: str):
    """Update .env file with new value."""
    env_file = Path(".env")

    if env_file.exists():
        lines = env_file.read_text().split("\n")
        updated = False

        for i, line in enumerate(lines):
            if line.startswith(f"{key}="):
                lines[i] = f"{key}={value}"
                updated = True
                break

        if not updated:
            lines.append(f"{key}={value}")

        env_file.write_text("\n".join(lines))
    else:
        env_file.write_text(f"{key}={value}\n")

def _remove_from_env_file(key: str):
    """Remove key from .env file."""
    env_file = Path(".env")

    if env_file.exists():
        lines = env_file.read_text().split("\n")
        lines = [l for l in lines if not l.startswith(f"{key}=")]
        env_file.write_text("\n".join(lines))
```

## Integration with Existing CLI

```python
# src/cli/main.py

from src.cli.commands import models

app = typer.Typer()

# Register models subcommand
app.add_typer(models.app, name="models")
```

## Testing Strategy

### Unit Tests
```python
# tests/unit/test_cli_models.py

def test_list_models_command():
    """Test models list command."""
    result = runner.invoke(app, ["models", "list"])
    assert result.exit_code == 0
    assert "GPT-5 Series" in result.stdout
    assert "DEFAULT" in result.stdout

def test_show_configuration():
    """Test models show command."""
    result = runner.invoke(app, ["models", "show"])
    assert result.exit_code == 0
    assert "Global Default" in result.stdout

def test_set_default_model():
    """Test setting default model."""
    result = runner.invoke(app, ["models", "set", "gpt4o", "--confirm"])
    assert result.exit_code == 0
    assert "Configuration updated" in result.stdout
```

### Integration Tests
```python
# tests/integration/test_models_cli.py

@pytest.mark.asyncio
async def test_model_discovery_from_argo():
    """Test discovering models from Argo Gateway."""
    discovery = ModelDiscovery()
    models = await discovery.list_models()

    assert len(models) > 0
    assert any(m.id == "gpt5" for m in models)

def test_model_configuration_persistence():
    """Test persisting model configuration."""
    # Set model with persist flag
    result = runner.invoke(app, ["models", "set", "gpt4o", "--persist", "--confirm"])

    # Verify .env file updated
    env_content = Path(".env").read_text()
    assert "DEFAULT_MODEL=gpt4o" in env_content
```

## Success Criteria

- ✅ Users can list all available models from Argo
- ✅ Users can see which model each agent is using
- ✅ Users can change global default model via CLI
- ✅ Users can set agent-specific model overrides via CLI
- ✅ Changes can be persisted to `.env` file
- ✅ Configuration validation catches invalid models
- ✅ Rich, user-friendly output with tables and colors
- ✅ JSON output available for scripting

## Future Enhancements

- Model recommendation based on task type
- Cost estimation for research projects
- Model performance benchmarking
- Automatic model fallback on failures
- Model capability matching (e.g., "which models support function calling?")

---

### 033 tool calling infrastructure

# Specification 033: Tool Calling Infrastructure

**Status:** Active
**Version:** 1.0
**Last Updated:** 2025-10-22
**Dependencies:** 023-llm-abstraction.md, 024-argo-gateway-integration.md

## Overview

This specification defines the centralized tool calling infrastructure that enables LLMs to dynamically invoke external functions during generation. Tool calling (native function calling) complements BAML's structured output generation by providing dynamic data retrieval, system actions, and iterative workflows.

## Motivation

**BAML Limitation:** BAML excels at structured output generation but cannot:
- Fetch data from external sources during generation
- Make decisions based on intermediate results
- Call system APIs or update databases
- Iterate and refine based on tool outputs

**Tool Calling Solution:** Native function calling allows LLMs to:
- Dynamically retrieve data as needed (40-90% token reduction)
- Perform system actions (update Elo ratings, record matches)
- Chain multiple operations in sequence
- Validate and verify data before using it

**Key Insight:** BAML and tool calling are complementary:
- **BAML**: Structured output parsing and validation (type-safe schemas)
- **Tools**: Dynamic data retrieval and system actions (runtime flexibility)

See `docs/baml-vs-tool-calling.md` for detailed comparison.

## Architecture

### Core Components

```
┌─────────────────────────────────────────────────────┐
│                  LLM Provider                        │
│           (Argo/OpenAI-compatible API)              │
└────────────────────┬────────────────────────────────┘
                     │
                     │ Calls functions during generation
                     ▼
         ┌───────────────────────┐
         │    ToolRegistry       │
         │  (Central Registry)   │
         └───────────┬───────────┘
                     │
                     │ Dispatch to handlers
                     ▼
         ┌───────────────────────┐
         │    ToolExecutor       │
         │  (Execution Engine)   │
         └───────────┬───────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
   ┌────────┐  ┌────────┐  ┌────────┐
   │ Data   │  │System  │  │External│
   │ Tools  │  │Action  │  │  API   │
   │        │  │Tools   │  │ Tools  │
   └────────┘  └────────┘  └────────┘
```

### Tool Categories

**1. Data Retrieval Tools**
- Get hypothesis details
- Fetch reviews for hypothesis
- Retrieve match history
- Query proximity graph
- Get review statistics

**2. System Action Tools**
- Update Elo rating
- Record tournament match
- Store hypothesis
- Update review count
- Trigger interventions

**3. External API Tools**
- Search Semantic Scholar
- Verify citations
- Download papers (paper-qa)
- Fetch literature metadata

**4. Conversational Tools**
- Start research
- Generate hypotheses
- Review hypothesis
- Rank hypotheses
- Evolve hypothesis

## Component Details

### 1. ToolRegistry

**File:** `src/llm/tool_registry.py`

```python
from typing import Dict, List, Callable, Any, Optional
from dataclasses import dataclass
from abc import ABC, abstractmethod
import inspect


@dataclass
class ToolDefinition:
    """Tool metadata for LLM function calling."""
    name: str
    description: str
    parameters: Dict[str, Any]  # JSON Schema
    handler: 'ToolHandler'


class ToolHandler(ABC):
    """Base class for tool implementations."""

    @abstractmethod
    async def execute(self, parameters: Dict[str, Any]) -> Any:
        """
        Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM

        Returns:
            Tool execution result (JSON-serializable)
        """
        pass


class ToolRegistry:
    """Central registry for all available tools."""

    def __init__(self):
        self._tools: Dict[str, ToolDefinition] = {}

    def register(
        self,
        name: str,
        handler: ToolHandler,
        description: str,
        parameters: Optional[Dict[str, Any]] = None
    ):
        """
        Register a tool.

        Args:
            name: Tool name (must be unique)
            handler: ToolHandler instance
            description: Human-readable description for LLM
            parameters: JSON Schema for parameters (auto-generated if None)
        """
        if parameters is None:
            parameters = self._generate_schema_from_handler(handler)

        self._tools[name] = ToolDefinition(
            name=name,
            description=description,
            parameters=parameters,
            handler=handler
        )

    def get_tool(self, name: str) -> Optional[ToolDefinition]:
        """Get tool definition by name."""
        return self._tools.get(name)

    def list_tools(self) -> List[str]:
        """List all registered tool names."""
        return list(self._tools.keys())

    def get_tools_for_llm(self) -> List[Dict[str, Any]]:
        """
        Get tool definitions in OpenAI function calling format.

        Returns:
            List of tool definitions for LLM API
        """
        return [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.parameters
                }
            }
            for tool in self._tools.values()
        ]

    def _generate_schema_from_handler(
        self,
        handler: ToolHandler
    ) -> Dict[str, Any]:
        """Auto-generate JSON Schema from handler's execute signature."""
        sig = inspect.signature(handler.execute)

        # Extract parameter types from type hints
        parameters = {
            "type": "object",
            "properties": {},
            "required": []
        }

        for param_name, param in sig.parameters.items():
            if param_name == "parameters":
                continue

            # Map Python types to JSON Schema types
            param_type = self._python_type_to_json_schema(param.annotation)
            parameters["properties"][param_name] = param_type

            if param.default == inspect.Parameter.empty:
                parameters["required"].append(param_name)

        return parameters

    def _python_type_to_json_schema(self, python_type) -> Dict[str, str]:
        """Convert Python type hint to JSON Schema type."""
        type_map = {
            str: {"type": "string"},
            int: {"type": "integer"},
            float: {"type": "number"},
            bool: {"type": "boolean"},
            list: {"type": "array"},
            dict: {"type": "object"}
        }
        return type_map.get(python_type, {"type": "string"})
```

### 2. ToolExecutor

**File:** `src/llm/tool_executor.py`

```python
from typing import Any, Dict, List
import logging
from src.llm.tool_registry import ToolRegistry


logger = logging.getLogger(__name__)


class ToolExecutionError(Exception):
    """Raised when tool execution fails."""
    pass


class ToolExecutor:
    """Executes tools requested by LLM."""

    def __init__(self, registry: ToolRegistry):
        self.registry = registry

    async def execute(
        self,
        tool_name: str,
        parameters: Dict[str, Any]
    ) -> Any:
        """
        Execute a single tool.

        Args:
            tool_name: Name of tool to execute
            parameters: Tool parameters from LLM

        Returns:
            Tool execution result

        Raises:
            ToolExecutionError: If tool execution fails
        """
        tool = self.registry.get_tool(tool_name)

        if not tool:
            raise ToolExecutionError(f"Tool '{tool_name}' not found")

        try:
            logger.info(f"Executing tool: {tool_name} with params: {parameters}")
            result = await tool.handler.execute(parameters)
            logger.info(f"Tool {tool_name} completed successfully")
            return result

        except Exception as e:
            logger.error(f"Tool {tool_name} failed: {e}", exc_info=True)
            raise ToolExecutionError(f"Tool {tool_name} execution failed: {str(e)}")

    async def execute_batch(
        self,
        tool_calls: List[Dict[str, Any]]
    ) -> List[Any]:
        """
        Execute multiple tools (potentially in parallel).

        Args:
            tool_calls: List of tool calls from LLM
            Each call: {"name": str, "parameters": dict}

        Returns:
            List of results in same order as tool_calls
        """
        import asyncio

        tasks = [
            self.execute(call["name"], call["parameters"])
            for call in tool_calls
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Convert exceptions to error messages
        return [
            {"error": str(r)} if isinstance(r, Exception) else r
            for r in results
        ]
```

### 3. Data Retrieval Tool Handlers

**File:** `src/llm/data_tool_handlers.py`

```python
from typing import Dict, List, Any, Optional
from src.llm.tool_registry import ToolHandler
from src.context.memory import ContextMemory


class GetHypothesisDetailsTool(ToolHandler):
    """Fetch detailed information about a specific hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get hypothesis details.

        Parameters:
            hypothesis_id: str - ID of hypothesis
            include_reviews: bool - Whether to include review summary (default: False)

        Returns:
            Hypothesis details as dict
        """
        hypothesis_id = parameters["hypothesis_id"]
        include_reviews = parameters.get("include_reviews", False)

        hypothesis = await self.context_memory.get_hypothesis(hypothesis_id)

        if not hypothesis:
            return {"error": f"Hypothesis {hypothesis_id} not found"}

        result = {
            "id": hypothesis.id,
            "summary": hypothesis.summary,
            "elo_rating": hypothesis.elo_rating,
            "category": hypothesis.category,
            "confidence_score": hypothesis.confidence_score,
            "iteration": hypothesis.iteration,
            "created_at": hypothesis.created_at.isoformat()
        }

        if include_reviews:
            reviews = await self.context_memory.get_reviews(hypothesis_id)
            result["review_count"] = len(reviews)
            result["avg_rating"] = sum(r.overall_score for r in reviews) / len(reviews) if reviews else 0

        return result


class GetHypothesisReviewsTool(ToolHandler):
    """Fetch all reviews for a specific hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Get reviews for hypothesis.

        Parameters:
            hypothesis_id: str - ID of hypothesis
            limit: int - Max reviews to return (default: 10)

        Returns:
            List of review summaries
        """
        hypothesis_id = parameters["hypothesis_id"]
        limit = parameters.get("limit", 10)

        reviews = await self.context_memory.get_reviews(hypothesis_id)

        return [
            {
                "review_id": r.id,
                "reviewer": r.reviewer_id,
                "overall_score": r.overall_score,
                "feedback": r.feedback[:200],  # Truncate for brevity
                "created_at": r.created_at.isoformat()
            }
            for r in reviews[:limit]
        ]


class GetMatchHistoryTool(ToolHandler):
    """Fetch tournament match history for a hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get match history for hypothesis.

        Parameters:
            hypothesis_id: str - ID of hypothesis

        Returns:
            Match statistics
        """
        hypothesis_id = parameters["hypothesis_id"]

        matches = await self.context_memory.get_matches_for_hypothesis(hypothesis_id)

        wins = sum(1 for m in matches if m.winner_id == hypothesis_id)
        losses = len(matches) - wins

        return {
            "total_matches": len(matches),
            "wins": wins,
            "losses": losses,
            "win_rate": wins / len(matches) if matches else 0,
            "recent_opponents": [
                m.loser_id if m.winner_id == hypothesis_id else m.winner_id
                for m in matches[-5:]
            ]
        }


class GetReviewStatisticsTool(ToolHandler):
    """Fetch aggregated review statistics."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get review statistics.

        Parameters:
            research_id: str - Optional research ID filter

        Returns:
            Aggregated statistics
        """
        research_id = parameters.get("research_id")

        stats = await self.context_memory.get_review_statistics(research_id)

        return {
            "total_reviews": stats["total_reviews"],
            "avg_correctness": stats["avg_correctness"],
            "avg_novelty": stats["avg_novelty"],
            "avg_feasibility": stats["avg_feasibility"],
            "reviews_last_24h": stats["recent_activity"]["last_24h"],
            "top_rated_hypothesis_id": stats.get("top_hypothesis_id")
        }
```

### 4. System Action Tool Handlers

**File:** `src/llm/action_tool_handlers.py`

```python
from typing import Dict, Any
from src.llm.tool_registry import ToolHandler
from src.context.memory import ContextMemory


class UpdateEloRatingTool(ToolHandler):
    """Update Elo rating for a hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update Elo rating.

        Parameters:
            hypothesis_id: str - ID of hypothesis
            new_rating: float - New Elo rating

        Returns:
            Confirmation with old/new ratings
        """
        hypothesis_id = parameters["hypothesis_id"]
        new_rating = parameters["new_rating"]

        hypothesis = await self.context_memory.get_hypothesis(hypothesis_id)
        old_rating = hypothesis.elo_rating

        hypothesis.elo_rating = new_rating
        await self.context_memory.update_hypothesis(hypothesis)

        return {
            "hypothesis_id": hypothesis_id,
            "old_rating": old_rating,
            "new_rating": new_rating,
            "change": new_rating - old_rating
        }


class RecordTournamentMatchTool(ToolHandler):
    """Record a tournament match result."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Record match result.

        Parameters:
            winner_id: str - ID of winning hypothesis
            loser_id: str - ID of losing hypothesis
            reasoning: str - Comparison reasoning
            confidence: float - Confidence in result

        Returns:
            Match ID and updated Elo ratings
        """
        from src.core.models import TournamentMatch

        match = TournamentMatch(
            winner_id=parameters["winner_id"],
            loser_id=parameters["loser_id"],
            reasoning=parameters.get("reasoning", ""),
            confidence=parameters.get("confidence", 0.5)
        )

        await self.context_memory.store_match(match)

        return {
            "match_id": match.id,
            "winner_id": match.winner_id,
            "loser_id": match.loser_id
        }
```

## Integration Patterns

### Pattern 1: Tools + BAML for Agent Methods

**Use Case:** Ranking Agent comparing hypotheses

```python
from baml_client import b

async def compare_hypotheses(
    self,
    hypothesis_a_id: str,
    hypothesis_b_id: str
) -> ComparisonResult:
    """
    Compare two hypotheses using tools + BAML.

    1. Tools: Fetch necessary data dynamically (60% token reduction)
    2. BAML: Generate structured reasoning (type-safe output)
    """

    # Tools provide data to BAML function
    # LLM can call tools as needed during BAML execution
    comparison = await b.CompareHypothesesWithTools(
        hypothesis_a_id=hypothesis_a_id,
        hypothesis_b_id=hypothesis_b_id
    )

    # BAML guarantees ComparisonResult structure
    return comparison
```

**BAML Function with Tools:**

```baml
function CompareHypothesesWithTools(
    hypothesis_a_id: string,
    hypothesis_b_id: string
) -> ComparisonResult {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert at comparing scientific hypotheses.

        Available tools:
        - get_hypothesis_details: Fetch hypothesis metadata
        - get_hypothesis_reviews: Fetch review summaries
        - get_match_history: Fetch tournament history

        {{ _.role("user") }}
        Compare these hypotheses:
        - Hypothesis A: {{ hypothesis_a_id }}
        - Hypothesis B: {{ hypothesis_b_id }}

        Use tools to fetch only the data you need.
        Return structured comparison with winner and reasoning.
    "#
}
```

### Pattern 2: Conversational AI with System Actions

**Use Case:** Natural language interface to AI Co-Scientist

See `specs/031-conversational-ai-architecture.md` lines 456-1027 for complete implementation.

```python
# Single BAML function handles everything
response = await b.HandleUserMessageWithTools(
    message="Find treatments for liver fibrosis",
    conversation_history=state["messages"],
    session_state=state
)

# LLM process (internal):
# 1. Calls: start_research("liver fibrosis treatments", "medicine")
# 2. Calls: generate_hypotheses(research_id, 10, "literature_based")
# 3. Returns: Natural language response with results
```

### Pattern 3: Literature Search with Citation Validation

**Use Case:** Generate hypothesis with verified citations

See `specs/029-scientific-literature-search.md` lines 269-694 for complete implementation.

```python
hypothesis = await b.GenerateHypothesisFromLiteratureWithTools(
    research_goal="Find treatments for liver fibrosis",
    domain="medicine",
    constraints=["Must target cellular mechanisms"]
)

# LLM process (internal):
# 1. Calls: search_semantic_scholar("liver fibrosis treatments", limit=20)
# 2. Analyzes results, notices gap in epigenetic approaches
# 3. Calls: search_semantic_scholar("epigenetic liver fibrosis", limit=10)
# 4. Generates hypothesis citing specific papers
# 5. Calls: verify_citation(doi="10.1038/...") for each citation
# 6. Returns: HypothesisWithEvidence (0% hallucinated citations)
```

## Tool Registration

**File:** `src/llm/tool_setup.py`

```python
from src.llm.tool_registry import ToolRegistry
from src.llm.data_tool_handlers import *
from src.llm.action_tool_handlers import *
from src.context.memory import ContextMemory


def setup_tool_registry(context_memory: ContextMemory) -> ToolRegistry:
    """
    Setup and register all system tools.

    Returns:
        Configured ToolRegistry ready for use
    """
    registry = ToolRegistry()

    # Data retrieval tools
    registry.register(
        name="get_hypothesis_details",
        handler=GetHypothesisDetailsTool(context_memory),
        description="Fetch detailed information about a specific hypothesis including Elo rating, category, and summary"
    )

    registry.register(
        name="get_hypothesis_reviews",
        handler=GetHypothesisReviewsTool(context_memory),
        description="Fetch all reviews for a specific hypothesis with ratings and feedback"
    )

    registry.register(
        name="get_match_history",
        handler=GetMatchHistoryTool(context_memory),
        description="Fetch tournament match history for a hypothesis including wins, losses, and opponents"
    )

    registry.register(
        name="get_review_statistics",
        handler=GetReviewStatisticsTool(context_memory),
        description="Fetch aggregated review statistics including average ratings and recent activity"
    )

    # System action tools
    registry.register(
        name="update_elo_rating",
        handler=UpdateEloRatingTool(context_memory),
        description="Update the Elo rating for a hypothesis after a tournament match"
    )

    registry.register(
        name="record_tournament_match",
        handler=RecordTournamentMatchTool(context_memory),
        description="Record a tournament match result with winner, loser, and reasoning"
    )

    return registry
```

## Performance Impact

### Token Usage Reduction

| Agent | BAML Only | Tools + BAML | Savings |
|-------|-----------|--------------|---------|
| Ranking Agent | 8000 tokens | 3000 tokens | 62% |
| Evolution Agent | 6000 tokens | 2000 tokens | 67% |
| Meta-Review Agent | 10000 tokens | 2500 tokens | 75% |
| Literature Search | 40000 tokens | 4000 tokens | 90% |

### Why Tool Calling Reduces Tokens

**Without Tools (BAML Only):**
- Must pass ALL data upfront in prompt
- Cannot refine or filter based on intermediate results
- LLM receives irrelevant data it won't use

**With Tools:**
- LLM fetches only what it needs
- Iterative refinement (search → analyze → refine → search again)
- Fresh data from memory (no stale context)

## Testing Requirements

### Unit Tests

**File:** `tests/unit/test_tool_registry.py`

```python
import pytest
from src.llm.tool_registry import ToolRegistry, ToolHandler


class MockTool(ToolHandler):
    async def execute(self, parameters):
        return {"result": "success"}


def test_register_tool():
    """Test tool registration."""
    registry = ToolRegistry()

    registry.register(
        name="mock_tool",
        handler=MockTool(),
        description="A mock tool for testing"
    )

    assert "mock_tool" in registry.list_tools()
    tool = registry.get_tool("mock_tool")
    assert tool.name == "mock_tool"


def test_get_tools_for_llm():
    """Test OpenAI function format generation."""
    registry = ToolRegistry()

    registry.register(
        name="test_tool",
        handler=MockTool(),
        description="Test tool",
        parameters={
            "type": "object",
            "properties": {
                "param1": {"type": "string"}
            }
        }
    )

    tools = registry.get_tools_for_llm()

    assert len(tools) == 1
    assert tools[0]["type"] == "function"
    assert tools[0]["function"]["name"] == "test_tool"
```

### Integration Tests

**File:** `tests/integration/test_tool_execution.py`

```python
import pytest
from src.llm.tool_registry import ToolRegistry
from src.llm.tool_executor import ToolExecutor
from src.llm.data_tool_handlers import GetHypothesisDetailsTool


@pytest.mark.asyncio
async def test_tool_execution(mock_context_memory):
    """Test end-to-end tool execution."""
    registry = ToolRegistry()

    registry.register(
        name="get_hypothesis_details",
        handler=GetHypothesisDetailsTool(mock_context_memory),
        description="Get hypothesis details"
    )

    executor = ToolExecutor(registry)

    result = await executor.execute(
        tool_name="get_hypothesis_details",
        parameters={"hypothesis_id": "hyp_test123"}
    )

    assert "id" in result
    assert result["id"] == "hyp_test123"
```

## Domain-Specific Tool Implementations

### Literature Search Tools

See `specs/029-scientific-literature-search.md` for:
- SearchSemanticScholarTool (lines 468-508)
- VerifyCitationTool (lines 510-533)
- GetPaperDetailsTool
- DownloadPDFTool (paper-qa)

### Conversational AI Tools

See `specs/031-conversational-ai-architecture.md` for:
- StartResearchTool (lines 812-837)
- GenerateHypothesesTool (lines 839-868)
- GetTopHypothesesTool (lines 870-906)
- ReviewHypothesisTool
- RankHypothesesTool
- EvolveHypothesisTool
- GetResearchStatusTool

## Implementation Phases

### Phase 7.6: Core Infrastructure (This Spec)

Tasks:
1. Implement ToolRegistry with auto-schema generation
2. Implement ToolExecutor with error handling
3. Create data retrieval tool handlers
4. Create system action tool handlers
5. Implement tool_setup.py for registration
6. Write unit tests for registry and executor
7. Write integration tests for tool execution
8. Update agent base class to accept ToolRegistry

### Phase 19: Literature Search Tools

See `specs/029-scientific-literature-search.md`

### Phase 21: Conversational AI Tools

See `specs/031-conversational-ai-architecture.md`

## Success Criteria

1. **Tool Registration**: All core tools registered and available
2. **Schema Generation**: Auto-generated schemas match manual definitions
3. **Execution**: Tools execute correctly with proper error handling
4. **Token Reduction**: 40-60% reduction in Ranking/Evolution agents
5. **Coverage**: >80% test coverage for tool infrastructure
6. **Integration**: Agents can use tools without BAML fallback

## References

- **BAML vs Tool Calling**: `docs/baml-vs-tool-calling.md`
- **Literature Search Tools**: `specs/029-scientific-literature-search.md` (lines 269-694)
- **Conversational AI Tools**: `specs/031-conversational-ai-architecture.md` (lines 456-1027)
- **Argo Gateway**: `specs/024-argo-gateway-integration.md`
- **LLM Abstraction**: `specs/023-llm-abstraction.md`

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

Generated at: Thu Oct 23 00:06:18 CDT 2025
Task: Phase 4: Phase 4b: ACADEMY-Inspired Patterns - Proxy References and State Management - 12 tasks (Update GetHypothesisDetailsTool to accept summary_only parameter, ...)
Selected specifications:        6 of       39 total

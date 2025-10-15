# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 15: Phase 15 Integration Tests - 9 tasks (Create tests/integration/test_phase15_meta_review_agent.py, ...)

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
---

### 004 multi agent architecture

# Multi-Agent Architecture Specification

**Type**: System Architecture Pattern  
**Interactions**: All Agents, Context Memory, Task Queue, External Tools

## Prerequisites
- Read: System Overview Specification
- Read: Core Principles Specification  
- Read: Research Workflow Specification

## Purpose

This specification defines the collaborative architecture pattern that enables seven specialized agents to work together asynchronously to achieve scientific hypothesis generation and refinement. The architecture emphasizes loose coupling, scalability, and continuous improvement without traditional machine learning techniques.

## Architecture Components

### Agent Types

The system includes seven distinct agent types, each with specialized responsibilities:

1. **Supervisor Agent**: Central orchestrator and resource manager
2. **Generation Agent**: Hypothesis creator
3. **Reflection Agent**: Scientific peer reviewer
4. **Ranking Agent**: Tournament organizer and evaluator
5. **Evolution Agent**: Hypothesis refiner
6. **Proximity Agent**: Similarity calculator
7. **Meta-Review Agent**: Pattern synthesizer and feedback provider

### Collaboration Model

The multi-agent system operates on these principles:

- **No Direct Communication**: Agents never communicate directly with each other
- **Supervisor-Mediated**: All agent interactions occur through the Supervisor
- **Shared State**: Agents access common state through Context Memory
- **Asynchronous Execution**: Agents operate independently on assigned tasks
- **Queue-Based**: Tasks distributed via centralized task queue

## Behavioral Patterns

### Task Distribution Pattern

The Supervisor Agent manages work distribution:

1. **Task Creation**: Research goals parsed into discrete tasks
2. **Queue Management**: Tasks placed in priority queue
3. **Worker Assignment**: Available workers receive tasks from queue
4. **Result Collection**: Completed work stored in Context Memory
5. **Progress Monitoring**: System statistics guide resource allocation

### Information Flow Pattern

Information flows through the system in defined pathways:

```
Research Goal → Supervisor → Task Queue → Worker Process → Agent
                    ↑                           ↓
                    └──── Context Memory ←──────┘
```

### Feedback Loop Pattern

The Meta-Review Agent enables system-wide learning:

1. **Pattern Recognition**: Analyzes outputs across all agents
2. **Feedback Generation**: Creates actionable insights
3. **Prompt Enhancement**: Feedback appended to agent prompts
4. **No Backpropagation**: Improvement without model retraining

## Agent Interaction Protocols

### Supervisor-to-Agent Protocol

The Supervisor communicates with agents through:
- **Task Assignment**: Specific work items with parameters
- **Resource Allocation**: Computational budget for tasks
- **Priority Indication**: Task urgency and importance
- **Termination Signals**: When to stop processing

### Agent-to-Context Memory Protocol

Agents interact with shared state by:
- **Reading**: Accessing prior results and system state
- **Writing**: Storing outputs and intermediate results
- **Querying**: Searching for relevant prior work
- **Updating**: Modifying progress indicators

### Tool Access Protocol

Agents access external resources through:
- **Web Search**: Literature and knowledge retrieval
- **Specialized Models**: Domain-specific AI tools
- **Databases**: Scientific data repositories
- **Computation Services**: Resource-intensive calculations

## Scalability Behaviors

The architecture scales through:

### Horizontal Scaling
- **Multiple Workers**: Parallel task execution
- **Dynamic Allocation**: Workers added based on load
- **Queue Depth Monitoring**: Automatic scaling triggers
- **Resource Balancing**: Fair distribution across workers

### Vertical Scaling
- **Compute Budget**: More resources for complex tasks
- **Tournament Depth**: Extended debates for top hypotheses
- **Review Iterations**: Additional passes for critical ideas
- **Evolution Rounds**: More refinement for promising concepts

## Resilience Behaviors

The system maintains operation through:

### Failure Handling
- **Task Retry**: Failed tasks return to queue
- **State Persistence**: Context Memory enables recovery
- **Graceful Degradation**: System continues with reduced capacity
- **Isolation**: Agent failures don't cascade

### Progress Preservation
- **Checkpoint Storage**: Regular state snapshots
- **Incremental Progress**: Partial results saved
- **Restart Capability**: Resume from last checkpoint
- **No Work Loss**: Completed tasks always preserved

## Coordination Examples

### Example 1: Initial Hypothesis Generation

1. **Supervisor** receives research goal: "Find novel AML drug targets"
2. **Supervisor** creates generation task with parameters
3. **Generation Agent** assigned to worker process
4. **Generation Agent** queries Context Memory for prior work
5. **Generation Agent** uses web search for literature
6. **Generation Agent** produces 20 hypothesis candidates
7. **Results** stored in Context Memory
8. **Supervisor** creates reflection tasks for each hypothesis

### Example 2: Tournament-Based Ranking

1. **Proximity Agent** computes similarity matrix for 50 hypotheses
2. **Supervisor** uses matrix to create tournament brackets
3. **Multiple Ranking Agents** assigned pairwise comparisons
4. **Parallel execution** of tournament matches
5. **Results** aggregated in Context Memory
6. **Elo ratings** updated after each match
7. **Supervisor** schedules detailed debates for top 10

### Example 3: Meta-Review Feedback Loop

1. **Meta-Review Agent** analyzes 100+ completed reviews
2. **Pattern identified**: "Hypotheses lack mechanistic detail"
3. **Feedback generated**: Specific improvement suggestions
4. **Supervisor** updates Generation Agent prompts
5. **Next generation** produces more detailed hypotheses
6. **System improvement** without retraining

## System Invariants

The architecture maintains these properties:

1. **Agent Independence**: No agent depends on another's internal state
2. **Eventual Consistency**: All agents see same Context Memory state
3. **Progress Guarantee**: System always moves toward completion
4. **Resource Fairness**: All agents receive necessary compute
5. **Transparency**: All decisions traceable through Context Memory

## Integration Points

The architecture provides interfaces for:

### External Systems
- **Tool APIs**: Standardized access to external resources
- **Data Sources**: Scientific database connections
- **Compute Resources**: Cloud or cluster integration
- **Monitoring**: Observability and metrics export

### Human Interaction
- **Goal Specification**: Natural language research objectives
- **Manual Review**: Expert hypothesis evaluation
- **Idea Injection**: Adding human-generated hypotheses
- **Progress Monitoring**: Real-time system observation

## Performance Characteristics

The architecture exhibits:

- **Linear Scalability**: Performance scales with workers
- **Bounded Latency**: Task completion within time limits
- **Efficient Queuing**: Minimal task waiting time
- **Adaptive Throughput**: Adjusts to workload variations

## Boundary Conditions

The architecture operates within:

- **Worker Limits**: Maximum concurrent processes
- **Memory Constraints**: Context Memory size bounds
- **API Rate Limits**: External tool access restrictions
- **Compute Budget**: Total resource allocation

These boundaries ensure predictable system behavior while maintaining flexibility for diverse research tasks.
---

### 025 deployment patterns

# Deployment Patterns Specification

**Type**: Infrastructure Component  
**Interactions**: Supervisor Agent, Worker Processes, Context Memory, All Specialized Agents

## Prerequisites
- Read: Supervisor Agent Specification (005-supervisor-agent.md)
- Read: Task Queue Behavior Specification (006-task-queue-behavior.md)
- Read: LLM Abstraction Specification (023-llm-abstraction.md)
- Read: Argo Gateway Integration Specification (024-argo-gateway-integration.md)
- Understand: Asynchronous task execution concepts
- Understand: Worker pool architectures

## Overview

The Deployment Patterns specification defines how the AI Co-Scientist system scales and manages resources in production environments. It specifies the behaviors for distributing work across computational resources, handling failures, and optimizing performance through dynamic resource allocation.

## Core Behaviors

### 1. Worker Pool Management

The system MUST maintain a pool of worker processes that:
- Execute agent tasks asynchronously
- Scale horizontally based on computational demand
- Operate independently without blocking each other
- Report status and progress to the Supervisor Agent
- Handle failures gracefully with automatic recovery

### 2. Resource Allocation

The system MUST allocate computational resources:
- Dynamically based on task queue depth
- According to agent effectiveness metrics
- With configurable minimum and maximum bounds
- Through continuous monitoring and adjustment
- With priority given to bottleneck agents

### 3. Scaling Patterns

The system MUST support two scaling dimensions:
- **Horizontal Scaling**: Adding more worker processes
- **Vertical Scaling**: Allocating more compute time per task

## Inputs

### Deployment Configuration
```
{
  "worker_pool": {
    "min_workers": integer (1-100),
    "max_workers": integer (1-1000),
    "scale_up_threshold": float (0.0-1.0),
    "scale_down_threshold": float (0.0-1.0),
    "worker_timeout_seconds": integer (60-3600)
  },
  "resource_limits": {
    "max_memory_per_worker_gb": float (1.0-64.0),
    "max_cpu_per_worker": float (0.5-16.0),
    "max_concurrent_llm_calls": integer (1-100)
  },
  "agent_weights": {
    "generation_agent": float (0.0-1.0),
    "reflection_agent": float (0.0-1.0),
    "ranking_agent": float (0.0-1.0),
    "evolution_agent": float (0.0-1.0),
    "proximity_agent": float (0.0-1.0),
    "meta_review_agent": float (0.0-1.0)
  },
  "test_time_compute": {
    "enabled": boolean,
    "min_iterations": integer (1-10),
    "max_iterations": integer (10-1000),
    "improvement_threshold": float (0.001-0.1)
  }
}
```

### Runtime Metrics
```
{
  "queue_depth": {
    "generation_tasks": integer,
    "reflection_tasks": integer,
    "ranking_tasks": integer,
    "evolution_tasks": integer,
    "proximity_tasks": integer,
    "meta_review_tasks": integer
  },
  "worker_status": {
    "active_workers": integer,
    "idle_workers": integer,
    "failed_workers": integer
  },
  "performance_metrics": {
    "avg_task_completion_time_ms": float,
    "tasks_per_second": float,
    "llm_call_latency_ms": float
  }
}
```

## Outputs

### Scaling Decisions
```
{
  "timestamp": ISO-8601 timestamp,
  "decision_type": "scale_up" | "scale_down" | "rebalance" | "maintain",
  "current_workers": integer,
  "target_workers": integer,
  "agent_weight_adjustments": {
    "agent_name": {
      "previous_weight": float,
      "new_weight": float,
      "reason": string
    }
  },
  "resource_allocation": {
    "worker_id": {
      "assigned_agent": string,
      "memory_gb": float,
      "cpu_cores": float
    }
  }
}
```

### System Health Report
```
{
  "timestamp": ISO-8601 timestamp,
  "overall_health": "healthy" | "degraded" | "critical",
  "worker_pool_health": {
    "total_workers": integer,
    "healthy_workers": integer,
    "utilization_percentage": float
  },
  "queue_health": {
    "total_pending_tasks": integer,
    "oldest_task_age_seconds": integer,
    "bottleneck_agent": string | null
  },
  "resource_utilization": {
    "cpu_percentage": float,
    "memory_percentage": float,
    "llm_api_usage_percentage": float
  }
}
```

## Behavioral Contracts

### Worker Process Management

The system MUST:
- Maintain at least `min_workers` processes at all times
- Not exceed `max_workers` even under high load
- Replace failed workers within 30 seconds
- Distribute tasks evenly across available workers
- Prevent task starvation through fair scheduling

The system MUST NOT:
- Allow workers to claim multiple tasks simultaneously
- Lose tasks when workers fail
- Scale beyond resource limits
- Create workers without proper health checks

### Resource Optimization

The system MUST:
- Monitor agent effectiveness continuously
- Adjust agent weights based on performance data
- Allocate more resources to high-performing agents
- Reduce resources for underperforming agents
- Maintain minimum resources for all agent types

The system MUST NOT:
- Completely disable any agent type
- Make drastic weight adjustments (>50% change at once)
- Ignore resource limit constraints
- Optimize for speed over quality

### Test-Time Compute Scaling

The system MUST:
- Increase iterations when quality improvements are detected
- Stop iterations when improvements plateau
- Track cumulative compute time per research goal
- Balance exploration vs exploitation
- Report iteration effectiveness metrics

The system MUST NOT:
- Exceed maximum iteration limits
- Continue iterations without measurable improvement
- Ignore user-specified time constraints

## Interaction Protocols

### With Supervisor Agent

The deployment system:
- Receives task assignment requests
- Reports worker availability
- Provides scaling recommendations
- Accepts weight adjustment commands
- Shares system health metrics

### With Worker Processes

The deployment system:
- Assigns agents to workers
- Monitors worker health
- Handles worker lifecycle (start/stop/restart)
- Collects performance metrics
- Manages work distribution

### With Context Memory

The deployment system:
- Reads agent performance history
- Stores scaling decisions
- Retrieves system state for recovery
- Updates resource utilization logs

## Error Handling

### Worker Failures
- Automatic restart within 30 seconds
- Task reassignment to healthy workers
- State recovery from Context Memory
- Escalation to reduced capacity mode if needed

### Resource Exhaustion
- Gradual degradation rather than complete failure
- Priority-based task scheduling
- Temporary suspension of non-critical agents
- Alert generation for operator intervention

### API Rate Limiting
- Exponential backoff with jitter
- Request distribution across time windows
- Fallback to cached results when available
- Graceful quality degradation

## Examples

### Example 1: Scale-Up Scenario
```
Input: Queue depth increases to 500 generation tasks
Metrics: Current workers: 10, CPU utilization: 85%

Output: Scale up to 20 workers
Decision: Detected high queue depth for generation tasks.
Action: Starting 10 additional workers with generation agent assignment.
```

### Example 2: Agent Weight Adjustment
```
Input: Reflection agent completing tasks 3x faster than others
Metrics: Reflection agent effectiveness score: 0.95

Output: Increase reflection agent weight from 0.15 to 0.25
Decision: High-performing agent identified.
Action: Reallocating resources to maximize system throughput.
```

### Example 3: Test-Time Compute Scaling
```
Input: Hypothesis quality improving with iterations
Metrics: Elo increase per iteration: 0.05

Output: Continue iterations up to maximum
Decision: Significant quality improvements detected.
Action: Extending compute time for current research goal.
```

## Quality Requirements

### Performance
- Worker startup time: < 5 seconds
- Scaling decision latency: < 1 second
- Task assignment overhead: < 100ms
- Health check frequency: Every 10 seconds

### Reliability
- System availability: 99.9%
- Zero task loss during scaling events
- Automatic recovery from worker failures
- Graceful handling of resource constraints

### Observability
- Real-time worker pool status
- Historical scaling decisions
- Agent performance trends
- Resource utilization metrics
- Task completion statistics

## Deployment Modes

### Development Mode
- Fixed small worker pool (2-5 workers)
- Simplified scaling logic
- Verbose logging
- Fast failure recovery

### Production Mode
- Dynamic worker pool (10-1000 workers)
- Full scaling algorithms
- Optimized performance
- Comprehensive monitoring

### Trusted Tester Mode
- Moderate worker pool (5-50 workers)
- Conservative scaling
- Enhanced safety checks
- Detailed audit logging
---

### 005 supervisor agent

# Supervisor Agent Specification

**Type**: Agent  
**Interactions**: All Specialized Agents, Context Memory, Task Queue, Natural Language Interface

## Prerequisites
- Read: System Overview Specification
- Read: Multi-Agent Architecture Specification
- Understand: Task queue and asynchronous execution concepts

## Purpose

The Supervisor Agent serves as the central orchestrator of the AI Co-Scientist system, managing resource allocation, task distribution, and strategic coordination of all specialized agents to achieve research goals efficiently and reliably.

## Core Behaviors

### Task Queue Management

The Supervisor Agent manages all task execution through:

- **Task Creation**: Converts research plans into discrete, executable tasks
- **Queue Prioritization**: Orders tasks based on urgency, dependencies, and strategic importance
- **Worker Assignment**: Matches available workers with queued tasks
- **Progress Tracking**: Monitors task completion and system throughput
- **Queue Optimization**: Adjusts priorities based on system state

### Resource Allocation

The Supervisor Agent distributes computational resources by:

- **Budget Assignment**: Allocates compute time to each task
- **Worker Pool Management**: Maintains optimal number of active workers
- **Dynamic Scaling**: Adjusts resources based on workload
- **Fair Distribution**: Ensures all agents receive necessary resources
- **Cost Monitoring**: Tracks resource consumption against limits

### Strategic Orchestration

The Supervisor Agent coordinates system operations through:

- **Agent Weighting**: Assigns execution probabilities to agents based on effectiveness
- **Statistical Analysis**: Calculates metrics to inform decisions
- **Adaptive Strategy**: Modifies orchestration based on progress
- **Termination Detection**: Recognizes when research goals are achieved
- **Recovery Planning**: Handles failures and system restarts

## Inputs

### Research Plan Configuration
```
ResearchPlan:
  goal: string (natural language research objective)
  constraints: 
    max_hypotheses: integer
    time_limit: duration
    resource_budget: float
  preferences:
    focus_areas: list[string]
    excluded_topics: list[string]
```

### System Feedback
```
SystemMetrics:
  hypothesis_count: integer
  pending_reviews: integer
  tournament_progress: float (0.0-1.0)
  agent_effectiveness: map[agent_name, float]
  resource_utilization: float (0.0-1.0)
```

### Agent Results
```
TaskResult:
  task_id: string
  agent_type: string
  status: enum (completed, failed, timeout)
  output: any (agent-specific)
  resource_consumed: float
  execution_time: duration
```

## Outputs

### Task Assignments
```
TaskAssignment:
  task_id: string
  agent_type: string
  priority: enum (critical, high, normal, low)
  parameters: map[string, any]
  resource_budget: float
  timeout: duration
```

### System State Updates
```
OrchestrationState:
  timestamp: datetime
  active_tasks: list[task_id]
  agent_weights: map[agent_name, float]
  strategic_focus: string
  termination_probability: float
```

### Resource Allocations
```
ResourceAllocation:
  worker_count: integer
  agent_budgets: map[agent_name, float]
  queue_depth_limits: map[priority, integer]
  scaling_directive: enum (scale_up, maintain, scale_down)
```

## Behavioral Contracts

### Task Execution Guarantees

The Supervisor Agent MUST:
- Ensure every created task is eventually assigned or explicitly cancelled
- Prevent task starvation through fair queuing algorithms
- Maintain task ordering constraints and dependencies
- Handle task failures with configurable retry policies
- Complete critical tasks before lower priority work

### Resource Management Rules

The Supervisor Agent MUST:
- Never exceed total resource budget constraints
- Allocate minimum viable resources to each active agent
- Reclaim resources from failed or timed-out tasks
- Balance resource allocation based on measured effectiveness
- Maintain resource reserves for critical operations

### State Persistence Requirements

The Supervisor Agent MUST:
- Write comprehensive state to Context Memory every N minutes
- Include sufficient information for complete system recovery
- Preserve in-flight task state across restarts
- Maintain audit trail of all orchestration decisions
- Enable rollback to previous stable states

## Interaction Protocols

### With Specialized Agents

Communication follows this pattern:

1. **Assignment Phase**
   - Supervisor creates task with specific parameters
   - Task placed in appropriate queue
   - Worker process receives task from queue
   - Agent instantiated with task context

2. **Execution Phase**
   - Agent operates autonomously within budget
   - Progress updates written to Context Memory
   - Resource consumption tracked continuously
   - Timeout enforcement by Supervisor

3. **Completion Phase**
   - Agent returns results to Context Memory
   - Supervisor notified of task completion
   - Resources reclaimed and reallocated
   - Follow-up tasks created if needed

### With Context Memory

The Supervisor Agent uses Context Memory for:

- **Statistical Monitoring**: Regular calculation and storage of system metrics
- **Decision History**: Recording rationale for orchestration choices
- **Recovery State**: Snapshots enabling restart from any point
- **Feedback Integration**: Accessing Meta-Review Agent insights

### With Task Queue

Queue operations include:

- **Enqueue**: Adding tasks with priority and metadata
- **Dequeue**: Retrieving highest priority available task
- **Requeue**: Returning failed tasks with updated priority
- **Query**: Examining queue state for planning
- **Purge**: Removing obsolete or cancelled tasks

## Decision-Making Behaviors

### Agent Selection Strategy

The Supervisor determines which agents to activate based on:

1. **Current System State**
   - Number of hypotheses at each stage
   - Distribution of hypothesis quality scores
   - Pending work in each category
   - Recent agent performance metrics

2. **Strategic Weights**
   - Historical effectiveness of each agent type
   - Meta-review feedback on agent contributions
   - Research goal alignment scores
   - Resource efficiency ratios

3. **Sampling Algorithm**
   - Weighted random selection from agent pool
   - Minimum activation thresholds
   - Burst prevention mechanisms
   - Load balancing constraints

### Termination Detection

The Supervisor recognizes completion through:

- **Goal Achievement**: Research objectives satisfied
- **Convergence Detection**: No further improvements possible
- **Resource Exhaustion**: Budget or time limits reached
- **Quality Threshold**: Sufficient high-quality hypotheses generated
- **User Intervention**: Explicit termination request

### Failure Handling

When failures occur, the Supervisor:

1. **Isolates Impact**: Prevents cascade failures
2. **Logs Context**: Records detailed failure information
3. **Attempts Recovery**: Retries with adjusted parameters
4. **Escalates Gracefully**: Notifies user of persistent issues
5. **Maintains Progress**: Preserves all successful work

## Performance Monitoring

### System Metrics

The Supervisor tracks:

- **Throughput Metrics**
  - Tasks completed per minute
  - Average task execution time
  - Queue depth over time
  - Worker utilization rates

- **Quality Metrics**
  - Hypothesis improvement rates
  - Review coverage percentages
  - Tournament completion speed
  - Meta-review satisfaction scores

- **Efficiency Metrics**
  - Resource consumption per hypothesis
  - Agent effectiveness ratios
  - Overhead percentage
  - Scaling efficiency

### Adaptive Behaviors

Based on metrics, the Supervisor:

- **Adjusts Priorities**: Reorders tasks for optimal flow
- **Reallocates Resources**: Shifts budget to effective agents
- **Modifies Strategy**: Changes agent weights dynamically
- **Scales Operations**: Adds/removes workers as needed
- **Optimizes Queues**: Adjusts depth limits and timeouts

## Boundary Conditions

### Operational Limits

The Supervisor operates within:

- **Worker Count**: Maximum concurrent processes (configurable)
- **Memory Budget**: Total Context Memory allocation
- **API Rate Limits**: External service constraints
- **Compute Budget**: Total resource allocation
- **Time Constraints**: Maximum operation duration

### Error Boundaries

The Supervisor handles:

- **Agent Failures**: Individual agent crashes or timeouts
- **Resource Exhaustion**: Out of memory or compute
- **Queue Overflow**: Too many pending tasks
- **External Failures**: Tool or service unavailability
- **State Corruption**: Invalid Context Memory data

## Example Scenarios

### Scenario 1: Initial Research Phase

```
Input: Research goal "Find novel antimicrobial resistance mechanisms"
Behavior:
1. Parse goal into initial generation tasks
2. Weight Generation Agent highly (0.7)
3. Create 10 parallel generation tasks
4. Monitor hypothesis quality distribution
5. Transition to reflection phase when 50 hypotheses generated
```

### Scenario 2: Tournament Coordination

```
State: 100 hypotheses awaiting ranking
Behavior:
1. Activate Proximity Agent for clustering
2. Create tournament brackets based on clusters
3. Assign Ranking Agents to parallel matches
4. Monitor Elo rating convergence
5. Schedule detailed debates for top 20%
```

### Scenario 3: Resource Pressure

```
Condition: 80% resource utilization, growing queue
Behavior:
1. Analyze agent effectiveness metrics
2. Reduce weight of least effective agents
3. Increase priority of high-impact tasks
4. Defer non-critical operations
5. Request additional resources if available
```

## Error Recovery Behaviors

### Agent Chain Failures

When a sequence of agents fails (e.g., Generation → Reflection → Ranking):

```yaml
chain_failure_recovery:
  detection:
    - "Monitor task dependencies"
    - "Track failure propagation"
    - "Identify affected downstream tasks"
    
  immediate_actions:
    - "Pause dependent task creation"
    - "Mark in-flight dependent tasks as 'at-risk'"
    - "Checkpoint current system state"
    
  recovery_strategy:
    partial_results_available:
      - "Process completed portions"
      - "Skip failed agent in chain"
      - "Route to alternative workflow"
      
    no_partial_results:
      - "Rollback to last checkpoint"
      - "Retry entire chain with reduced scope"
      - "Escalate to user if critical"
```

### Resource Exhaustion Recovery

```yaml
resource_exhaustion_handling:
  memory_exhaustion:
    - "Trigger emergency archival"
    - "Pause non-critical agents"
    - "Complete critical tasks only"
    - "Notify user of degraded mode"
    
  compute_exhaustion:
    - "Reduce parallelism to 1"
    - "Increase all timeouts by 2x"
    - "Skip optional processing steps"
    - "Focus on result compilation"
    
  queue_overflow:
    - "Reject new low-priority tasks"
    - "Merge duplicate requests"
    - "Increase worker pool if possible"
    - "Apply backpressure to generators"
```

### Cascade Failure Prevention

```yaml
cascade_prevention:
  circuit_breaker:
    failure_threshold: "3 failures in 5 minutes"
    break_duration: "60 seconds"
    half_open_test: "Single task probe"
    
  bulkhead_isolation:
    - "Separate queues per agent type"
    - "Independent resource pools"
    - "Failure domain boundaries"
    
  timeout_escalation:
    - "Increase timeouts on retries"
    - "Skip timeout-prone operations"
    - "Prefer partial over no results"
```

## Conflict Resolution Protocols

### Concurrent Task Conflicts

```yaml
task_conflict_resolution:
  duplicate_task_detection:
    - "Hash task parameters"
    - "Check for in-flight duplicates"
    - "Merge results if both complete"
    - "Cancel redundant execution"
    
  resource_contention:
    priority_rules:
      1: "Safety-critical tasks"
      2: "User-initiated tasks"
      3: "High-Elo hypothesis tasks"
      4: "Standard workflow tasks"
      5: "Background optimization"
      
    starvation_prevention:
      - "Age-based priority boost"
      - "Guaranteed slots per priority"
      - "Fairness queue rotation"
```

### State Synchronization Conflicts

```yaml
state_conflict_handling:
  context_memory_conflicts:
    - "Version number comparison"
    - "Timestamp-based ordering"
    - "Merge non-conflicting updates"
    - "Queue conflicts for resolution"
    
  statistic_update_conflicts:
    - "Aggregate concurrent updates"
    - "Apply updates in timestamp order"
    - "Recalculate derived metrics"
    - "Log conflict occurrences"
    
  agent_weight_conflicts:
    - "Lock during update"
    - "Apply incremental changes"
    - "Bounded adjustment per cycle"
    - "Convergence damping factor"
```

### Worker Assignment Conflicts

```yaml
worker_conflict_resolution:
  double_assignment_prevention:
    - "Atomic worker claiming"
    - "Lease-based assignment"
    - "Heartbeat confirmation"
    - "Automatic lease expiry"
    
  worker_failure_handling:
    - "Detect missing heartbeats"
    - "Reclaim abandoned tasks"
    - "Reassign to healthy workers"
    - "Update task history"
```

## Temporal Behavior Specifications

### Periodic Operations

```yaml
supervisor_timing:
  statistics_calculation:
    interval: "Every iteration completion"
    timeout: "10 seconds"
    includes:
      - "Hypothesis count by state"
      - "Agent effectiveness metrics"
      - "Resource utilization"
      - "Progress toward termination"
      
  checkpoint_creation:
    interval: "Every 5 minutes OR 50 tasks"
    timeout: "30 seconds"
    includes:
      - "Complete task queue state"
      - "Agent weight history"
      - "Resource allocations"
      - "In-flight task status"
      
  health_monitoring:
    interval: "Every 30 seconds"
    timeout: "5 seconds"
    checks:
      - "Worker process health"
      - "Queue depth trends"
      - "Memory usage patterns"
      - "Error rate thresholds"
```

### Timeout Behaviors

```yaml
timeout_handling:
  task_assignment_timeout:
    duration: "30 seconds"
    action: "Requeue with higher priority"
    
  worker_response_timeout:
    duration: "Agent-specific + 20%"
    action: "Mark failed, trigger recovery"
    
  termination_detection_timeout:
    duration: "5 minutes without progress"
    action: "Evaluate force termination"
```

## Quality Requirements

### Enhanced Requirements

The Supervisor Agent ensures:

- **Reliability**: 99.9% task completion rate
- **Fairness**: No agent starved of resources
- **Efficiency**: <5% overhead on task execution
- **Responsiveness**: <1 second queue operations
- **Recoverability**: Full restart in <30 seconds
- **Conflict Resolution**: <100ms resolution time
- **Error Recovery**: <60s to stable state after failure
- **Cascade Prevention**: No failure affects >10% of tasks

These requirements ensure the AI Co-Scientist system operates smoothly, scales effectively, and achieves research goals reliably through intelligent orchestration with robust error handling and conflict resolution.
---

### 030 baml enhancements

# Specification: BAML Infrastructure Enhancements

## Overview

This specification defines enhanced error handling, logging, and reliability features for the BAML infrastructure in the AI Co-Scientist system. These enhancements leverage BAML 0.209.0 capabilities to provide production-ready resilience.

## Goals

1. **Reliability**: Gracefully handle transient failures with automatic retry
2. **Observability**: Comprehensive logging and metrics for debugging
3. **High Availability**: Automatic failover to backup clients
4. **Performance**: Efficient exponential backoff and circuit breaker patterns

## Non-Goals

- Complete rewrite of existing BAML infrastructure
- Creating duplicate agent implementations
- Changing existing BAML function signatures
- Implementing streaming features (deferred to future phase)

## Technical Requirements

### Enhanced Error Handling

The system MUST:
1. Categorize errors as recoverable or non-recoverable
2. Implement exponential backoff for recoverable errors
3. Track error history with metadata
4. Support fallback client selection
5. Integrate circuit breaker pattern

### Error Categories

**Recoverable Errors** (retry automatically):
- Network timeouts
- Rate limiting (HTTP 429)
- Service unavailable (HTTP 503)
- Temporary connection issues

**Non-Recoverable Errors** (fail immediately):
- Invalid request (HTTP 400)
- Authentication failure (HTTP 401)
- Forbidden access (HTTP 403)
- Invalid parameters

### Retry Configuration

```python
DEFAULT_RETRY_CONFIG = {
    "max_retries": 3,
    "initial_delay": 1.0,  # seconds
    "max_delay": 60.0,     # seconds
    "exponential_base": 2.0,
    "jitter": True,
}
```

### Logging Infrastructure

The system MUST provide:
1. Structured JSON logging for analysis
2. Separate logs for operations, performance, and errors
3. Privacy controls with configurable redaction
4. Automatic log rotation
5. Request/response tracking

### Circuit Breaker Pattern

Prevent cascading failures by:
1. Tracking failure rates per client
2. Opening circuit after threshold exceeded
3. Half-open state for recovery testing
4. Automatic reset after timeout

### Integration Points

The enhanced error handling MUST integrate with:
1. `BAMLWrapper` class in `src/llm/baml_wrapper.py`
2. All BAML function calls (generate_hypothesis, evaluate_hypothesis, etc.)
3. Existing LLM abstraction layer
4. Agent implementations via BAMLWrapper

## Implementation Architecture

```
┌─────────────┐    ┌──────────────┐    ┌─────────────────┐
│   Agent     │───▶│ BAMLWrapper  │───▶│ BAMLErrorHandler│
└─────────────┘    └──────────────┘    └─────────────────┘
                           │                     │
                           ▼                     ▼
                    ┌──────────────┐    ┌─────────────────┐
                    │ BAML Client  │    │ Circuit Breaker │
                    └──────────────┘    └─────────────────┘
```

## Testing Requirements

### Unit Tests

Create comprehensive tests for:
1. Error categorization logic
2. Exponential backoff calculations
3. Retry mechanism behavior
4. Circuit breaker state transitions
5. Fallback client selection
6. Error history tracking

### Integration Tests

Verify:
1. End-to-end error handling flow
2. Retry behavior with real BAML calls
3. Logging output format and content
4. Circuit breaker integration
5. Performance under error conditions

## Success Criteria

1. **Coverage**: ≥80% test coverage for error handling code
2. **Reliability**: System remains operational during transient failures
3. **Performance**: Minimal overhead from error handling (<5%)
4. **Observability**: All errors logged with actionable context
5. **Integration**: Seamless with existing BAML infrastructure

## Usage Example

```python
# Automatic retry with exponential backoff
wrapper = BAMLWrapper()
try:
    result = await wrapper.generate_hypothesis(
        goal="Research goal",
        constraints=["constraint1"],
    )
except Exception as e:
    # After all retries exhausted
    logger.error(f"Failed after retries: {e}")
    # Error history available for debugging
    history = wrapper.error_handler.get_error_history()
```

## Dependencies

- BAML 0.209.0 or higher
- Python asyncio for async retry logic
- Standard logging library for structured logs
- Optional: monitoring integration (future)

## Migration Path

1. Integrate `BAMLErrorHandler` into existing `BAMLWrapper`
2. Update each BAML function call to use error handler
3. Add logging configuration
4. Deploy with monitoring
5. Gradually tune retry and circuit breaker parameters

## Future Enhancements

- Streaming support for long-form generation
- Advanced fallback strategies
- Custom retry policies per operation
- Integration with observability platforms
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

Generated at: Wed Oct 15 15:30:21 CDT 2025
Task: Phase 15: Phase 15 Integration Tests - 9 tasks (Create tests/integration/test_phase15_meta_review_agent.py, ...)
Selected specifications:        9 of       29 total

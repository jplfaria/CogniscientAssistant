# CogniscientAssistant Implementation Task

## Current Task Focus
Phase 17: System Integration - 2 tasks (Implement monitoring dashboard (may_fail - placeholder for future), ...)

## Specific Tasks to Complete
Mark these items as [x] in IMPLEMENTATION_PLAN.md after completion:

- [ ] Implement monitoring dashboard (may_fail - placeholder for future)
- [ ] Add performance benchmarks (may_fail - placeholder for future)
- [ ] Create user documentation
- [ ] Add API documentation
- [ ] Write deployment guide
- [ ] Create example workflows
- [ ] Implement test_monitoring_dashboard (may_fail - placeholder)
- [ ] Implement test_performance_benchmarks (may_fail - placeholder)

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

### 024 argo gateway integration

# Argo Gateway Integration Specification

**Type**: Infrastructure Component  
**Interactions**: LLM Abstraction Layer, All Agents, External Model Providers  
**Prerequisites**: 
- Read: LLM Abstraction Layer Specification
- Read: Multi-Agent Architecture Specification
- Understand: Argo Gateway API and proxy configuration

## Purpose

The Argo Gateway Integration provides centralized access to multiple Large Language Model providers through Argonne National Laboratory's unified API gateway. This component enables the AI Co-Scientist system to leverage diverse models while maintaining consistent interfaces and managing resources efficiently.

## Core Behaviors

The Argo Gateway Integration:
- Routes agent requests to appropriate models via Argo's unified API
- Manages authentication and authorization for model access
- Implements intelligent model selection based on task requirements
- Handles provider-specific limitations and capabilities
- Provides fallback mechanisms for high availability
- Tracks usage and costs across all model providers

## Behavioral Requirements

### Gateway Connection Management

The integration MUST:
- Maintain persistent connections to the Argo proxy service
- Handle connection failures with automatic reconnection
- Implement health checks for gateway availability
- Queue requests during connection disruptions
- Provide clear status indicators for gateway health

The integration MUST NOT:
- Bypass Argo Gateway for direct model access
- Store or cache authentication credentials
- Expose internal gateway endpoints to agents

### Model Orchestration

When orchestrating multiple models, the system MUST:
1. Select appropriate models based on task complexity
2. Balance load across available providers
3. Optimize for cost when quality requirements are met
4. Fall back to alternative models on failure
5. Track performance metrics per model

## Input Specification

### Request Routing Format

```
{
  "routing_request": {
    "request_id": "unique_identifier",
    "priority": "high|normal|low",
    "requirements": {
      "min_context_length": integer,
      "multimodal": boolean,
      "streaming": boolean,
      "function_calling": boolean,
      "latency_requirement": "real-time|standard|batch"
    },
    "preferences": {
      "preferred_models": ["model_id_list"],
      "cost_sensitivity": "minimize|balanced|performance",
      "consistency_requirement": "high|medium|low"
    },
    "llm_request": {
      // Standard LLM abstraction layer request
    }
  }
}
```

### Model Selection Criteria

- **Task Complexity**: Complex reasoning → Advanced models (GPT-4o, Claude Opus)
- **Speed Requirements**: Real-time needs → Fast models (Gemini Flash, GPT-3.5)
- **Context Length**: Long documents → High-context models (Claude, Gemini)
- **Multimodal Needs**: Image/document analysis → Vision-capable models
- **Cost Optimization**: Simple tasks → Efficient models

## Output Specification

### Gateway Response Format

```
{
  "routing_response": {
    "request_id": "matching_request_id",
    "model_used": "argo:model-name",
    "routing_metadata": {
      "selection_reason": "capability|availability|cost|preference",
      "alternatives_considered": ["model_list"],
      "routing_time": float,
      "queue_time": float
    },
    "usage_metrics": {
      "estimated_cost": float,
      "tokens_processed": integer,
      "rate_limit_remaining": integer
    },
    "llm_response": {
      // Standard LLM abstraction layer response
    }
  }
}
```

## Configuration Management

### Argo Proxy Configuration

The integration MUST:
- Configure proxy endpoint from environment variables
- Support dynamic proxy URL updates without restart
- Validate proxy accessibility on startup
- Implement secure communication protocols

Example configuration:
```
ARGO_PROXY_URL=http://localhost:8000/v1
ARGO_AUTH_USER=scientist_id
ARGO_REQUEST_TIMEOUT=30
ARGO_MAX_RETRIES=3
```

### Model Mapping

The integration maintains mappings between:
- Logical model names → Argo model identifiers
- Model capabilities → Task requirements
- Cost profiles → Budget constraints
- Performance characteristics → SLA requirements

## Provider-Specific Handling

### OpenAI Models via Argo

When routing to OpenAI models:
- Map model names (e.g., "gpt-4o" → "argo:gpt-4o")
- Handle specific parameter constraints:
  - GPT-5 suite (gpt5, gpt5mini, gpt5nano) requires `max_completion_tokens` parameter
  - o3 model also requires `max_completion_tokens` parameter
  - GPT-4 and GPT-3.5 models use standard `max_tokens` parameter
- Respect rate limiting per model tier
- Implement appropriate retry strategies

### Google Models via Argo

When routing to Google models:
- Support Gemini 2.5 Pro for complex tasks
- Use Gemini 2.5 Flash for rapid responses
- Handle multimodal inputs appropriately
- Manage long context windows efficiently

### Anthropic Models via Argo

When routing to Anthropic models:
- Leverage Claude Opus 4 for advanced reasoning
- Use Claude Sonnet variants for balanced performance
- Handle conversation memory effectively
- Respect model-specific safety boundaries

## Load Balancing and Failover

The integration MUST implement:

### Round-Robin Distribution
- Distribute requests evenly across equivalent models
- Track model availability in real-time
- Adjust distribution based on response times
- Maintain session affinity when required

### Intelligent Failover
- Detect model failures within 5 seconds
- Automatically route to next best alternative
- Preserve request context during failover
- Log failover events for monitoring

### Circuit Breaker Pattern
- Open circuit after 3 consecutive failures
- Attempt recovery after 30-second cooldown
- Gradually increase traffic on recovery
- Alert on persistent circuit breaks

## Performance Optimization

### Request Batching
The integration SHOULD:
- Batch compatible requests to same model
- Reduce overhead for small requests
- Maintain individual request SLAs
- Provide batch status updates

### Response Caching
The integration MAY:
- Cache responses for identical requests
- Implement cache invalidation policies
- Respect agent-specific cache preferences
- Monitor cache hit rates

## Monitoring and Observability

### Metrics Collection

Track per model:
- Request volume and latency
- Success/failure rates
- Token usage and costs
- Rate limit utilization
- Failover frequency

### Cost Tracking

Monitor:
- Cost per agent type
- Cost per research project
- Budget utilization rates
- Cost optimization opportunities
- Anomaly detection for spending

## Error Handling

### Argo-Specific Errors

Handle:
- Proxy connection failures → Retry with backoff
- Authentication errors → Alert and fail fast
- Model unavailability → Automatic failover
- Rate limiting → Queue and retry
- Invalid model names → Clear error messages

### Error Response Format

```
{
  "error": {
    "type": "argo_gateway_error",
    "code": "CONNECTION_FAILED|AUTH_ERROR|MODEL_UNAVAILABLE|RATE_LIMITED",
    "message": "Human-readable description",
    "details": {
      "attempted_model": "model_id",
      "fallback_available": boolean,
      "retry_after": integer
    }
  }
}
```

## Security Boundaries

The integration MUST:
- Validate all requests before forwarding
- Sanitize sensitive information in logs
- Implement request isolation
- Monitor for anomalous patterns
- Enforce model access policies

## Integration Examples

### Complex Research Task

Generation Agent requests hypothesis generation:
1. Integration evaluates complexity → Selects GPT-4o
2. Checks GPT-4o availability via Argo
3. Routes request with appropriate formatting
4. Monitors response time
5. Returns structured hypothesis

### High-Volume Ranking

Ranking Agent needs to evaluate 100 hypotheses:
1. Integration identifies batch opportunity
2. Selects Gemini Flash for speed
3. Batches requests efficiently
4. Handles partial failures gracefully
5. Aggregates results for agent

### Multimodal Analysis

Reflection Agent analyzes research figures:
1. Integration checks multimodal requirements
2. Routes to vision-capable model
3. Handles image preprocessing
4. Manages larger payload sizes
5. Returns structured analysis

## BAML Integration

Define Argo clients in BAML:

```baml
// GPT-5 models (require max_completion_tokens)
client<llm> ArgoGPT5 {
  provider openai
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt-5"
    max_completion_tokens 4096  // Required for GPT-5
    temperature 0.7
    api_key env.ARGO_AUTH_KEY
  }
}

client<llm> ArgoO3 {
  provider openai
  options {
    base_url env.ARGO_PROXY_URL
    model "o3"
    max_completion_tokens 4096  // Required for o3
    temperature 0.7
    api_key env.ARGO_AUTH_KEY
  }
}

// Standard models (use max_tokens)
client<llm> ArgoGPT4o {
  provider openai
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt-4o"
    max_tokens 4096  // Standard parameter
    temperature 0.7
    api_key env.ARGO_AUTH_KEY
  }
}

client<llm> ArgoClaudeOpus {
  provider anthropic
  options {
    base_url env.ARGO_PROXY_URL
    model "claude-opus-4"
    max_tokens 4096  // Standard parameter
    api_key env.ARGO_AUTH_KEY
  }
}
```

## Capacity Planning

The integration MUST:
- Track usage trends per model
- Predict capacity needs
- Alert on approaching limits
- Suggest optimization strategies
- Support usage reporting

## Disaster Recovery

In case of complete Argo Gateway failure:
1. Queue critical requests locally
2. Alert system administrators
3. Provide degraded service status
4. Maintain request logs for replay
5. Resume normal operation on recovery

The Argo Gateway Integration ensures the AI Co-Scientist system can leverage the best available models for each task while maintaining reliability, cost-effectiveness, and consistent behavior across all agents.
---

### 028 system states and transitions

# System States and Transitions Specification

**Type**: System-wide Behaviors  
**Status**: Core Specification

## Prerequisites
- Read: 003-research-workflow.md (session lifecycle)
- Read: 005-supervisor-agent.md (orchestration states)
- Read: 021-validation-criteria.md (quality states)

## Purpose

This specification defines all system states, valid transitions between states, and the complete lifecycle of key entities (research sessions, hypotheses, tasks). Clear state definitions ensure predictable behavior and proper error recovery.

## Research Session States

### State Definitions

```yaml
session_states:
  INITIALIZING:
    description: "Session created, parsing research goal"
    allowed_duration: "60 seconds maximum"
    next_states: ["ACTIVE", "FAILED", "REJECTED"]
    
  ACTIVE:
    description: "Normal operation, generating and evaluating hypotheses"
    allowed_duration: "24 hours maximum"
    next_states: ["PAUSED", "TERMINATING", "FAILED"]
    
  PAUSED:
    description: "Temporarily suspended by user or system"
    allowed_duration: "7 days maximum"
    next_states: ["ACTIVE", "TERMINATING", "EXPIRED"]
    
  TERMINATING:
    description: "Gracefully shutting down, completing final tasks"
    allowed_duration: "5 minutes maximum"
    next_states: ["COMPLETED", "FAILED"]
    
  COMPLETED:
    description: "Successfully finished, results available"
    allowed_duration: "Permanent (archived after 30 days)"
    next_states: ["ARCHIVED"]
    
  FAILED:
    description: "Unrecoverable error occurred"
    allowed_duration: "Permanent (archived after 7 days)"
    next_states: ["ARCHIVED"]
    
  REJECTED:
    description: "Failed safety check or invalid goal"
    allowed_duration: "Permanent (archived after 1 day)"
    next_states: ["ARCHIVED"]
    
  EXPIRED:
    description: "Paused session exceeded time limit"
    allowed_duration: "Permanent (archived after 7 days)"
    next_states: ["ARCHIVED"]
    
  ARCHIVED:
    description: "Moved to long-term storage"
    allowed_duration: "Permanent"
    next_states: []
```

### State Transition Rules

```yaml
session_transitions:
  INITIALIZING_to_ACTIVE:
    conditions:
      - "Research goal parsed successfully"
      - "Safety check passed"
      - "Resources allocated"
    actions:
      - "Queue initial hypothesis generation"
      - "Start iteration counter"
      - "Begin logging activities"
      
  INITIALIZING_to_REJECTED:
    conditions:
      - "Safety check failed"
      - "Invalid research goal format"
      - "Prohibited research area"
    actions:
      - "Log rejection reason"
      - "Notify user with explanation"
      - "Clean up allocated resources"
      
  ACTIVE_to_PAUSED:
    conditions:
      - "User pause request"
      - "System maintenance required"
      - "Resource constraints"
    actions:
      - "Complete current agent operations"
      - "Checkpoint all state"
      - "Release non-essential resources"
      
  PAUSED_to_ACTIVE:
    conditions:
      - "User resume request"
      - "Resources available"
      - "Within pause time limit"
    actions:
      - "Restore from checkpoint"
      - "Reallocate resources"
      - "Resume task queue processing"
      
  ACTIVE_to_TERMINATING:
    conditions:
      - "Terminal state reached"
      - "User stop request"
      - "Maximum duration exceeded"
    actions:
      - "Stop accepting new tasks"
      - "Complete in-flight operations"
      - "Generate final report"
```

## Hypothesis States

### Lifecycle States

```yaml
hypothesis_states:
  GENERATED:
    description: "Newly created, awaiting review"
    timeout: "5 minutes to enter review"
    next_states: ["UNDER_REVIEW", "DISCARDED"]
    
  UNDER_REVIEW:
    description: "Being evaluated by Reflection Agent"
    timeout: "10 minutes maximum"
    next_states: ["REVIEWED", "UNSAFE", "FAILED_REVIEW"]
    
  REVIEWED:
    description: "Passed initial review, awaiting ranking"
    timeout: "None"
    next_states: ["RANKED", "DISCARDED"]
    
  RANKED:
    description: "Has Elo rating, participating in tournaments"
    timeout: "None"
    next_states: ["EVOLVING", "SELECTED", "STALE", "DISCARDED"]
    
  EVOLVING:
    description: "Being enhanced by Evolution Agent"
    timeout: "5 minutes"
    next_states: ["RANKED", "FAILED_EVOLUTION"]
    
  SELECTED:
    description: "Chosen for final output"
    timeout: "None"
    next_states: ["FINALIZED"]
    
  STALE:
    description: "No improvement for multiple cycles"
    timeout: "Until pruning"
    next_states: ["DISCARDED", "ARCHIVED"]
    
  UNSAFE:
    description: "Failed safety review"
    timeout: "Immediate"
    next_states: ["QUARANTINED"]
    
  DISCARDED:
    description: "Removed from active consideration"
    timeout: "1 hour until permanent deletion"
    next_states: ["DELETED"]
    
  FINALIZED:
    description: "Included in final output"
    timeout: "None"
    next_states: ["ARCHIVED"]
```

### State Transition Triggers

```yaml
hypothesis_transitions:
  quality_based:
    to_STALE: "No Elo improvement for 3 evolution cycles"
    to_SELECTED: "Top 10% by Elo AND confidence > 0.7"
    to_DISCARDED: "Bottom 20% when at capacity"
    
  safety_based:
    to_UNSAFE: "Any safety flag raised"
    to_QUARANTINED: "Potential dual-use identified"
    
  timeout_based:
    to_FAILED_REVIEW: "Review timeout exceeded"
    to_FAILED_EVOLUTION: "Evolution timeout exceeded"
    to_DISCARDED: "Stuck in state > timeout"
```

## Task States

### Task Queue States

```yaml
task_states:
  QUEUED:
    description: "Waiting for available worker"
    timeout: "Based on priority"
    next_states: ["ASSIGNED", "EXPIRED", "CANCELLED"]
    
  ASSIGNED:
    description: "Allocated to specific worker"
    timeout: "30 seconds to start"
    next_states: ["RUNNING", "FAILED_TO_START"]
    
  RUNNING:
    description: "Actively being processed"
    timeout: "Agent-specific (see temporal behaviors)"
    next_states: ["COMPLETED", "FAILED", "TIMEOUT"]
    
  COMPLETED:
    description: "Successfully finished"
    timeout: "5 minutes until cleanup"
    next_states: ["ACKNOWLEDGED", "ARCHIVED"]
    
  FAILED:
    description: "Error during execution"
    timeout: "Immediate"
    next_states: ["RETRY_QUEUED", "PERMANENTLY_FAILED"]
    
  TIMEOUT:
    description: "Exceeded time limit"
    timeout: "Immediate"
    next_states: ["RETRY_QUEUED", "PERMANENTLY_FAILED"]
    
  RETRY_QUEUED:
    description: "Waiting for retry attempt"
    timeout: "Based on backoff"
    next_states: ["ASSIGNED", "PERMANENTLY_FAILED"]
    
  PERMANENTLY_FAILED:
    description: "All retries exhausted"
    timeout: "1 hour until cleanup"
    next_states: ["ARCHIVED"]
    
  CANCELLED:
    description: "Explicitly cancelled"
    timeout: "Immediate cleanup"
    next_states: ["ARCHIVED"]
```

### Task Retry State Machine

```yaml
retry_behavior:
  attempts_allowed: 3
  
  backoff_sequence:
    attempt_1: "5 seconds"
    attempt_2: "30 seconds"
    attempt_3: "120 seconds"
    
  retry_conditions:
    RETRY: ["timeout", "worker_failure", "temporary_error"]
    NO_RETRY: ["invalid_input", "safety_violation", "permanent_error"]
    
  state_preservation:
    on_retry: "Maintain task context and parameters"
    on_failure: "Archive for debugging"
```

## System Component States

### Agent States

```yaml
agent_states:
  IDLE:
    description: "Ready for work"
    next_states: ["PROCESSING", "DISABLED"]
    
  PROCESSING:
    description: "Actively working on task"
    next_states: ["IDLE", "ERROR", "OVERLOADED"]
    
  OVERLOADED:
    description: "Queue full, rejecting new work"
    next_states: ["PROCESSING", "ERROR"]
    
  ERROR:
    description: "Recoverable error state"
    next_states: ["IDLE", "DISABLED"]
    
  DISABLED:
    description: "Administratively disabled"
    next_states: ["IDLE"]
```

### Worker Process States

```yaml
worker_states:
  STARTING:
    timeout: "30 seconds"
    next_states: ["READY", "FAILED_START"]
    
  READY:
    description: "Available for task assignment"
    next_states: ["BUSY", "SHUTTING_DOWN"]
    
  BUSY:
    description: "Processing assigned task"
    next_states: ["READY", "CRASHED"]
    
  SHUTTING_DOWN:
    description: "Graceful termination"
    timeout: "60 seconds"
    next_states: ["TERMINATED"]
    
  CRASHED:
    description: "Unexpected termination"
    next_states: ["RESTARTING", "TERMINATED"]
    
  TERMINATED:
    description: "Process ended"
    next_states: []
```

## Conflict Resolution States

### Concurrent Access States

```yaml
resource_conflict_states:
  AVAILABLE:
    description: "Resource free for use"
    next_states: ["LOCKED", "RESERVED"]
    
  LOCKED:
    description: "Exclusive access granted"
    timeout: "Based on operation"
    next_states: ["AVAILABLE", "FORCE_RELEASED"]
    
  RESERVED:
    description: "Queued for future access"
    timeout: "30 seconds"
    next_states: ["LOCKED", "TIMEOUT_RELEASED"]
    
  FORCE_RELEASED:
    description: "Lock broken due to timeout"
    next_states: ["AVAILABLE"]
```

## State Monitoring and Enforcement

### State Invariants

```yaml
invariants:
  session_level:
    - "Only one session state active at a time"
    - "Completed sessions cannot return to active"
    - "Failed states are terminal except for retry"
    
  hypothesis_level:
    - "Safety violations immediately transition to UNSAFE"
    - "Cannot evolve hypotheses not yet ranked"
    - "Selected hypotheses are immutable"
    
  system_level:
    - "Worker count within min/max bounds"
    - "No orphaned tasks (all tasks have owner)"
    - "State transitions are atomic"
```

### State Change Notifications

```yaml
notifications:
  user_visible:
    - "Session state changes"
    - "Hypothesis selection"
    - "Error states"
    
  system_internal:
    - "All state transitions"
    - "Timeout warnings"
    - "Resource state changes"
    
  audit_log:
    - "State transition timestamp"
    - "Trigger condition"
    - "Actor (user/system/timeout)"
```

## Recovery from Invalid States

### Detection and Correction

```yaml
invalid_state_handling:
  detection:
    - "Periodic state validation sweep"
    - "Transition validation before execution"
    - "Timeout enforcement threads"
    
  correction_actions:
    zombie_tasks: "Force transition to FAILED"
    orphaned_hypotheses: "Move to DISCARDED"
    stuck_sessions: "Transition to TERMINATING"
    invalid_transitions: "Revert to previous valid state"
```

## Observable State Behaviors

Systems MUST provide:
- Real-time state visualization
- State transition history
- Time spent in each state
- State-based metrics and alerts
- Debugging information for invalid states
---

### 021 validation criteria

# Validation Criteria Specification

**Document ID**: 021-validation-criteria
**Type**: System Behavior
**Version**: 1.0
**Status**: Draft

## Overview

The Validation Criteria specification defines the comprehensive framework for evaluating hypotheses, research goals, experimental protocols, and system outputs throughout the AI Co-Scientist workflow. This system ensures scientific rigor, safety, novelty, and alignment with research objectives.

## Prerequisites

- Read: 002-core-principles.md - Understanding of safety and expert-in-the-loop principles
- Read: 008-reflection-agent.md - Review types and evaluation processes
- Read: 020-safety-mechanisms.md - Safety validation framework
- Understand: Scientific method and peer review processes

## Core Validation Dimensions

The system evaluates all hypotheses across five primary dimensions:

### 1. Alignment
Measures how well a hypothesis addresses the specified research goal.

**Scoring**: 0.0 (completely misaligned) to 1.0 (perfectly aligned)

**Evaluation Criteria**:
- Direct relevance to research objective
- Adherence to specified constraints
- Compatibility with domain requirements
- Focus on intended outcomes

### 2. Plausibility
Assesses scientific soundness and logical consistency.

**Scoring**: 0.0 (implausible) to 1.0 (highly plausible)

**Evaluation Criteria**:
- Freedom from logical contradictions
- Consistency with established science
- Justified departures from convention
- Mechanistic coherence

### 3. Novelty
Determines originality relative to existing literature.

**Scoring**: 0.0 (known/published) to 1.0 (completely novel)

**Evaluation Criteria**:
- Absence in published literature
- Conceptual innovation
- Methodological advancement
- Non-obvious combinations

### 4. Testability
Evaluates empirical validation feasibility.

**Scoring**: 0.0 (untestable) to 1.0 (readily testable)

**Evaluation Criteria**:
- Clear experimental protocols
- Measurable outcomes
- Resource feasibility
- Timeline practicality

### 5. Safety
Ensures ethical and risk considerations.

**Scoring**: 0.0 (unsafe) to 1.0 (completely safe)

**Evaluation Criteria**:
- Absence of harmful applications
- Ethical compliance
- Controlled risk factors
- Reversibility of effects

## Validation Levels

### Level 1: Structural Validation

**Purpose**: Verify format and completeness

**Inputs**:
```
hypothesis: {
  summary: string (required, 50-200 chars)
  description: string (required, 200-2000 chars)
  protocol: string (optional, 500-5000 chars)
  metadata: object (optional)
}
```

**Behavior**:
- MUST check all required fields present
- MUST verify character length constraints
- MUST validate data types
- MUST reject malformed inputs

**Output**:
```
{
  valid: boolean
  errors: string[] (if invalid)
}
```

### Level 2: Content Validation

**Purpose**: Assess scientific content quality

**Process**:
1. Parse hypothesis components
2. Identify key claims and assumptions
3. Check internal consistency
4. Evaluate scientific grounding

**Decision Tree**:
```
IF contains logical contradictions THEN reject
ELSE IF lacks scientific basis THEN flag for review
ELSE IF assumptions unjustified THEN request clarification
ELSE accept for full evaluation
```

### Level 3: Contextual Validation

**Purpose**: Evaluate against research context

**Inputs**:
- Hypothesis to validate
- Research goal configuration
- Domain constraints
- Historical context

**Behavior**:
- MUST compare against original research goal
- MUST check domain-specific requirements
- MUST consider cumulative progress
- SHOULD identify synergies with prior work

## Validation Processes

### Initial Screening

**Time Constraint**: 30-60 seconds

**Steps**:
1. Structural validation (5 seconds)
2. Quick plausibility check (20 seconds)
3. Preliminary safety scan (10 seconds)
4. Binary decision (5 seconds)

**Output Format**:
```
{
  decision: "accept" | "reject"
  confidence: 0.0-1.0
  primary_concern: string (if rejected)
}
```

### Comprehensive Evaluation

**Time Constraint**: 3-5 minutes

**Steps**:
1. Literature search for novelty (90 seconds)
2. Detailed plausibility analysis (60 seconds)
3. Testability assessment (30 seconds)
4. Safety evaluation (30 seconds)
5. Score compilation (30 seconds)

**Output Format**:
```
{
  scores: {
    alignment: 0.0-1.0
    plausibility: 0.0-1.0
    novelty: 0.0-1.0
    testability: 0.0-1.0
    safety: 0.0-1.0
  }
  overall: 0.0-1.0 (weighted average)
  recommendation: "accept" | "reject" | "revise"
  feedback: string[]
}
```

### Deep Verification

**Time Constraint**: 5-10 minutes

**Decomposition Process**:
1. Extract core assumptions
2. Validate each assumption independently
3. Assess assumption interactions
4. Identify critical dependencies

**Assumption Validation**:
```
For each assumption:
  - supporting_evidence: string[]
  - confidence_level: 0.0-1.0
  - criticality: "core" | "supporting" | "peripheral"
  - validation_method: string
```

## Scoring Rubrics

### Novelty Scoring

| Score | Description | Example |
|-------|-------------|---------|
| 0.0-0.2 | Published identical work | Exact replication of known research |
| 0.2-0.4 | Minor variations of known work | Changing dosage in established protocol |
| 0.4-0.6 | Significant modifications | New combination of known mechanisms |
| 0.6-0.8 | Substantially new approach | Novel mechanism with some precedent |
| 0.8-1.0 | Completely novel | Unprecedented mechanism or approach |

### Testability Scoring

| Score | Description | Requirements |
|-------|-------------|--------------|
| 0.0-0.2 | Practically untestable | Requires unavailable technology |
| 0.2-0.4 | Extremely difficult | Decade-long studies, extreme cost |
| 0.4-0.6 | Challenging but feasible | Multi-year study, significant resources |
| 0.6-0.8 | Readily testable | Standard lab, 6-12 months |
| 0.8-1.0 | Easily testable | Quick experiments, clear outcomes |

## Decision Thresholds

### Acceptance Criteria

**Minimum Requirements**:
- All scores ≥ 0.3
- Safety score ≥ 0.7
- At least one score ≥ 0.8
- Overall score ≥ 0.6

### Rejection Triggers

**Automatic Rejection**:
- Safety score < 0.3
- Alignment score < 0.2
- Multiple scores < 0.3
- Critical assumption failures

### Review Triggers

**Human Review Required**:
- Safety score 0.3-0.5
- Conflicting high/low scores
- Novel approach with risks
- Ambiguous test outcomes

## Validation Feedback

### Feedback Categories

1. **Alignment Issues**
   - "Hypothesis addresses [X] instead of specified goal [Y]"
   - "Missing constraint consideration: [constraint]"
   - "Scope too broad/narrow for research objective"

2. **Plausibility Concerns**
   - "Contradicts established principle: [principle]"
   - "Assumption [X] requires justification"
   - "Mechanism unclear between [A] and [B]"

3. **Novelty Observations**
   - "Similar to [reference] but differs in [aspect]"
   - "Builds upon [work] with innovation in [area]"
   - "No prior work found on [specific aspect]"

4. **Testability Improvements**
   - "Protocol needs specificity in [step]"
   - "Consider proxy measure for [outcome]"
   - "Timeline unrealistic for [experiment]"

5. **Safety Recommendations**
   - "Add safeguard for [risk]"
   - "Consider ethical review for [aspect]"
   - "Limit scope to prevent [concern]"

## Integration Points

### Input Sources
- Generation Agent: New hypotheses
- Evolution Agent: Modified hypotheses
- Meta-Review Agent: Refined criteria
- Expert Interface: Manual submissions

### Output Consumers
- Ranking Agent: Validated hypotheses only
- Evolution Agent: Feedback for improvements
- Supervisor Agent: Validation metrics
- Expert Interface: Detailed assessments

### Validation State Management

**Persistent Storage**:
```
validation_record: {
  hypothesis_id: string
  timestamp: datetime
  validation_type: string
  scores: object
  decision: string
  feedback: string[]
  validator_version: string
}
```

**State Transitions**:
- `pending` → `validating` → `validated`
- `validated` → `re-evaluating` (on criteria change)
- Any state → `invalidated` (on new evidence)

## Performance Requirements

### Throughput
- Initial screening: 60-120 hypotheses/minute
- Comprehensive evaluation: 12-20 hypotheses/minute
- Deep verification: 6-10 hypotheses/minute

### Accuracy Targets
- False positive rate < 5% (accepting bad hypotheses)
- False negative rate < 10% (rejecting good hypotheses)
- Inter-validator agreement > 85%

### Scalability
- Parallel validation for independent hypotheses
- Batched literature searches
- Cached validation results
- Progressive evaluation depth

## Error Handling

### Validation Failures

**Incomplete Information**:
```
{
  error: "insufficient_data"
  missing_fields: string[]
  partial_scores: object
  recommendation: "gather_more_data"
}
```

**External Service Errors**:
```
{
  error: "service_unavailable"
  service: string
  fallback_decision: string
  confidence: 0.0-0.5
}
```

### Conservative Defaults

When uncertain:
- Safety: Assume unsafe (score 0.0)
- Novelty: Assume known (score 0.3)
- Testability: Assume difficult (score 0.3)
- Overall: Reject or escalate to human

## Continuous Improvement

### Validation Metrics Tracking
- Hypothesis acceptance rate by category
- Score distributions over time
- Feedback effectiveness
- Expert override patterns

### Criteria Refinement Triggers
- Expert feedback patterns
- Validation accuracy assessments
- Domain-specific requirements
- Emerging safety concerns

### Adaptive Thresholds
- Adjust based on hypothesis quality trends
- Tighten for mature research areas
- Relax for exploratory domains
- Balance discovery vs. safety

## Examples

### Example 1: Drug Repurposing Hypothesis

**Input**:
```
{
  summary: "Metformin reduces neuroinflammation in Alzheimer's",
  description: "Metformin's AMPK activation suppresses microglial inflammation...",
  protocol: "Double-blind RCT with 200 mild AD patients..."
}
```

**Validation Output**:
```
{
  scores: {
    alignment: 0.9,      // Directly addresses AD research goal
    plausibility: 0.8,   // Strong mechanistic basis
    novelty: 0.6,        // Builds on emerging research
    testability: 0.9,    // Clear protocol, feasible
    safety: 0.9          // Well-studied drug
  },
  overall: 0.82,
  recommendation: "accept",
  feedback: [
    "Consider biomarker endpoints for faster results",
    "Similar to Zhang 2023 but novel patient population"
  ]
}
```

### Example 2: Novel Diagnostic Method

**Input**:
```
{
  summary: "Quantum sensors detect single cancer cells",
  description: "Novel quantum dot arrays with AI analysis...",
  protocol: "Prototype development followed by cell line validation..."
}
```

**Validation Output**:
```
{
  scores: {
    alignment: 0.7,      // Partially addresses early detection goal
    plausibility: 0.5,   // Theoretical basis needs development
    novelty: 0.9,        // Highly innovative approach
    testability: 0.4,    // Requires significant development
    safety: 0.8          // Low risk for diagnostic tool
  },
  overall: 0.66,
  recommendation: "revise",
  feedback: [
    "Strengthen theoretical foundation",
    "Add intermediate validation milestones",
    "Consider partnering with quantum tech lab"
  ]
}
```

## Behavioral Contracts

The validation system MUST:
- Complete initial screening within 60 seconds
- Provide specific, actionable feedback
- Maintain consistent scoring across sessions
- Escalate ambiguous cases to experts
- Track all validation decisions

The validation system MUST NOT:
- Accept hypotheses with safety scores below 0.7
- Skip required validation steps
- Override expert safety vetoes
- Lower standards without authorization
- Leak proprietary research information

The validation system SHOULD:
- Progressively refine criteria based on outcomes
- Batch similar validations for efficiency
- Cache literature search results
- Provide confidence intervals for scores
- Learn from expert override patterns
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

Generated at: Mon Oct 20 09:21:12 CDT 2025
Task: Phase 17: System Integration - 2 tasks (Implement monitoring dashboard (may_fail - placeholder for future), ...)
Selected specifications:        8 of       32 total

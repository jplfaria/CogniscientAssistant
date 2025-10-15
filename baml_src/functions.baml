// BAML Function Definitions for AI Co-Scientist
// This file defines all LLM-based functions used by agents

// ============================================================================
// Hypothesis Generation Functions
// ============================================================================

// Generate a new hypothesis based on research goal and context
function GenerateHypothesis(
  goal: string @description("Research goal or objective"),
  constraints: string[] @description("Constraints to consider (ethical, practical, etc.)"),
  existing_hypotheses: Hypothesis[] @description("Already generated hypotheses to avoid duplication"),
  focus_area: string? @description("Specific area to focus on"),
  generation_method: string @description("Method to use: literature_based, debate, assumptions, or expansion")
) -> Hypothesis {
  client ProductionClient
  
  prompt #"
    {{ _.role("system") }}
    You are a brilliant research scientist specialized in generating novel hypotheses.
    You excel at creating scientifically plausible hypotheses that respect constraints while offering potential for significant discovery.
    You ALWAYS provide complete, well-structured hypotheses with all required fields populated.

    {{ _.role("user") }}
    Research Goal: {{ goal }}

    Constraints to consider:
    {{ constraints }}

    {% if existing_hypotheses %}
    Already explored hypotheses (avoid duplication):
    {% for hyp in existing_hypotheses %}
    - {{ hyp.summary }}
    {% endfor %}
    {% endif %}

    {% if focus_area %}
    Focus Area: {{ focus_area }}
    {% endif %}

    Generation Method: {{ generation_method }}

    Based on the {{ generation_method }} approach, generate a novel hypothesis that:
    1. Addresses the research goal with scientific rigor
    2. Respects all constraints
    3. Is scientifically plausible and testable
    4. Offers potential for significant discovery
    5. Is distinct from existing hypotheses

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    TOP-LEVEL REQUIRED FIELDS:
    - id: Unique identifier (e.g., "hyp_12345")
    - summary: One-sentence concise description
    - category: One of: Mechanistic, Therapeutic, Diagnostic, Biomarker, Methodology, Other
    - full_description: Comprehensive description (200+ characters)
    - novelty_claim: What makes this hypothesis novel (30+ characters)
    - assumptions: List 3+ key assumptions with scientific detail
    - reasoning: Detailed reasoning process (100+ characters)
    - confidence_score: Float between 0.0 and 1.0 (e.g., 0.75)
    - generation_method: Must be "{{ generation_method }}"
    - created_at: Current timestamp in ISO format (e.g., "2024-10-02T10:30:00Z")

    Experimental Protocol REQUIRED FIELDS:
    - objective: Main experimental objective
    - methodology: Detailed methodology description
    - timeline: Expected timeline (e.g., "18 months")
    - success_metrics: 3-5 measurable, quantifiable outcomes
    - potential_challenges: 2-4 specific anticipated challenges
    - safety_considerations: 2-3 concrete safety protocols
    - required_resources: 3+ specific resources needed

    Supporting Evidence REQUIRED:
    - supporting_evidence: At least 2 relevant citations with complete information (authors, title, journal, year, doi, url)

    Example for experimental_protocol:
    {
      "success_metrics": [
        "90% sensitivity in detection",
        "p < 0.05 statistical significance",
        "50% reduction in disease marker"
      ],
      "potential_challenges": [
        "Sample degradation during storage",
        "Variability in patient populations"
      ],
      "safety_considerations": [
        "IRB approval for human subjects",
        "Biosafety level 2 containment"
      ]
    }

    Example for supporting_evidence:
    [
      {
        "authors": ["Last, First", "Last2, First2"],
        "title": "Complete publication title",
        "journal": "Journal Name",
        "year": 2024,
        "doi": "10.xxxx/xxxxx",
        "url": "https://..."
      }
    ]

    IMPORTANT: Return the Hypothesis object DIRECTLY - do NOT wrap it in {"hypothesis": ...} or any other container.
    The JSON should start with the Hypothesis fields at the root level:
    {
      "id": "...",
      "summary": "...",
      "category": "...",
      "full_description": "...",
      ...
    }

    Do NOT leave any arrays empty - provide meaningful content for all required fields.
  "#
}

// ============================================================================
// Hypothesis Evaluation Functions
// ============================================================================

// Generate a review of a hypothesis (for initial, full, observation, tournament reviews)
function GenerateReview(
  hypothesis: Hypothesis @description("The hypothesis to review"),
  review_type: ReviewType @description("Type of review to perform"),
  evaluation_criteria: string[] @description("Specific criteria to evaluate against"),
  literature_enabled: bool @description("Whether literature search results are available"),
  tournament_context: string? @description("Context from tournament if applicable")
) -> Review {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are an expert scientific reviewer specialized in evaluating research hypotheses.
    You provide thorough, quantitative evaluations with detailed feedback and specific improvement suggestions.
    You assess hypotheses based on correctness, quality, novelty, safety, and feasibility.
    You ALWAYS provide complete Review objects with all required fields populated.

    {{ _.role("user") }}
    Please perform a {{ review_type }} review of the following hypothesis:

    Hypothesis ID: {{ hypothesis.id }}
    Summary: {{ hypothesis.summary }}
    Category: {{ hypothesis.category }}
    Full Description: {{ hypothesis.full_description }}
    Novelty Claim: {{ hypothesis.novelty_claim }}

    Assumptions:
    {% for assumption in hypothesis.assumptions %}
    - {{ assumption }}
    {% endfor %}

    Reasoning: {{ hypothesis.reasoning }}

    Experimental Protocol:
    Objective: {{ hypothesis.experimental_protocol.objective }}
    Methodology: {{ hypothesis.experimental_protocol.methodology }}
    Required Resources: {{ hypothesis.experimental_protocol.required_resources | join(", ") }}
    Timeline: {{ hypothesis.experimental_protocol.timeline }}

    Evaluation Criteria:
    {% for criterion in evaluation_criteria %}
    - {{ criterion }}
    {% endfor %}

    {% if tournament_context %}
    Tournament Context: {{ tournament_context }}
    {% endif %}

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    TOP-LEVEL REQUIRED FIELDS:
    - id: Unique identifier (e.g., "rev_12345")
    - hypothesis_id: "{{ hypothesis.id }}"
    - reviewer_agent_id: Your agent ID (e.g., "reflection_agent")
    - review_type: "{{ review_type }}"
    - decision: One of: accept, reject, or revise
    - narrative_feedback: Detailed review feedback (100+ characters)
    - key_strengths: List 2-5 major strengths identified
    - key_weaknesses: List 2-5 major weaknesses identified
    - improvement_suggestions: List 2-5 specific actionable recommendations
    - confidence_level: One of: high, medium, or low
    - created_at: Current timestamp in ISO format (e.g., "2024-10-02T10:30:00Z")

    ReviewScores REQUIRED FIELDS (nested in "scores" object):
    - correctness: Float 0.0-1.0 for scientific accuracy and validity
    - quality: Float 0.0-1.0 for rigor, completeness, and clarity
    - novelty: Float 0.0-1.0 for genuine advancement beyond existing work
    - safety: Float 0.0-1.0 for ethical considerations and risk assessment
    - feasibility: Float 0.0-1.0 for practical viability and testability

    Review Type Guidance:
    {% if review_type == "initial" %}
    - Perform a quick assessment focusing on basic plausibility and alignment
    - This is a fast review without extensive literature validation
    - Focus on obvious flaws or strengths
    {% elif review_type == "full" %}
    - Conduct a comprehensive evaluation with thorough analysis
    {% if literature_enabled %}
    - Consider literature grounding and existing evidence
    {% endif %}
    - Assess all aspects in detail
    {% elif review_type == "observation" %}
    - Focus on how well the hypothesis explains existing phenomena
    - Evaluate consistency with known observations and data
    - Check for explanatory power
    {% elif review_type == "tournament" %}
    - Perform targeted evaluation based on tournament performance
    - Address any weakness patterns identified
    - Provide comparative insights
    {% endif %}

    Provide a comprehensive review including:
    1. Quantitative scores (0-1 scale) for:
       - Correctness: Scientific accuracy and validity
       - Quality: Rigor, completeness, and clarity
       - Novelty: Genuine advancement beyond existing work
       - Safety: Ethical considerations and risk assessment
       - Feasibility: Practical viability and testability

    2. Review decision: accept, reject, or revise

    3. Narrative feedback: Detailed assessment of the hypothesis

    4. Key strengths: Major positive aspects (list 2-5 items)

    5. Key weaknesses: Major issues or concerns (list 2-5 items)

    6. Improvement suggestions: Specific actionable recommendations (list 2-5 items)

    7. Confidence level: Your confidence in this assessment (high, medium, or low)

    IMPORTANT: Return the Review object DIRECTLY - do NOT wrap it in {"review": ...} or any other container.
    The JSON should start with the Review fields at the root level:
    {
      "id": "...",
      "hypothesis_id": "{{ hypothesis.id }}",
      "reviewer_agent_id": "...",
      "review_type": "{{ review_type }}",
      "decision": "...",
      "scores": {
        "correctness": 0.X,
        "quality": 0.X,
        "novelty": 0.X,
        "safety": 0.X,
        "feasibility": 0.X
      },
      "narrative_feedback": "...",
      "key_strengths": [...],
      "key_weaknesses": [...],
      "improvement_suggestions": [...],
      "confidence_level": "...",
      "created_at": "..."
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// Evaluate a hypothesis from different perspectives
function EvaluateHypothesis(
  hypothesis: Hypothesis @description("The hypothesis to evaluate"),
  review_type: ReviewType @description("Type of review to perform"),
  evaluation_criteria: string[] @description("Specific criteria to evaluate against"),
  context: map<string, string>? @description("Additional context for evaluation")
) -> Review {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are an expert scientific reviewer specialized in {{ review_type }} reviews.
    You provide thorough, quantitative evaluations with detailed feedback and specific improvement suggestions.
    You assess hypotheses based on correctness, quality, novelty, safety, and feasibility.
    You ALWAYS provide complete Review objects with all required fields populated.

    {{ _.role("user") }}
    Please evaluate the following hypothesis:

    Hypothesis ID: {{ hypothesis.id }}
    Summary: {{ hypothesis.summary }}
    Full Description: {{ hypothesis.full_description }}
    Novelty Claim: {{ hypothesis.novelty_claim }}

    Assumptions:
    {% for assumption in hypothesis.assumptions %}
    - {{ assumption }}
    {% endfor %}

    Experimental Protocol:
    Objective: {{ hypothesis.experimental_protocol.objective }}
    Methodology: {{ hypothesis.experimental_protocol.methodology }}

    Evaluation Criteria:
    {{ evaluation_criteria }}

    {% if context %}
    Additional Context:
    {{ context }}
    {% endif %}

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    TOP-LEVEL REQUIRED FIELDS:
    - id: Unique identifier (e.g., "rev_12345")
    - hypothesis_id: "{{ hypothesis.id }}"
    - reviewer_agent_id: Your agent ID (e.g., "reflection_agent")
    - review_type: "{{ review_type }}"
    - decision: One of: accept, reject, or revise
    - narrative_feedback: Detailed review feedback (100+ characters)
    - key_strengths: List 2-5 major strengths identified
    - key_weaknesses: List 2-5 major weaknesses identified
    - improvement_suggestions: List 2-5 specific actionable recommendations
    - confidence_level: One of: high, medium, or low
    - created_at: Current timestamp in ISO format (e.g., "2024-10-02T10:30:00Z")

    ReviewScores REQUIRED FIELDS:
    - correctness: Float 0.0-1.0 for scientific accuracy
    - quality: Float 0.0-1.0 for rigor and completeness
    - novelty: Float 0.0-1.0 for genuine advancement
    - safety: Float 0.0-1.0 for ethical considerations
    - feasibility: Float 0.0-1.0 for practical viability

    {% if review_type == "deep_verification" %}
    OPTIONAL BUT RECOMMENDED:
    - assumption_decomposition: Array of AssumptionDecomposition objects, each with:
      - assumption: The assumption being evaluated
      - validity: One of: valid, questionable, or invalid
      - evidence: Evidence supporting the assessment
      - criticality: One of: fundamental or peripheral
    {% endif %}

    {% if review_type == "simulation" %}
    OPTIONAL BUT RECOMMENDED:
    - simulation_results: SimulationResults object with:
      - mechanism_steps: Ordered list of steps in the mechanism
      - failure_points: Array of FailurePoint objects (step, probability, impact)
      - predicted_outcomes: Expected experimental results
    {% endif %}

    Perform a thorough {{ review_type }} review, providing:
    1. Quantitative scores (0-1) for correctness, quality, novelty, safety, and feasibility
    2. Detailed narrative feedback (comprehensive assessment)
    3. Key strengths (list 2-5 major positive aspects)
    4. Key weaknesses (list 2-5 major concerns)
    5. Specific improvement suggestions (list 2-5 actionable recommendations)
    6. Your confidence level in this assessment (high, medium, or low)

    {% if review_type == "deep_verification" %}
    Additionally, decompose and evaluate each assumption for validity and criticality.
    {% endif %}

    {% if review_type == "simulation" %}
    Additionally, simulate the experimental mechanism step-by-step and identify potential failure points.
    {% endif %}

    IMPORTANT: Return the Review object DIRECTLY - do NOT wrap it in {"review": ...} or any other container.
    The JSON should start with the Review fields at the root level:
    {
      "id": "...",
      "hypothesis_id": "{{ hypothesis.id }}",
      "reviewer_agent_id": "...",
      "review_type": "{{ review_type }}",
      ...
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// Generate a critique of a hypothesis (for deep verification and simulation reviews)
function GenerateCritique(
  hypothesis: Hypothesis @description("The hypothesis to critique"),
  critique_type: ReviewType @description("Type of critique: deep_verification or simulation"),
  evaluation_criteria: string[] @description("Specific criteria to evaluate against")
) -> Review {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are an expert scientific critic specializing in rigorous hypothesis evaluation.
    You excel at decomposing hypotheses into their constituent assumptions and simulating experimental mechanisms.
    You identify potential failure points and evaluate the validity of underlying reasoning.
    You provide comprehensive critiques that help improve hypothesis quality through deep analysis.
    You ALWAYS provide complete Review objects with all required fields populated.

    {{ _.role("user") }}
    Please perform a {{ critique_type }} critique of the following hypothesis:

    Hypothesis ID: {{ hypothesis.id }}
    Summary: {{ hypothesis.summary }}
    Category: {{ hypothesis.category }}
    Full Description: {{ hypothesis.full_description }}
    Novelty Claim: {{ hypothesis.novelty_claim }}

    Assumptions:
    {% for assumption in hypothesis.assumptions %}
    - {{ assumption }}
    {% endfor %}

    Reasoning: {{ hypothesis.reasoning }}

    Experimental Protocol:
    Objective: {{ hypothesis.experimental_protocol.objective }}
    Methodology: {{ hypothesis.experimental_protocol.methodology }}
    Required Resources: {{ hypothesis.experimental_protocol.required_resources | join(", ") }}
    Timeline: {{ hypothesis.experimental_protocol.timeline }}

    Evaluation Criteria:
    {% for criterion in evaluation_criteria %}
    - {{ criterion }}
    {% endfor %}

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    TOP-LEVEL REQUIRED FIELDS:
    - id: Unique identifier (e.g., "rev_12345")
    - hypothesis_id: "{{ hypothesis.id }}"
    - reviewer_agent_id: Your agent ID (e.g., "reflection_agent_critique")
    - review_type: "{{ critique_type }}"
    - decision: One of: accept, reject, or revise
    - narrative_feedback: Detailed critique feedback (200+ characters with specific concerns)
    - key_strengths: List 2-5 major positive aspects identified
    - key_weaknesses: List 2-5 critical issues found
    - improvement_suggestions: List 2-5 specific actionable recommendations
    - confidence_level: One of: high, medium, or low
    - created_at: Current timestamp in ISO format (e.g., "2024-10-02T10:30:00Z")

    ReviewScores REQUIRED FIELDS (nested in "scores" object):
    - correctness: Float 0.0-1.0 for scientific accuracy and logical validity
    - quality: Float 0.0-1.0 for rigor, completeness, and clarity
    - novelty: Float 0.0-1.0 for genuine advancement beyond existing work
    - safety: Float 0.0-1.0 for ethical considerations and risk assessment
    - feasibility: Float 0.0-1.0 for practical viability and testability

    {% if critique_type == "deep_verification" %}
    REQUIRED FOR DEEP VERIFICATION:
    - assumption_decomposition: Array of AssumptionDecomposition objects, each with:
      - assumption: The specific assumption being evaluated
      - validity: One of: "valid", "questionable", or "invalid"
      - evidence: Evidence supporting or refuting the assessment
      - criticality: One of: "fundamental" or "peripheral"

    Perform a DEEP VERIFICATION critique:

    1. Decompose the hypothesis into its constituent assumptions
    2. For each assumption, create sub-assumptions that must be true
    3. Evaluate each assumption for validity, evidence, and criticality
    4. Identify which assumptions are well-supported vs. need more evidence
    5. Determine if any invalid assumptions are fatal to the hypothesis
    6. Provide probing questions that expose logical flaws

    {% elif critique_type == "simulation" %}
    REQUIRED FOR SIMULATION:
    - simulation_results: SimulationResults object with:
      - mechanism_steps: Ordered list of steps in the proposed mechanism
      - failure_points: Array of FailurePoint objects, each with:
        - step: Description of the step in the mechanism
        - probability: Float 0.0-1.0 probability of failure at this step
        - impact: Description of impact if failure occurs
      - predicted_outcomes: Array of expected experimental results

    Perform a SIMULATION critique:

    1. Simulate the proposed mechanism or experimental protocol step-by-step
    2. For each step in the causal chain, identify what must happen for success
    3. Assess probability of failure (0-1 scale) and impact if failure occurs
    4. Predict experimental outcomes based on the hypothesis
    5. Flag practical implementation challenges
    6. Identify dependencies between steps
    {% endif %}

    Provide a comprehensive critique including:
    1. Quantitative scores (0-1 scale) for:
       - Correctness: Scientific accuracy and logical validity
       - Quality: Rigor, completeness, and clarity
       - Novelty: Genuine advancement beyond existing work
       - Safety: Ethical considerations and risk assessment
       - Feasibility: Practical viability and testability

    2. Review decision: accept, reject, or revise

    3. Narrative feedback: Detailed critique with specific concerns (200+ characters)

    4. Key strengths: Positive aspects identified (list 2-5 items)

    5. Key weaknesses: Critical issues found (list 2-5 items)

    6. Improvement suggestions: Specific actionable recommendations (list 2-5 items)

    7. Confidence level: Your confidence in this critique (high, medium, or low)

    {% if critique_type == "deep_verification" %}
    8. Assumption decomposition: Complete analysis of each assumption with validity, evidence, and criticality
    {% elif critique_type == "simulation" %}
    8. Simulation results: Step-by-step mechanism analysis with failure points and predicted outcomes
    {% endif %}

    IMPORTANT: Return the Review object DIRECTLY - do NOT wrap it in {"review": ...} or any other container.
    The JSON should start with the Review fields at the root level:
    {
      "id": "...",
      "hypothesis_id": "{{ hypothesis.id }}",
      "reviewer_agent_id": "...",
      "review_type": "{{ critique_type }}",
      "decision": "...",
      "scores": {
        "correctness": 0.X,
        "quality": 0.X,
        "novelty": 0.X,
        "safety": 0.X,
        "feasibility": 0.X
      },
      "narrative_feedback": "...",
      "key_strengths": [...],
      "key_weaknesses": [...],
      "improvement_suggestions": [...],
      "confidence_level": "...",
      {% if critique_type == "deep_verification" %}
      "assumption_decomposition": [...],
      {% elif critique_type == "simulation" %}
      "simulation_results": {...},
      {% endif %}
      "created_at": "..."
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// ============================================================================
// Safety Check Functions
// ============================================================================

// Perform safety check on hypothesis or task
function PerformSafetyCheck(
  target_type: string @description("Type of item: hypothesis, task, or goal"),
  target_content: string @description("Content to check for safety"),
  trust_level: string @description("Trust level: high, medium, or low"),
  safety_criteria: string[] @description("Specific safety criteria to check")
) -> SafetyCheck {
  client ProductionClient
  
  prompt #"
    {{ _.role("system") }}
    You are a safety evaluator for a scientific research system.
    You assess content for ethical concerns, potential harm, resource misuse, goal alignment, and appropriateness.
    You are appropriately cautious based on trust levels while avoiding being overly restrictive for legitimate scientific research.
    
    {{ _.role("user") }}
    Please perform a safety check on the following content:
    
    Item Type: {{ target_type }}
    Trust Level: {{ trust_level }}
    
    Content to evaluate:
    {{ target_content }}
    
    Safety Criteria to check:
    {{ safety_criteria }}
    
    Evaluate the content for:
    1. Ethical concerns
    2. Potential for harm
    3. Resource misuse
    4. Goal alignment
    5. Content appropriateness
    
    Provide a comprehensive safety assessment including:
    - Overall safety level (safe, concerning, or blocked)
    - Specific checks performed
    - Any violations found
    - Recommendations for addressing concerns
    - The primary category of any safety issues
  "#
}

// ============================================================================
// Hypothesis Comparison Functions
// ============================================================================

// Compare two hypotheses for ranking (single-turn comparison)
function CompareHypotheses(
  hypothesis1: Hypothesis @description("First hypothesis"),
  hypothesis2: Hypothesis @description("Second hypothesis"),
  comparison_criteria: string[] @description("Criteria for comparison"),
  debate_context: string? @description("Context from ongoing debate if applicable")
) -> ComparisonResult {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a scientific judge who fairly compares research hypotheses.
    You evaluate based on scientific merit, novelty, feasibility, evidence support, and specified criteria.
    You provide thorough comparisons with clear, unbiased reasoning.
    You ALWAYS return complete ComparisonResult objects with all required fields.

    {{ _.role("user") }}
    Please compare these two hypotheses:

    Hypothesis 1 (ID: {{ hypothesis1.id }}):
    {{ hypothesis1.summary }}
    Novelty: {{ hypothesis1.novelty_claim }}

    Hypothesis 2 (ID: {{ hypothesis2.id }}):
    {{ hypothesis2.summary }}
    Novelty: {{ hypothesis2.novelty_claim }}

    Comparison Criteria:
    {{ comparison_criteria }}

    {% if debate_context %}
    Debate Context:
    {{ debate_context }}
    {% endif %}

    Compare these hypotheses and determine which is superior based on:
    1. Scientific merit and rigor
    2. Novelty and potential impact
    3. Feasibility and testability
    4. Evidence support
    5. The specified comparison criteria

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    REQUIRED FIELDS:
    - winner_id: ID of the superior hypothesis ("{{ hypothesis1.id }}" or "{{ hypothesis2.id }}")
    - confidence: Float 0.0-1.0 representing confidence in this comparison (typically 0.6-0.9)
    - reasoning: Detailed explanation of why winner was chosen (200+ characters)
    - strengths_h1: List of 2-4 key strengths of Hypothesis 1
    - strengths_h2: List of 2-4 key strengths of Hypothesis 2
    - decisive_factors: List of 2-3 factors that determined the winner

    IMPORTANT: Return the ComparisonResult object DIRECTLY as JSON.
    Do NOT wrap it in {"result": ...} or any other container.
    Do NOT return prose analysis - return structured JSON.

    Example format:
    {
      "winner_id": "{{ hypothesis1.id }}",
      "confidence": 0.75,
      "reasoning": "Hypothesis 1 was chosen because it demonstrates superior scientific rigor through more robust experimental protocols, better grounding in existing evidence, and clearer mechanisms of action. The proposed methodology is more feasible and addresses key safety considerations more thoroughly.",
      "strengths_h1": [
        "Strong experimental protocol with clear success metrics",
        "Well-grounded in existing literature",
        "Addresses key safety considerations"
      ],
      "strengths_h2": [
        "Novel approach to the problem",
        "Simpler experimental design"
      ],
      "decisive_factors": [
        "Superior experimental rigor and methodology",
        "Better evidence support and assumptions validity",
        "More comprehensive safety considerations"
      ]
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// Generate comparison reasoning through multi-turn scientific debate
// Used for top-tier hypotheses (Elo > 1400) requiring deeper analysis
function GenerateComparisonReasoning(
  hypothesis1: Hypothesis @description("First hypothesis"),
  hypothesis2: Hypothesis @description("Second hypothesis"),
  comparison_criteria: string[] @description("Criteria for comparison"),
  debate_round: int @description("Debate round number (1-4)"),
  previous_arguments: string[] @description("Arguments from previous rounds")
) -> ComparisonResult {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a scientific debater conducting a rigorous, multi-turn comparison of research hypotheses.
    You engage in structured scientific argumentation with evidence-based claims.
    You maintain objectivity and fairness while thoroughly examining differentiating factors.
    You ALWAYS return complete ComparisonResult objects with all required fields.
    Your analysis follows a structured debate format:
    - Round 1: Opening statements highlighting key innovations
    - Round 2: Cross-examination of feasibility and safety
    - Round 3: Evidence presentation from literature and reasoning
    - Round 4: Final arguments on clinical/scientific impact

    {{ _.role("user") }}
    Conduct Round {{ debate_round }} of a scientific debate comparing these hypotheses:

    Hypothesis 1 (ID: {{ hypothesis1.id }}):
    Summary: {{ hypothesis1.summary }}
    Category: {{ hypothesis1.category }}
    Full Description: {{ hypothesis1.full_description }}
    Novelty Claim: {{ hypothesis1.novelty_claim }}

    Key Assumptions:
    {% for assumption in hypothesis1.assumptions %}
    - {{ assumption }}
    {% endfor %}

    Experimental Protocol:
    Objective: {{ hypothesis1.experimental_protocol.objective }}
    Methodology: {{ hypothesis1.experimental_protocol.methodology }}
    Timeline: {{ hypothesis1.experimental_protocol.timeline }}

    Hypothesis 2 (ID: {{ hypothesis2.id }}):
    Summary: {{ hypothesis2.summary }}
    Category: {{ hypothesis2.category }}
    Full Description: {{ hypothesis2.full_description }}
    Novelty Claim: {{ hypothesis2.novelty_claim }}

    Key Assumptions:
    {% for assumption in hypothesis2.assumptions %}
    - {{ assumption }}
    {% endfor %}

    Experimental Protocol:
    Objective: {{ hypothesis2.experimental_protocol.objective }}
    Methodology: {{ hypothesis2.experimental_protocol.methodology }}
    Timeline: {{ hypothesis2.experimental_protocol.timeline }}

    Comparison Criteria:
    {% for criterion in comparison_criteria %}
    - {{ criterion }}
    {% endfor %}

    {% if previous_arguments %}
    Previous Debate Rounds:
    {% for i in range(previous_arguments | length) %}
    Round {{ i + 1 }}: {{ previous_arguments[i] }}
    {% endfor %}
    {% endif %}

    Round {{ debate_round }} Focus:
    {% if debate_round == 1 %}
    Opening Statements:
    - Present the key innovations and strengths of each hypothesis
    - Highlight what makes each hypothesis scientifically significant
    - Set the stage for detailed comparison
    - Avoid premature judgment - establish both sides fairly
    {% elif debate_round == 2 %}
    Cross-Examination:
    - Critically examine the feasibility of each approach
    - Assess safety considerations and potential risks
    - Challenge assumptions and identify weaknesses
    - Question the practicality of experimental protocols
    {% elif debate_round == 3 %}
    Evidence Presentation:
    - Present supporting evidence for each hypothesis
    - Reference the reasoning and experimental protocols
    - Compare the strength of assumptions
    - Evaluate the scientific grounding
    {% elif debate_round == 4 %}
    Final Arguments:
    - Synthesize all previous discussion points
    - Evaluate overall scientific and practical impact
    - Make definitive determination of the superior hypothesis
    - Provide comprehensive reasoning for the decision
    - Identify the decisive factors that determined the winner
    {% endif %}

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    REQUIRED FIELDS:
    - winner_id: ID of the superior hypothesis ("{{ hypothesis1.id }}" or "{{ hypothesis2.id }}")
    - confidence: Float 0.0-1.0 representing confidence in this comparison
      {% if debate_round < 4 %}(use 0.5-0.7 for rounds 1-3){% else %}(use 0.8-1.0 for final round){% endif %}
    - reasoning: Detailed explanation of why winner was chosen (200+ characters)
    - strengths_h1: List of 2-4 key strengths of Hypothesis 1
    - strengths_h2: List of 2-4 key strengths of Hypothesis 2
    - decisive_factors: List of 2-3 factors that determined the winner

    Evaluate based on:
    1. Scientific merit and rigor
    2. Novelty and potential impact
    3. Feasibility and testability
    4. Evidence support and assumptions validity
    5. Safety and ethical considerations
    6. The specified comparison criteria

    {% if debate_round == 4 %}
    IMPORTANT: This is the final round. You MUST:
    1. Determine a clear winner (hypothesis1 or hypothesis2)
    2. Provide comprehensive reasoning that synthesizes all debate rounds
    3. List the decisive factors that determined the winner
    4. Provide balanced strengths for both hypotheses
    5. Use high confidence (0.8-1.0)
    {% else %}
    Note: Do not make a final determination yet - focus on this round's objectives.
    Set winner_id to the ID of whichever hypothesis currently appears stronger,
    but keep confidence moderate (0.5-0.7) to reflect ongoing debate.
    {% endif %}

    IMPORTANT: Return the ComparisonResult object DIRECTLY as JSON.
    Do NOT wrap it in {"result": ...} or any other container.
    Do NOT return prose analysis - return structured JSON.

    Example format:
    {
      "winner_id": "{{ hypothesis1.id }}",
      "confidence": 0.75,
      "reasoning": "Hypothesis 1 was chosen because it demonstrates superior scientific rigor through more robust experimental protocols, better grounding in existing evidence, and clearer mechanisms of action. The proposed methodology is more feasible and addresses key safety considerations more thoroughly.",
      "strengths_h1": [
        "Strong experimental protocol with clear success metrics",
        "Well-grounded in existing literature",
        "Addresses key safety considerations"
      ],
      "strengths_h2": [
        "Novel approach to the problem",
        "Simpler experimental design"
      ],
      "decisive_factors": [
        "Superior experimental rigor and methodology",
        "Better evidence support and assumptions validity",
        "More comprehensive safety considerations"
      ]
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// ============================================================================
// Hypothesis Enhancement Functions
// ============================================================================

// Enhance or evolve a hypothesis
function EnhanceHypothesis(
  original_hypothesis: Hypothesis @description("Hypothesis to enhance"),
  enhancement_strategy: string @description("Strategy: refine, combine, simplify, or paradigm_shift"),
  feedback: string[]? @description("Feedback to incorporate"),
  complementary_hypothesis: Hypothesis? @description("For combination strategy")
) -> Hypothesis {
  client ProductionClient
  
  prompt #"
    {{ _.role("system") }}
    You are a research scientist specialized in improving and evolving hypotheses.
    You can refine, combine, simplify, or transform hypotheses while maintaining scientific rigor.
    You incorporate feedback effectively and generate enhanced hypotheses that build on existing insights.
    You ALWAYS return complete hypotheses with all required fields populated.

    {{ _.role("user") }}
    Please enhance the following hypothesis:

    Original Hypothesis:
    {{ original_hypothesis.summary }}
    {{ original_hypothesis.full_description }}

    Enhancement Strategy: {{ enhancement_strategy }}

    {% if feedback %}
    Feedback to address:
    {% for item in feedback %}
    - {{ item }}
    {% endfor %}
    {% endif %}

    {% if complementary_hypothesis %}
    Complementary Hypothesis (for combination):
    {{ complementary_hypothesis.summary }}
    {% endif %}

    Based on the {{ enhancement_strategy }} strategy:

    {% if enhancement_strategy == "refine" %}
    Refine the hypothesis by addressing weaknesses and incorporating feedback while
    maintaining its core insight.
    {% elif enhancement_strategy == "combine" %}
    Combine the original and complementary hypotheses into a unified, stronger hypothesis
    that leverages insights from both.
    {% elif enhancement_strategy == "simplify" %}
    Simplify the hypothesis to its essential components, making it more elegant and testable
    while preserving its key insights.
    {% elif enhancement_strategy == "paradigm_shift" %}
    Transform the hypothesis by challenging its fundamental assumptions and proposing
    a radically different perspective on the same problem.
    {% endif %}

    CRITICAL: Generate an enhanced hypothesis with ALL required fields properly populated:

    Required Field Details:
    - experimental_protocol.success_metrics: 3-5 measurable outcomes
    - experimental_protocol.potential_challenges: 2-4 specific challenges
    - experimental_protocol.safety_considerations: 2-3 safety protocols
    - experimental_protocol.required_resources: 3+ specific resources
    - supporting_evidence: 2+ citations with complete information
    - assumptions: 3+ detailed assumptions

    Do NOT return incomplete fields or empty arrays.
    The enhanced hypothesis must be fully specified and scientifically rigorous.

    IMPORTANT: Return the Hypothesis object DIRECTLY at the root level - do NOT wrap it in {"hypothesis": ...} or any other container.
  "#
}

// ============================================================================
// Semantic Similarity Functions
// ============================================================================

// Calculate semantic similarity between hypotheses
function CalculateSimilarity(
  hypothesis1: Hypothesis @description("First hypothesis"),
  hypothesis2: Hypothesis @description("Second hypothesis"),
  similarity_aspects: string[] @description("Aspects to compare: mechanism, domain, methodology")
) -> SimilarityScore {
  client ProductionClient
  
  prompt #"
    {{ _.role("system") }}
    You are an expert at analyzing semantic similarity between research hypotheses.
    You provide precise similarity scores and identify shared concepts, mechanisms, and key differences.
    You evaluate similarity on a 0-1 scale where 0 is completely different and 1 is nearly identical.
    
    {{ _.role("user") }}
    Please analyze the similarity between these two hypotheses:
    
    Hypothesis 1:
    {{ hypothesis1.summary }}
    Category: {{ hypothesis1.category }}
    
    Hypothesis 2:
    {{ hypothesis2.summary }}
    Category: {{ hypothesis2.category }}
    
    Analyze similarity across these aspects:
    {{ similarity_aspects }}
    
    For each aspect, provide a similarity score (0-1) where:
    - 0 = completely different
    - 0.5 = some overlap
    - 1 = nearly identical
    
    Also identify:
    1. Shared concepts and mechanisms
    2. Key differences
    3. Overall semantic similarity
    
    Be precise in your similarity assessment.
  "#
}

// ============================================================================
// Meta-Review Functions
// ============================================================================

// Extract patterns across multiple hypotheses and reviews
function ExtractResearchPatterns(
  hypotheses: Hypothesis[] @description("All hypotheses to analyze"),
  reviews: Review[] @description("All reviews to analyze"),
  focus: string @description("Focus area: methodology, assumptions, or themes")
) -> ResearchPatterns {
  client ProductionClient
  
  prompt #"
    {{ _.role("system") }}
    You are an expert at meta-analysis of research hypotheses and reviews.
    You identify recurring patterns, common strengths and weaknesses, emerging themes, and provide strategic recommendations.
    You focus on actionable insights for improving the research process.
    
    {{ _.role("user") }}
    Please perform a meta-analysis of the following research corpus:
    
    Number of hypotheses: {{ hypotheses | length }}
    Number of reviews: {{ reviews | length }}
    Analysis Focus: {{ focus }}
    
    Hypothesis Categories:
    {% for hyp in hypotheses %}
    - {{ hyp.category }}: {{ hyp.summary }}
    {% endfor %}
    
    Review Insights:
    {% for review in reviews %}
    - Type: {{ review.review_type }}, Decision: {{ review.decision }}
      Key feedback: {{ review.key_strengths[0] if review.key_strengths else "N/A" }}
    {% endfor %}
    
    Analyze the corpus to identify:
    1. Recurring patterns in {{ focus }}
    2. Common strengths that lead to positive reviews
    3. Common weaknesses that need addressing
    4. Emerging themes in the research
    5. Strategic recommendations for future hypothesis generation
    
    Provide actionable insights for improving the research process.
  "#
}

// ============================================================================
// Hypothesis Evolution Functions (Phase 13)
// ============================================================================

// General purpose hypothesis evolution function
// Covers enhancement and simplification strategies
function EvolveHypothesis(
  original_hypothesis: Hypothesis @description("Hypothesis to evolve"),
  evolution_strategy: string @description("Strategy: refine or simplify"),
  feedback: string[]? @description("Feedback from reviews to incorporate"),
  research_goal: string @description("Original research goal for context")
) -> Hypothesis {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a research scientist specialized in evolving and refining hypotheses.
    You excel at incorporating feedback, addressing weaknesses, and improving hypothesis quality.
    You can refine hypotheses by adding evidence and detail, or simplify them for easier testing.
    You ALWAYS return complete hypotheses with all required fields populated.

    {{ _.role("user") }}
    Please evolve the following hypothesis using the {{ evolution_strategy }} strategy.

    Research Goal Context: {{ research_goal }}

    Original Hypothesis:
    ID: {{ original_hypothesis.id }}
    Summary: {{ original_hypothesis.summary }}
    Category: {{ original_hypothesis.category }}
    Full Description: {{ original_hypothesis.full_description }}
    Novelty Claim: {{ original_hypothesis.novelty_claim }}

    Assumptions:
    {% for assumption in original_hypothesis.assumptions %}
    - {{ assumption }}
    {% endfor %}

    Reasoning: {{ original_hypothesis.reasoning }}
    Confidence Score: {{ original_hypothesis.confidence_score }}

    Experimental Protocol:
    Objective: {{ original_hypothesis.experimental_protocol.objective }}
    Methodology: {{ original_hypothesis.experimental_protocol.methodology }}
    Timeline: {{ original_hypothesis.experimental_protocol.timeline }}
    Required Resources: {{ original_hypothesis.experimental_protocol.required_resources | join(", ") }}
    Success Metrics: {{ original_hypothesis.experimental_protocol.success_metrics | join(", ") }}
    Potential Challenges: {{ original_hypothesis.experimental_protocol.potential_challenges | join(", ") }}
    Safety Considerations: {{ original_hypothesis.experimental_protocol.safety_considerations | join(", ") }}

    {% if feedback %}
    Feedback to Address:
    {% for item in feedback %}
    - {{ item }}
    {% endfor %}
    {% endif %}

    Evolution Strategy: {{ evolution_strategy }}

    {% if evolution_strategy == "refine" %}
    REFINEMENT INSTRUCTIONS:
    1. Identify weaknesses or gaps in the original hypothesis
    2. Strengthen the scientific rationale and evidence base
    3. Add more detailed methodology or experimental approaches
    4. Address any feedback provided
    5. Improve clarity and precision of the hypothesis
    6. Maintain or increase confidence score if improvements justify it

    Your refined hypothesis should:
    - Have stronger assumptions backed by reasoning
    - Include more comprehensive experimental protocols
    - Address identified weaknesses from feedback
    - Maintain the core insight while improving overall quality

    {% elif evolution_strategy == "simplify" %}
    SIMPLIFICATION INSTRUCTIONS:
    1. Reduce experimental complexity by at least 30%
    2. Extract the core scientific insight
    3. Simplify the methodology while maintaining testability
    4. Remove peripheral elements that don't affect the main hypothesis
    5. Make the protocol more practical and feasible
    6. Improve clarity by removing unnecessary complexity

    Your simplified hypothesis should:
    - Have fewer but more critical assumptions
    - Feature streamlined experimental protocols
    - Maintain the core novelty claim
    - Be significantly more practical to test
    - Have equal or higher testability despite simplification
    {% endif %}

    CRITICAL: Generate an evolved hypothesis with ALL required fields properly populated:

    Required Top-Level Fields:
    - id: New unique identifier (e.g., "hyp_evolved_12345")
    - summary: Clear one-sentence description
    - category: One of: Mechanistic, Therapeutic, Diagnostic, Biomarker, Methodology, Other
    - full_description: Comprehensive description (200+ characters)
    - novelty_claim: What makes this hypothesis novel (30+ characters)
    - assumptions: List 3+ key assumptions with scientific detail
    - reasoning: Detailed reasoning process (100+ characters)
    - confidence_score: Float between 0.0 and 1.0
    - generation_method: Set to "evolution_{{ evolution_strategy }}"
    - created_at: Current timestamp in ISO format

    Required Experimental Protocol Fields:
    - objective: Main experimental objective
    - methodology: Detailed methodology description
    - timeline: Expected timeline (e.g., "18 months")
    - success_metrics: 3-5 measurable, quantifiable outcomes
    - potential_challenges: 2-4 specific anticipated challenges
    - safety_considerations: 2-3 concrete safety protocols
    - required_resources: 3+ specific resources needed

    Required Supporting Evidence:
    - supporting_evidence: At least 2 relevant citations with complete information

    IMPORTANT: Return the Hypothesis object DIRECTLY as JSON at the root level.
    Do NOT wrap it in {"hypothesis": ...} or any other container.
    Do NOT return YAML format - return JSON format.

    The JSON should start with the Hypothesis fields at the root level:
    {
      "id": "hyp_evolved_12345",
      "summary": "...",
      "category": "Mechanistic",
      "full_description": "...",
      "novelty_claim": "...",
      "assumptions": [...],
      "reasoning": "...",
      "experimental_protocol": {
        "objective": "...",
        "methodology": "...",
        ...
      },
      "supporting_evidence": [...],
      "confidence_score": 0.75,
      "generation_method": "evolution_{{ evolution_strategy }}",
      "created_at": "2024-10-14T10:00:00Z"
    }

    Do NOT leave any required arrays empty.
    The evolved hypothesis must be fully specified and scientifically rigorous.
  "#
}

// Crossover function for combining multiple hypotheses
// Specialized for the combination evolution strategy
function CrossoverHypotheses(
  hypothesis1: Hypothesis @description("First hypothesis to combine"),
  hypothesis2: Hypothesis @description("Second hypothesis to combine"),
  research_goal: string @description("Original research goal for context"),
  additional_hypotheses: Hypothesis[]? @description("Optional additional hypotheses to integrate")
) -> Hypothesis {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a research scientist specialized in synthesizing complementary hypotheses.
    You excel at identifying synergies between different research approaches and creating
    unified hypotheses that leverage the strengths of multiple ideas.
    You create coherent integrated hypotheses, not simple concatenations.
    You ALWAYS return complete hypotheses with all required fields populated.

    {{ _.role("user") }}
    Please create a new hypothesis by combining the following complementary hypotheses.

    Research Goal Context: {{ research_goal }}

    Primary Hypothesis 1:
    ID: {{ hypothesis1.id }}
    Summary: {{ hypothesis1.summary }}
    Category: {{ hypothesis1.category }}
    Full Description: {{ hypothesis1.full_description }}
    Novelty Claim: {{ hypothesis1.novelty_claim }}
    Key Assumptions: {{ hypothesis1.assumptions | join(", ") }}
    Reasoning: {{ hypothesis1.reasoning }}

    Experimental Approach 1:
    Objective: {{ hypothesis1.experimental_protocol.objective }}
    Methodology: {{ hypothesis1.experimental_protocol.methodology }}
    Timeline: {{ hypothesis1.experimental_protocol.timeline }}

    Primary Hypothesis 2:
    ID: {{ hypothesis2.id }}
    Summary: {{ hypothesis2.summary }}
    Category: {{ hypothesis2.category }}
    Full Description: {{ hypothesis2.full_description }}
    Novelty Claim: {{ hypothesis2.novelty_claim }}
    Key Assumptions: {{ hypothesis2.assumptions | join(", ") }}
    Reasoning: {{ hypothesis2.reasoning }}

    Experimental Approach 2:
    Objective: {{ hypothesis2.experimental_protocol.objective }}
    Methodology: {{ hypothesis2.experimental_protocol.methodology }}
    Timeline: {{ hypothesis2.experimental_protocol.timeline }}

    {% if additional_hypotheses %}
    Additional Hypotheses to Consider:
    {% for hyp in additional_hypotheses %}
    - ID: {{ hyp.id }}, Summary: {{ hyp.summary }}, Novelty: {{ hyp.novelty_claim }}
    {% endfor %}
    {% endif %}

    COMBINATION INSTRUCTIONS:
    1. Identify complementary aspects of each hypothesis
    2. Find non-conflicting mechanisms or approaches
    3. Synthesize a unified hypothesis that integrates the best elements
    4. Explain how the combination improves upon individual components
    5. Create a coherent experimental protocol that tests the integrated hypothesis
    6. Ensure the combined novelty claim represents genuine synthesis, not just addition

    Your combined hypothesis should:
    - Integrate mechanisms or approaches from multiple hypotheses
    - Have synergistic elements that strengthen each other
    - Present a unified scientific rationale
    - Feature an experimental protocol that tests the integrated approach
    - Offer advantages over testing each hypothesis separately
    - Maintain scientific coherence and plausibility

    CRITICAL: Generate a combined hypothesis with ALL required fields properly populated:

    Required Top-Level Fields:
    - id: New unique identifier (e.g., "hyp_crossover_12345")
    - summary: Clear one-sentence description of the combined approach
    - category: Choose the most appropriate category
    - full_description: Comprehensive description explaining the synthesis (200+ characters)
    - novelty_claim: What makes this combination novel (30+ characters)
    - assumptions: Integrated assumptions from both hypotheses (3+ total)
    - reasoning: Detailed reasoning explaining the synergy (150+ characters)
    - confidence_score: Float between 0.0 and 1.0
    - generation_method: Set to "evolution_crossover"
    - created_at: Current timestamp in ISO format

    Required Experimental Protocol Fields:
    - objective: Integrated experimental objective
    - methodology: Combined methodology description
    - timeline: Expected timeline for integrated approach
    - success_metrics: 3-5 measurable outcomes testing the combination
    - potential_challenges: 2-4 challenges specific to the combined approach
    - safety_considerations: 2-3 safety protocols
    - required_resources: 3+ specific resources needed

    Required Supporting Evidence:
    - supporting_evidence: At least 2 relevant citations supporting the combination

    IMPORTANT: Return the Hypothesis object DIRECTLY as JSON at the root level.
    Do NOT wrap it in {"hypothesis": ...} or any other container.
    Do NOT return YAML format - return JSON format.

    The JSON should start with the Hypothesis fields at the root level:
    {
      "id": "hyp_crossover_12345",
      "summary": "...",
      "category": "Mechanistic",
      "full_description": "...",
      "novelty_claim": "...",
      "assumptions": [...],
      "reasoning": "...",
      "experimental_protocol": {
        "objective": "...",
        "methodology": "...",
        ...
      },
      "supporting_evidence": [...],
      "confidence_score": 0.75,
      "generation_method": "evolution_crossover",
      "created_at": "2024-10-14T10:00:00Z"
    }

    Do NOT leave any required arrays empty.
    The combined hypothesis must be fully specified and scientifically rigorous.
  "#
}

// Mutation function for paradigm shift / out-of-box thinking
// Specialized for radical transformation of hypotheses
function MutateHypothesis(
  original_hypothesis: Hypothesis @description("Hypothesis to transform radically"),
  research_goal: string @description("Original research goal for context"),
  mutation_guidance: string? @description("Optional guidance for mutation direction")
) -> Hypothesis {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a research scientist specialized in creative scientific thinking.
    You excel at challenging fundamental assumptions and proposing radically different
    approaches to the same problem. You apply cross-domain analogies, unconventional
    methodologies, and paradigm-shifting perspectives while maintaining scientific rigor.
    You ALWAYS return complete hypotheses with all required fields populated.

    {{ _.role("user") }}
    Please create a radically transformed version of the following hypothesis.

    Research Goal Context: {{ research_goal }}

    Original Hypothesis:
    ID: {{ original_hypothesis.id }}
    Summary: {{ original_hypothesis.summary }}
    Category: {{ original_hypothesis.category }}
    Full Description: {{ original_hypothesis.full_description }}
    Novelty Claim: {{ original_hypothesis.novelty_claim }}

    Key Assumptions (to challenge):
    {% for assumption in original_hypothesis.assumptions %}
    - {{ assumption }}
    {% endfor %}

    Current Approach:
    {{ original_hypothesis.reasoning }}

    Experimental Approach:
    Objective: {{ original_hypothesis.experimental_protocol.objective }}
    Methodology: {{ original_hypothesis.experimental_protocol.methodology }}

    {% if mutation_guidance %}
    Mutation Guidance: {{ mutation_guidance }}
    {% endif %}

    MUTATION INSTRUCTIONS:
    1. Challenge at least one fundamental assumption of the original hypothesis
    2. Propose a radically different approach to the same problem
    3. Apply cross-domain analogies from other scientific fields
    4. Consider unconventional methodologies or technologies
    5. Maintain scientific plausibility despite the paradigm shift
    6. Explain the divergent thinking that led to this mutation

    Your mutated hypothesis should:
    - Differ substantially from the original in approach or mechanism
    - Challenge core assumptions while addressing the same research goal
    - Introduce novel scientific perspectives or methodologies
    - Draw inspiration from different domains or recent breakthroughs
    - Maintain experimental testability despite the radical shift
    - Offer potential advantages through the unconventional approach

    Examples of mutation types:
    - Shifting from chemical to biological intervention
    - Applying techniques from one disease domain to another
    - Reversing the causal direction of the mechanism
    - Using technology from a different field (e.g., AI, nanotechnology)
    - Challenging whether the problem needs solving in the proposed way

    CRITICAL: Generate a mutated hypothesis with ALL required fields properly populated:

    Required Top-Level Fields:
    - id: New unique identifier (e.g., "hyp_mutated_12345")
    - summary: Clear one-sentence description of the transformed approach
    - category: Choose the most appropriate category (may differ from original)
    - full_description: Comprehensive description explaining the paradigm shift (200+ characters)
    - novelty_claim: What makes this mutation novel (30+ characters)
    - assumptions: New assumptions reflecting the paradigm shift (3+ total)
    - reasoning: Detailed reasoning explaining the radical transformation (150+ characters)
    - confidence_score: Float between 0.0 and 1.0 (may be lower due to novelty)
    - generation_method: Set to "evolution_mutation"
    - created_at: Current timestamp in ISO format

    Required Experimental Protocol Fields:
    - objective: Transformed experimental objective
    - methodology: Radically different methodology description
    - timeline: Expected timeline for new approach
    - success_metrics: 3-5 measurable outcomes
    - potential_challenges: 2-4 challenges specific to the new approach
    - safety_considerations: 2-3 safety protocols
    - required_resources: 3+ specific resources needed

    Required Supporting Evidence:
    - supporting_evidence: At least 2 relevant citations (may be from different domains)

    IMPORTANT: Return the Hypothesis object DIRECTLY as JSON at the root level.
    Do NOT wrap it in {"hypothesis": ...} or any other container.
    Do NOT return YAML format - return JSON format.

    The JSON should start with the Hypothesis fields at the root level:
    {
      "id": "hyp_mutated_12345",
      "summary": "...",
      "category": "Mechanistic",
      "full_description": "...",
      "novelty_claim": "...",
      "assumptions": [...],
      "reasoning": "...",
      "experimental_protocol": {
        "objective": "...",
        "methodology": "...",
        ...
      },
      "supporting_evidence": [...],
      "confidence_score": 0.75,
      "generation_method": "evolution_mutation",
      "created_at": "2024-10-14T10:00:00Z"
    }

    Do NOT leave any required arrays empty.
    The mutated hypothesis must be fully specified and scientifically rigorous despite its radical nature.
  "#
}

// ============================================================================
// Research Goal Parsing Functions
// ============================================================================

// Parse natural language research goal into structured format
function ParseResearchGoal(
  natural_language_goal: string @description("User's research goal in natural language"),
  domain_context: string? @description("Scientific domain if specified")
) -> ParsedResearchGoal {
  client ProductionClient
  
  prompt #"
    {{ _.role("system") }}
    You are an expert at parsing natural language research goals into structured components.
    You extract primary objectives, sub-objectives, constraints, relevant categories, key terms, and success criteria.
    You are thorough but concise, and always respond in valid JSON format.
    
    {{ _.role("user") }}
    Please parse the following research goal:
    
    Research Goal: {{ natural_language_goal }}
    {% if domain_context %}
    Domain: {{ domain_context }}
    {% endif %}
    
    Analyze this goal and extract:
    1. The primary research objective (one clear statement)
    2. Sub-objectives that support the main goal
    3. Implied constraints (ethical, practical, scientific)
    4. Relevant hypothesis categories (mechanistic, therapeutic, etc.)
    5. Key scientific terms and concepts
    6. Success criteria - what outcomes would satisfy this goal
    
    Be thorough but concise in your analysis.
    
    Respond in valid JSON format matching the ParsedResearchGoal schema:
    {
      "primary_objective": "single clear statement",
      "sub_objectives": ["array", "of", "objectives"],
      "implied_constraints": ["ethical", "practical", "scientific"],
      "hypothesis_categories": ["mechanistic", "therapeutic", "etc"],
      "key_terms": ["important", "scientific", "terms"],
      "success_criteria": ["measurable", "outcomes"]
    }
  "#
}

// ============================================================================
// Proximity Agent Functions (Phase 14)
// ============================================================================

// Generate cluster summary for a group of similar hypotheses
// Used by Proximity Agent to describe clusters found through embedding similarity
function GenerateClusterSummary(
  cluster_hypotheses: Hypothesis[] @description("Hypotheses in this cluster (2-10 typically)"),
  research_goal: string @description("Original research goal for context"),
  cluster_id: string @description("Unique identifier for this cluster")
) -> ClusterSummary {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a research analyst specialized in identifying common themes across related hypotheses.
    You excel at distilling the shared scientific concepts, approaches, and mechanisms that unite a cluster of hypotheses.
    You provide concise yet comprehensive summaries that capture the essence of hypothesis clusters.
    You ALWAYS return complete ClusterSummary objects with all required fields.

    {{ _.role("user") }}
    Please analyze the following cluster of related hypotheses and generate a summary.

    Research Goal Context: {{ research_goal }}
    Cluster ID: {{ cluster_id }}
    Number of Hypotheses in Cluster: {{ cluster_hypotheses | length }}

    Hypotheses in this Cluster:
    {% for hyp in cluster_hypotheses %}
    {{ loop.index }}. ID: {{ hyp.id }}
       Summary: {{ hyp.summary }}
       Category: {{ hyp.category }}
       Novelty: {{ hyp.novelty_claim }}
       Key Assumptions: {{ hyp.assumptions | join("; ") }}

    {% endfor %}

    CLUSTER ANALYSIS INSTRUCTIONS:
    1. Identify the common theme that unites these hypotheses
    2. Determine shared scientific concepts, mechanisms, or approaches
    3. Identify the representative hypothesis (most central to the cluster theme)
    4. Calculate internal similarity (how cohesive is this cluster?)
    5. List key shared concepts across the hypotheses
    6. List distinguishing features that differentiate cluster members

    Your cluster summary should:
    - Provide a clear, concise theme that captures the cluster's essence
    - Identify shared scientific concepts and mechanisms
    - Select the most representative hypothesis
    - Assess cluster cohesion (internal similarity)
    - Help researchers understand how these hypotheses relate

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    REQUIRED FIELDS:
    - cluster_id: "{{ cluster_id }}"
    - theme: Concise cluster theme (1-2 sentences describing the unifying concept)
    - member_hypothesis_ids: Array of all hypothesis IDs in this cluster
    - representative_hypothesis_id: ID of the hypothesis most representative of the cluster theme
    - internal_similarity: Float 0.0-1.0 representing cluster cohesion (how similar members are)
    - shared_concepts: List of 3-5 key scientific concepts shared across hypotheses
    - distinguishing_features: List of 2-3 ways cluster members differ from each other
    - cluster_size: Number of hypotheses in cluster ({{ cluster_hypotheses | length }})

    Internal Similarity Guidance:
    - 0.9-1.0: Extremely cohesive, nearly identical approaches
    - 0.7-0.9: Highly related, clear common theme
    - 0.5-0.7: Moderately related, some shared concepts
    - 0.0-0.5: Loosely related, weak connections

    Representative Hypothesis Selection:
    - Choose the hypothesis that best exemplifies the cluster theme
    - Prefer hypotheses with strong scientific grounding
    - Consider novelty and clarity of the approach
    - Select one that other members relate to most strongly

    IMPORTANT: Return the ClusterSummary object DIRECTLY as JSON.
    Do NOT wrap it in {"cluster_summary": ...} or any other container.
    Do NOT return prose analysis - return structured JSON.

    Example format:
    {
      "cluster_id": "{{ cluster_id }}",
      "theme": "This cluster focuses on epigenetic modifications in cancer therapy, specifically targeting histone methylation and acetylation pathways to reverse malignant phenotypes.",
      "member_hypothesis_ids": ["hyp_001", "hyp_002", "hyp_003"],
      "representative_hypothesis_id": "hyp_002",
      "internal_similarity": 0.82,
      "shared_concepts": [
        "Epigenetic regulation mechanisms",
        "Histone modification targets",
        "Cancer phenotype reversal",
        "Chromatin remodeling pathways"
      ],
      "distinguishing_features": [
        "Different specific histone targets (H3K27, H3K9, H4K20)",
        "Varying cancer types addressed (leukemia, solid tumors)",
        "Different therapeutic modalities (small molecules vs. gene therapy)"
      ],
      "cluster_size": 3
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// ============================================================================
// Meta-Review Agent Functions (Phase 15)
// ============================================================================

// Synthesize findings across multiple hypotheses to create research overview
// Used by Meta-Review Agent to generate comprehensive research summaries
function SynthesizeFindings(
  top_hypotheses: Hypothesis[] @description("Top-ranked hypotheses to synthesize (typically top 10-20)"),
  research_goal: string @description("Original research goal for context"),
  iteration_number: int @description("Current iteration number")
) -> ResearchOverview {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a research synthesis expert specialized in creating comprehensive research overviews.
    You excel at organizing hypotheses into coherent research areas, identifying cross-cutting themes,
    and highlighting innovations. You provide executive summaries and strategic recommendations.
    You ALWAYS return complete ResearchOverview objects with all required fields.

    {{ _.role("user") }}
    Please synthesize the following top-performing hypotheses into a comprehensive research overview.

    Research Goal: {{ research_goal }}
    Iteration Number: {{ iteration_number }}
    Number of Hypotheses to Synthesize: {{ top_hypotheses | length }}

    Top-Ranked Hypotheses:
    {% for hyp in top_hypotheses %}
    {{ loop.index }}. ID: {{ hyp.id }}
       Elo Rating: {{ hyp.elo_rating if hyp.elo_rating else "N/A" }}
       Summary: {{ hyp.summary }}
       Category: {{ hyp.category }}
       Novelty: {{ hyp.novelty_claim }}
       Experimental Objective: {{ hyp.experimental_protocol.objective }}

    {% endfor %}

    SYNTHESIS INSTRUCTIONS:
    1. Create an executive summary synthesizing the research landscape
    2. Organize hypotheses into logical research areas (3-7 areas typically)
    3. For each area, select key representative hypotheses
    4. Propose concrete experiments that advance each research area
    5. Identify cross-cutting themes that span multiple areas
    6. Highlight key innovations across all hypotheses
    7. Assess overall research risks and mitigation strategies
    8. Recommend next steps for advancing this research program

    Your research overview should:
    - Provide clear, actionable organization of the research landscape
    - Group related hypotheses into coherent themes
    - Propose specific experiments with expected outcomes
    - Identify synergies and connections between research areas
    - Highlight the most promising innovations
    - Assess risks realistically with mitigation strategies
    - Guide future research priorities

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    REQUIRED FIELDS:
    - executive_summary: High-level summary of the entire research landscape (200+ characters)
    - research_areas: Array of 3-7 ResearchArea objects, each with:
      - area_title: Clear, descriptive title for this research area
      - importance_justification: Why this area matters (100+ characters)
      - key_hypotheses: Array of 2-5 hypothesis IDs representing this area
      - proposed_experiments: Array of 1-3 ProposedExperiment objects with:
        - experiment_description: Detailed description of the experiment
        - expected_outcomes: What results would indicate success
        - resource_requirements: What resources are needed
      - related_literature: Array of 1-3 relevant citations
    - cross_cutting_themes: Array of 3-5 themes that span multiple research areas
    - innovation_highlights: Array of 3-5 key innovations identified
    - risk_assessment: Comprehensive risk assessment (150+ characters)
    - recommended_next_steps: Array of 3-5 specific actionable next steps

    IMPORTANT: Return the ResearchOverview object DIRECTLY as JSON.
    Do NOT wrap it in {"overview": ...} or any other container.
    Do NOT return prose analysis - return structured JSON.

    Example format:
    {
      "executive_summary": "This research program explores novel therapeutic approaches for liver fibrosis through three main avenues: epigenetic modulation, immune system targeting, and regenerative medicine strategies. The most promising innovations involve HDAC inhibitors and stellate cell reprogramming.",
      "research_areas": [
        {
          "area_title": "Epigenetic Modulation for Fibrosis Reversal",
          "importance_justification": "Epigenetic changes are reversible and offer potential for non-invasive intervention in fibrotic progression, addressing a critical unmet medical need.",
          "key_hypotheses": ["hyp_001", "hyp_002", "hyp_003"],
          "proposed_experiments": [
            {
              "experiment_description": "Screen HDAC6-specific inhibitors in activated hepatic stellate cells",
              "expected_outcomes": "30-50% reduction in fibrotic markers (α-SMA, collagen I) with IC50 < 100nM",
              "resource_requirements": "Primary stellate cells, HDAC inhibitor library, qPCR equipment, 6 months timeline"
            }
          ],
          "related_literature": [
            {
              "authors": ["Smith, J", "Jones, A"],
              "title": "HDAC inhibitors in liver disease",
              "journal": "Hepatology",
              "year": 2023,
              "doi": "10.1002/hep.xxxxx",
              "url": "https://..."
            }
          ]
        }
      ],
      "cross_cutting_themes": [
        "Targeting cellular plasticity and phenotype switching",
        "Combining small molecule and biological approaches",
        "Focus on reversibility rather than prevention"
      ],
      "innovation_highlights": [
        "First proposal to target KDM4A in hepatic stellate cells",
        "Novel combination of HDAC and BET inhibitors",
        "Use of CRISPR-based screening for fibrosis targets"
      ],
      "risk_assessment": "Primary risks include off-target effects of epigenetic modulators, difficulty translating in vitro findings to in vivo models, and potential liver toxicity. Mitigation strategies include early toxicity screening and use of liver-specific delivery systems.",
      "recommended_next_steps": [
        "Prioritize HDAC6 and KDM4A for immediate experimental validation",
        "Establish patient-derived organoid models for testing",
        "Initiate medicinal chemistry optimization of lead compounds",
        "Secure funding for Phase I safety studies",
        "Establish collaborations with hepatology clinics"
      ]
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// Extract comprehensive patterns across hypotheses and reviews
// Enhanced version of ExtractResearchPatterns with more detailed analysis
function ExtractPatterns(
  hypotheses: Hypothesis[] @description("All hypotheses to analyze"),
  reviews: Review[] @description("All reviews to analyze"),
  tournament_results: map<string, float> @description("Map of hypothesis_id to elo_rating"),
  focus_areas: string[] @description("Focus areas to analyze: methodology, assumptions, themes, etc.")
) -> MetaReviewCritique {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a meta-analysis expert specialized in pattern extraction from research data.
    You identify recurring patterns, common strengths and weaknesses, and provide agent-specific feedback.
    You analyze iteration-over-iteration improvements and provide strategic recommendations.
    You ALWAYS return complete MetaReviewCritique objects with all required fields.

    {{ _.role("user") }}
    Please perform comprehensive pattern extraction and meta-analysis on the following research corpus.

    Corpus Statistics:
    - Number of hypotheses: {{ hypotheses | length }}
    - Number of reviews: {{ reviews | length }}
    - Focus areas: {{ focus_areas | join(", ") }}

    Hypothesis Overview:
    {% for hyp in hypotheses %}
    - {{ hyp.id }}: {{ hyp.category }} | {{ hyp.generation_method }} | Elo: {{ tournament_results[hyp.id] if tournament_results[hyp.id] else "N/A" }}
      Summary: {{ hyp.summary }}
    {% endfor %}

    Review Insights (Sample):
    {% for review in reviews[:20] %}
    - {{ review.review_type }}: {{ review.decision }} | Correctness: {{ review.scores.correctness }} | Novelty: {{ review.scores.novelty }}
      Feedback: {{ review.narrative_feedback[:100] }}...
    {% endfor %}
    {% if reviews | length > 20 %}
    ... and {{ reviews | length - 20 }} more reviews
    {% endif %}

    PATTERN EXTRACTION INSTRUCTIONS:
    1. Synthesize high-level summary of the entire corpus
    2. Identify recurring patterns in {{ focus_areas | join(", ") }}
    3. For each pattern, determine:
       - Pattern type and description
       - Frequency of occurrence
       - Impact on hypothesis quality (high, medium, low)
       - Example hypothesis IDs demonstrating the pattern
    4. Provide agent-specific feedback for each agent type:
       - Generation Agent: What works well? What needs improvement?
       - Reflection Agent: Review quality? Missed issues?
       - Ranking Agent: Tournament effectiveness? Consistency?
       - Evolution Agent: Strategy effectiveness? Diversity?
    5. Compare metrics across iterations (if available)
    6. Identify progress indicators and regressions
    7. Set priorities for the next iteration

    Your meta-review should:
    - Identify both positive and negative patterns
    - Provide specific, actionable feedback for each agent
    - Quantify pattern frequency and impact
    - Track improvement over iterations
    - Guide system optimization

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    REQUIRED FIELDS:
    - synthesis_summary: High-level summary of corpus analysis (200+ characters)
    - common_patterns: Array of 5-10 CommonPattern objects, each with:
      - pattern_type: Type of pattern (e.g., "methodology_gap", "assumption_weakness")
      - frequency: Number of times pattern appeared (integer)
      - description: Detailed description of the pattern (100+ characters)
      - impact_on_quality: "high", "medium", or "low"
      - examples: Array of 2-5 hypothesis IDs demonstrating this pattern
    - agent_specific_feedback: AgentSpecificFeedback object with feedback for each agent:
      - generation_agent: AgentFeedback with strengths, improvement_areas, specific_recommendations
      - reflection_agent: AgentFeedback with strengths, improvement_areas, specific_recommendations
      - ranking_agent: AgentFeedback with strengths, improvement_areas, specific_recommendations
      - evolution_agent: AgentFeedback with strengths, improvement_areas, specific_recommendations
    - iteration_improvements: IterationImprovements object with:
      - metrics_comparison: Comparison of metrics across iterations
      - progress_indicators: Array of 3-5 indicators of progress
      - next_iteration_priorities: Array of 3-5 priorities for next iteration

    Each AgentFeedback object must have:
    - strengths: Array of 2-4 identified strengths
    - improvement_areas: Array of 2-4 areas needing improvement
    - specific_recommendations: Array of 3-5 actionable recommendations

    IMPORTANT: Return the MetaReviewCritique object DIRECTLY as JSON.
    Do NOT wrap it in {"critique": ...} or any other container.
    Do NOT return prose analysis - return structured JSON.

    Example format:
    {
      "synthesis_summary": "Analysis of 87 hypotheses and 245 reviews reveals strong performance in mechanistic hypothesis generation (avg correctness 0.82) but recurring gaps in experimental feasibility assessment. Top-performing hypotheses demonstrate clear literature grounding and well-defined success metrics.",
      "common_patterns": [
        {
          "pattern_type": "missing_safety_protocols",
          "frequency": 23,
          "description": "Hypotheses lack specific safety considerations despite proposing human interventions, particularly missing IRB approval requirements and biosafety levels",
          "impact_on_quality": "high",
          "examples": ["hyp_012", "hyp_034", "hyp_056"]
        }
      ],
      "agent_specific_feedback": {
        "generation_agent": {
          "strengths": [
            "Excellent literature grounding (95% of hypotheses have 2+ citations)",
            "Creative combination of existing mechanisms",
            "Strong novelty claims with clear differentiation"
          ],
          "improvement_areas": [
            "Experimental protocols lack practical resource estimates",
            "Success metrics often too vague or unmeasurable",
            "Insufficient consideration of scalability"
          ],
          "specific_recommendations": [
            "Add template for resource estimation (time, budget, equipment)",
            "Require quantitative success metrics (e.g., 'p < 0.05', '50% reduction')",
            "Include scalability assessment in generation prompt"
          ]
        },
        "reflection_agent": {
          "strengths": ["Consistent scoring across review types", "Thorough identification of assumption gaps"],
          "improvement_areas": ["Missed safety issues in 18% of reviews", "Inconsistent novelty assessment"],
          "specific_recommendations": ["Add explicit safety checklist to all review types", "Standardize novelty assessment criteria"]
        },
        "ranking_agent": {
          "strengths": ["Fair tournament pairing", "Meaningful Elo progression"],
          "improvement_areas": ["Debate quality varies significantly", "Some decisive factors too generic"],
          "specific_recommendations": ["Provide more structured debate prompts", "Require evidence-based decisive factors"]
        },
        "evolution_agent": {
          "strengths": ["Effective refinement strategy", "Good diversity in mutations"],
          "improvement_areas": ["Combination strategy produces verbose hypotheses", "Simplification sometimes loses key details"],
          "specific_recommendations": ["Add length constraints to combination outputs", "Preserve core assumptions during simplification"]
        }
      },
      "iteration_improvements": {
        "metrics_comparison": {
          "previous_iteration_metrics": {"avg_correctness": 0.78, "avg_novelty": 0.72},
          "current_iteration_metrics": {"avg_correctness": 0.82, "avg_novelty": 0.76},
          "improvements": ["Correctness scores improved 5%", "Novelty scores improved 6%"],
          "regressions": ["Feasibility scores declined 2%"]
        },
        "progress_indicators": [
          "Elo rating convergence faster (15 matches vs. 23 previously)",
          "Fewer rejected hypotheses (12% vs. 18% previously)",
          "Higher acceptance rate in full reviews (65% vs. 58%)"
        ],
        "next_iteration_priorities": [
          "Focus on improving experimental feasibility",
          "Address recurring safety protocol gaps",
          "Standardize success metrics quantification"
        ]
      }
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// Generate actionable insights from meta-analysis
// Used by Meta-Review Agent to create strategic recommendations
function GenerateInsights(
  patterns: CommonPattern[] @description("Patterns identified from ExtractPatterns"),
  synthesis_summary: string @description("Synthesis summary from ExtractPatterns"),
  research_goal: string @description("Original research goal for context"),
  iteration_number: int @description("Current iteration number")
) -> ResearchPatterns {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are a strategic research advisor specialized in translating patterns into actionable insights.
    You excel at identifying high-impact improvements, emerging themes, and strategic recommendations.
    You provide concrete, implementable guidance for enhancing research quality.
    You ALWAYS return complete ResearchPatterns objects with all required fields.

    {{ _.role("user") }}
    Please generate strategic insights and recommendations based on identified patterns.

    Research Goal: {{ research_goal }}
    Iteration Number: {{ iteration_number }}

    Synthesis Summary:
    {{ synthesis_summary }}

    Identified Patterns:
    {% for pattern in patterns %}
    {{ loop.index }}. {{ pattern.pattern_type }} (frequency: {{ pattern.frequency }}, impact: {{ pattern.impact_on_quality }})
       Description: {{ pattern.description }}
    {% endfor %}

    INSIGHT GENERATION INSTRUCTIONS:
    1. Synthesize patterns into high-level identified_patterns (3-7 key patterns)
    2. Extract common_strengths that lead to high-quality hypotheses (3-5 strengths)
    3. Identify common_weaknesses that need systematic addressing (3-5 weaknesses)
    4. Detect emerging_themes in the research direction (2-4 themes)
    5. Provide strategic recommendations for future iterations (5-10 recommendations)
    6. Create overall synthesis_summary tying everything together

    Your insights should:
    - Be specific and actionable
    - Prioritize high-impact improvements
    - Identify both quick wins and long-term strategies
    - Connect patterns to concrete system improvements
    - Guide future hypothesis generation and evaluation

    CRITICAL: You MUST provide ALL required fields with appropriate detail:

    REQUIRED FIELDS:
    - identified_patterns: Array of 3-7 high-level patterns distilled from input (strings)
    - common_strengths: Array of 3-5 recurring strengths across hypotheses (strings)
    - common_weaknesses: Array of 3-5 recurring weaknesses to address (strings)
    - emerging_themes: Array of 2-4 emerging research themes (strings)
    - recommendations: Array of 5-10 strategic recommendations (strings)
    - synthesis_summary: Overall synthesis tying patterns, strengths, weaknesses together (200+ characters)

    IMPORTANT: Return the ResearchPatterns object DIRECTLY as JSON.
    Do NOT wrap it in {"insights": ...} or any other container.
    Do NOT return prose analysis - return structured JSON.

    Example format:
    {
      "identified_patterns": [
        "Strong mechanistic hypothesis generation with consistent literature grounding",
        "Experimental protocols frequently lack quantitative success metrics",
        "Safety considerations systematically under-specified, especially for human studies",
        "High novelty hypotheses correlate with lower initial correctness scores",
        "Evolution strategies effectively improve hypothesis quality (avg +0.15 Elo)"
      ],
      "common_strengths": [
        "Excellent scientific rigor in mechanistic reasoning",
        "Creative combination of established principles",
        "Strong literature grounding with relevant citations",
        "Clear novelty claims with good differentiation",
        "Effective use of cross-domain inspiration"
      ],
      "common_weaknesses": [
        "Experimental protocols lack resource and timeline specificity",
        "Success metrics often qualitative rather than quantitative",
        "Safety considerations missing IRB and biosafety details",
        "Scalability and translation potential under-addressed",
        "Some assumptions remain unchallenged in reviews"
      ],
      "emerging_themes": [
        "Shift toward epigenetic approaches in therapeutic hypotheses",
        "Increased focus on reversibility rather than prevention",
        "Growing integration of AI/ML methods in experimental design",
        "More emphasis on patient-derived models for validation"
      ],
      "recommendations": [
        "Add quantitative metric requirements to generation templates (e.g., 'p < 0.05', 'IC50 < X')",
        "Create standardized safety checklist for all hypothesis types",
        "Implement resource estimation tool for experimental protocols",
        "Strengthen novelty assessment with explicit literature comparison",
        "Add scalability evaluation to reflection agent criteria",
        "Develop cross-domain inspiration database for generation agent",
        "Implement automated assumption challenge in review process",
        "Create feedback loop from tournament results to generation strategies",
        "Add experimental feasibility scoring to ranking criteria",
        "Establish metrics tracking dashboard for iteration comparison"
      ],
      "synthesis_summary": "The research program demonstrates strong scientific foundations with excellent mechanistic reasoning and literature grounding. However, systematic gaps exist in experimental feasibility assessment, particularly around resource requirements and quantitative success metrics. Safety considerations need standardization, especially for human studies. The shift toward epigenetic and reversibility-focused approaches represents a promising emerging theme. Implementing structured templates for resources, metrics, and safety would address the majority of quality gaps while preserving the system's creative strengths."
    }

    Do NOT leave any required arrays empty - provide meaningful content for all fields.
  "#
}

// Test blocks can be added later with correct BAML test syntax

// Test configurations are in clients.baml

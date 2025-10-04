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

// Test blocks can be added later with correct BAML test syntax

// Test configurations are in clients.baml

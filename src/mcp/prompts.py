"""MCP Prompt Templates Implementation.

This module implements FastMCP prompt templates for the AI Co-Scientist system,
providing guided workflows that help AI assistants perform common research tasks.

Prompt templates guide AI assistants through:
- Complete research workflows (start → generate → review → rank → evolve → export)
- Deep hypothesis analysis
- Research strategy planning
"""

import logging
from typing import Optional, Any

logger = logging.getLogger(__name__)


async def research_workflow_prompt(context: Optional[Any] = None) -> str:
    """Template for complete research workflow.

    Guides AI assistant through:
    1. Starting research
    2. Generating hypotheses
    3. Reviewing and ranking
    4. Evolving top candidates
    5. Exporting results

    Args:
        context: MCP context (optional)

    Returns:
        str: Markdown-formatted workflow guide
    """
    prompt = """# AI Co-Scientist Research Workflow

Follow these steps to conduct scientific research:

## 1. Start Research Project
Use `start_research` tool with:
- Clear research goal (e.g., "Find novel treatments for Alzheimer's disease")
- Optional domain specification (biology, chemistry, physics, etc.)
- Hypothesis count: 20-30 for initial batch

**Example:**
```
start_research(
    goal="Find novel therapeutic targets for liver fibrosis",
    domain="biology",
    hypothesis_count=30
)
```

## 2. Generate Initial Hypotheses
Use `generate_hypotheses` tool with:
- research_id from step 1
- count: 20-30 for first round
- method: "literature_based" is recommended initially

**Example:**
```
generate_hypotheses(
    research_id="res_abc123",
    count=20,
    method="literature_based"
)
```

## 3. Monitor Progress
Use `get_research_status` tool periodically to check:
- How many hypotheses have been generated
- How many have been reviewed
- Current top hypothesis

**Example:**
```
get_research_status(research_id="res_abc123")
```

## 4. Review Hypotheses
For promising hypotheses, use `review_hypothesis` tool:
- Start with "initial" review type
- Use "deep_verification" for top candidates

**Example:**
```
review_hypothesis(
    hypothesis_id="hyp_abc",
    review_type="initial"
)
```

## 5. Rank Hypotheses
Use `rank_hypotheses` tool with method="tournament":
- Establishes relative rankings through pairwise comparison
- Updates ELO scores for all hypotheses

**Note:** This operation may take several minutes for large hypothesis sets.

## 6. Evolve Top Hypotheses
For top 5 hypotheses, use `evolve_hypothesis`:
- strategy: "refine" to improve specificity
- strategy: "combine" to merge complementary ideas

**Example:**
```
evolve_hypothesis(
    hypothesis_id="hyp_abc",
    strategy="refine"
)
```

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

**Example:**
```
get_results(
    research_id="res_abc123",
    format="summary",
    top_n=10
)
```

## Tips for Best Results
- **Generate in batches**: 20-30 hypotheses per batch prevents overwhelming the system
- **Review before ranking**: Better reviews lead to more accurate tournament results
- **Evolve only top candidates**: Saves computational resources
- **Monitor ELO scores**: Watch for convergence to know when to stop
- **Use resources**: Read `research://projects/{id}` and `hypothesis://{id}` to inspect details

## Advanced Workflow
For iterative improvement:
1. Generate initial batch (20-30)
2. Review all
3. Rank with tournament
4. Evolve top 5
5. Generate new batch based on insights
6. Review new + evolved
7. Rank all together
8. Repeat until convergence

## Common Issues
- **Slow generation**: Reduce hypothesis count or use "literature_based" method
- **Low ELO scores**: Generate more diverse hypotheses or evolve existing ones
- **Tournament taking too long**: Reduce hypothesis count before ranking
- **Unclear results**: Use "deep_verification" review for better insights

## Research Best Practices
- Start with broad research goal, narrow as insights emerge
- Generate diverse hypotheses before focusing
- Review thoroughly before ranking
- Evolve systematically, not randomly
- Export results at multiple stages
"""

    return prompt.strip()


async def hypothesis_analysis_prompt(
    hypothesis_id: str,
    context: Optional[Any] = None
) -> str:
    """Template for deep hypothesis analysis.

    Guides AI assistant through comprehensive analysis of a hypothesis,
    including testability, literature review, mechanism analysis, and impact.

    Args:
        hypothesis_id: Hypothesis to analyze
        context: MCP context (optional)

    Returns:
        str: Markdown-formatted analysis guide with hypothesis details
    """
    # Get hypothesis resource content
    from src.mcp.resources import get_hypothesis_resource

    try:
        hypothesis_content = await get_hypothesis_resource(hypothesis_id, context)
    except Exception as e:
        logger.warning(f"Failed to load hypothesis resource: {e}")
        hypothesis_content = f"# Hypothesis: {hypothesis_id}\n\n*Failed to load hypothesis details*"

    prompt = f"""# Deep Hypothesis Analysis: {hypothesis_id}

{hypothesis_content}

---

## Analysis Tasks

### 1. Testability Assessment
Evaluate the experimental feasibility of this hypothesis:

**Questions to answer:**
- Are the predictions specific enough to test?
- What experiments would validate/falsify this hypothesis?
- What resources (equipment, materials, expertise) are required?
- What is a realistic timeline for testing?
- Are there potential confounding factors?
- Can the experiments be done incrementally?

**Action:** Use `review_hypothesis` tool with `review_type="deep_verification"` to get AI-powered testability analysis.

### 2. Literature Review
Assess how this hypothesis fits with existing knowledge:

**Questions to answer:**
- What existing research supports this hypothesis?
- What evidence contradicts it?
- What are the key knowledge gaps this addresses?
- What are the most important papers to read?
- Are there related hypotheses in the literature?
- What methods have been tried before?

**Action:** Examine the "Literature Grounding" section above and identify additional citations to explore.

### 3. Mechanism Analysis
Evaluate the proposed biological/chemical mechanism:

**Questions to answer:**
- Is the proposed mechanism plausible given current knowledge?
- What are the key assumptions?
- What could go wrong with this mechanism?
- Are there alternative explanations for the predicted results?
- What are the upstream causes and downstream effects?
- How does this fit into broader biological pathways?

**Action:** Consider using `evolve_hypothesis` with `strategy="refine"` to improve mechanistic details.

### 4. Impact Assessment
Consider the potential significance if this hypothesis is true:

**Questions to answer:**
- If validated, what are the implications for the field?
- What other research areas would be affected?
- Are there ethical considerations to address?
- What is the translational potential (e.g., to clinical applications)?
- What follow-up research would this enable?
- What are the risks and benefits?

### 5. Comparison with Alternatives
Compare this hypothesis to related approaches:

**Questions to answer:**
- How does this compare to other top-ranked hypotheses?
- What makes this hypothesis unique?
- Are there synergies with other hypotheses?
- Should this be combined with another hypothesis?

**Action:** Use `list_hypotheses` to see other top candidates, then use `evolve_hypothesis` with `strategy="combine"` if synergies exist.

### 6. Experimental Design
Develop a detailed experimental plan:

**Required components:**
- Specific experimental steps
- Control experiments
- Sample sizes and statistical power
- Outcome measures
- Success criteria
- Potential pitfalls
- Alternative approaches if initial experiment fails

**Action:** If experimental protocol needs improvement, use `evolve_hypothesis` with `strategy="refine"` to enhance testability.

## Recommended Next Steps

Based on your analysis, consider:

1. **If hypothesis looks very promising:**
   - Use `review_hypothesis` with `review_type="deep_verification"`
   - Use `evolve_hypothesis` with `strategy="refine"` to improve experimental design
   - Export results with `get_results` to share with team

2. **If hypothesis needs improvement:**
   - Use `evolve_hypothesis` with appropriate strategy
   - Generate more hypotheses in this direction
   - Review evolved version with `review_hypothesis`

3. **If hypothesis should be combined with others:**
   - Identify complementary hypotheses using `list_hypotheses`
   - Use `evolve_hypothesis` with `strategy="combine"`
   - Review combined hypothesis

4. **If hypothesis is not promising:**
   - Document reasons in your analysis
   - Focus on other top-ranked hypotheses
   - Consider generating new hypotheses with different methods

## Analysis Deliverables

Your analysis should produce:
- Testability score (1-10) with justification
- Key literature references (at least 5)
- Mechanism diagram or description
- Impact statement (2-3 sentences)
- Recommended experimental approach
- Decision: proceed, revise, or discard

Use the tools mentioned above to enhance your analysis with AI-powered insights.
"""

    return prompt.strip()


async def research_strategy_prompt(
    research_id: str,
    context: Optional[Any] = None
) -> str:
    """Template for research strategy planning.

    Guides AI assistant through strategic planning for a research project,
    including resource allocation, hypothesis prioritization, and iteration planning.

    Args:
        research_id: Research project to strategize
        context: MCP context (optional)

    Returns:
        str: Markdown-formatted strategy guide with project details
    """
    # Get research resource content
    from src.mcp.resources import get_research_resource

    try:
        research_content = await get_research_resource(research_id, context)
    except Exception as e:
        logger.warning(f"Failed to load research resource: {e}")
        research_content = f"# Research Project: {research_id}\n\n*Failed to load project details*"

    prompt = f"""# Research Strategy Planning: {research_id}

{research_content}

---

## Strategic Planning Tasks

### 1. Current State Assessment
Analyze the current state of your research:

**Key metrics to review:**
- Number of hypotheses generated vs. target
- Review completion rate
- ELO score distribution
- Progress toward completion
- Time/resources consumed vs. budget

**Action:** Use `get_research_status` to get latest metrics.

### 2. Hypothesis Portfolio Analysis
Evaluate the diversity and quality of your hypothesis portfolio:

**Questions to answer:**
- Are hypotheses sufficiently diverse?
- Are there clusters of similar ideas?
- Are all promising directions covered?
- Are any hypotheses redundant?
- What directions are under-explored?

**Action:** Use `list_hypotheses` with different filters to assess portfolio.

### 3. Prioritization Strategy
Determine which hypotheses deserve more attention:

**Prioritization criteria:**
- ELO score (higher = better)
- Novelty (unique approaches)
- Testability (feasible experiments)
- Impact (potential significance)
- Resource efficiency (low cost to test)

**Action:**
- List hypotheses sorted by ELO
- Review top candidates with `review_hypothesis`
- Consider evolving top 3-5 hypotheses

### 4. Resource Allocation
Plan how to allocate remaining computational resources:

**Options:**
- Generate more hypotheses (exploration)
- Review existing hypotheses more thoroughly
- Run tournament to refine rankings
- Evolve top candidates (exploitation)
- Export results and conclude

**Decision factors:**
- Time/budget remaining
- Quality of current top hypotheses
- Diversity of hypothesis portfolio
- Researcher satisfaction with progress

### 5. Iteration Planning
Plan the next iteration of research:

**Iteration strategies:**

**Exploration Phase** (early iterations):
- Generate many diverse hypotheses
- Use multiple generation methods
- Quick initial reviews
- Broad tournament

**Refinement Phase** (middle iterations):
- Focus on promising directions
- Deep verification reviews
- Targeted tournaments
- Strategic evolution

**Finalization Phase** (late iterations):
- Evolve top candidates
- Thorough reviews of top hypotheses
- Final ranking
- Prepare for export

**Current phase:** [Determine based on progress and ELO convergence]

### 6. Risk Assessment
Identify and mitigate research risks:

**Potential risks:**
- Hypothesis convergence (all similar)
- Low ELO scores (none promising)
- Resource exhaustion before completion
- Missing key research directions

**Mitigation strategies:**
- For convergence: Generate with "assumptions" or "paradigm_shift" methods
- For low scores: Review and evolve top candidates
- For resource limits: Focus on top candidates only
- For missing directions: Consult domain experts or literature

## Recommended Actions

Based on research status:

**If early stage (< 30% progress):**
1. Generate more hypotheses (aim for 50+)
2. Use diverse generation methods
3. Quick review all hypotheses
4. Initial tournament ranking

**If mid-stage (30-70% progress):**
1. Review top 20 hypotheses thoroughly
2. Run comprehensive tournament
3. Evolve top 5 hypotheses
4. Generate additional hypotheses in promising directions

**If late stage (> 70% progress):**
1. Final review of top 10 hypotheses
2. Evolve top 3 hypotheses with multiple strategies
3. Final tournament ranking
4. Prepare export and documentation

## Strategic Metrics

Track these metrics to guide decisions:

- **ELO convergence**: Top scores stabilizing (< 10 point changes)
- **Diversity**: Hypotheses span multiple mechanisms/approaches
- **Review coverage**: All hypotheses reviewed at least once
- **Evolution effectiveness**: Evolved hypotheses outperform parents

## Next Steps

Based on your strategic analysis:

1. **Decide on next action:**
   - Generate more hypotheses
   - Review specific hypotheses
   - Run tournament
   - Evolve candidates
   - Export results

2. **Set targets:**
   - How many new hypotheses?
   - Which review type to use?
   - How many to evolve?

3. **Execute:**
   - Use appropriate MCP tools
   - Monitor progress
   - Iterate strategy as needed

Use the tools mentioned above to implement your research strategy.
"""

    return prompt.strip()


# Export all prompts
__all__ = [
    "research_workflow_prompt",
    "hypothesis_analysis_prompt",
    "research_strategy_prompt"
]

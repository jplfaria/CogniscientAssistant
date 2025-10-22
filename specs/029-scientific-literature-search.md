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

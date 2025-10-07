# Phase 14 Proximity Agent - Embedding Architecture Decision

**Date:** October 3, 2025
**Status:** ⚠️ DECISION NEEDED BEFORE IMPLEMENTATION

---

## Current Situation

### What Was Decided ✅
- **Use embeddings for similarity calculation** (not LLM reasoning)
- **Use LLM only for cluster summaries** (minimal usage)
- **Lower resource allocation** (10.0 compute vs 30.0 for Generation)
- **Fewer real LLM tests** (2 instead of 3+)

**Source:** `docs/real_llm_test_comprehensive_review_2025-10-02.md`
> "Proximity Agent is more computational than creative. Consider implementing with embeddings (vector similarity) rather than LLM calls."

### What Was NOT Decided ❌
- **Which embedding model to use?**
- **How to get embeddings?** (API, local model, cached?)
- **Where to store embeddings?** (Context Memory, separate store?)
- **How to handle embedding failures?** (fallback to LLM?)

---

## The Problem

The spec (011-proximity-agent.md) says:
> "Uses semantic understanding to identify conceptual relationships"

But it doesn't specify **HOW**. Two approaches:

### Option A: LLM-Based Similarity ❌ NOT CHOSEN
```python
# Call LLM for each pair
similarity = await llm.compare(hyp1, hyp2)
# Problem: O(n²) LLM calls for n hypotheses
# 50 hypotheses = 1,225 LLM calls!
```

### Option B: Embedding-Based Similarity ✅ CHOSEN
```python
# Get embeddings once per hypothesis
emb1 = await embedding_service.embed(hyp1)
emb2 = await embedding_service.embed(hyp2)
# Cosine similarity (fast)
similarity = cosine_similarity(emb1, emb2)
# Much faster: n embedding calls + O(n²) math
# 50 hypotheses = 50 embedding calls + fast math
```

**We chose Option B** - but need to specify the details.

---

## Embedding Model Options

### Option 1: OpenAI Embeddings via Argo (RECOMMENDED)

**Model:** `text-embedding-3-large` or `text-embedding-3-small`

**Pros:**
- ✅ Already have Argo access (free!)
- ✅ High quality embeddings (1536 or 3072 dimensions)
- ✅ Same infrastructure as LLM access
- ✅ Proven reliability
- ✅ Good for scientific text

**Cons:**
- ⚠️ Requires API call (but faster than LLM)
- ⚠️ Need to check if Argo supports embeddings endpoint

**Implementation:**
```python
# Via OpenAI client
client = OpenAI(
    base_url="http://localhost:8000/v1",  # Argo proxy
    api_key="dummy-key"
)

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=hypothesis.full_description
)
embedding = response.data[0].embedding  # 1536 dimensions
```

**Check First:** Does Argo proxy support `/v1/embeddings` endpoint?

### Option 2: Sentence-Transformers (Local)

**Model:** `all-MiniLM-L6-v2` or `all-mpnet-base-v2`

**Pros:**
- ✅ No API calls (runs locally)
- ✅ Fast inference
- ✅ Free
- ✅ Good for scientific text

**Cons:**
- ❌ Adds new dependency (sentence-transformers, torch)
- ❌ ~500MB model download
- ❌ Lower quality than OpenAI embeddings

**Implementation:**
```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
embedding = model.encode(hypothesis.full_description)  # 384 dimensions
```

### Option 3: Voyage AI (via API)

**Model:** `voyage-2` or `voyage-large-2`

**Pros:**
- ✅ Excellent for scientific text
- ✅ Optimized for semantic search

**Cons:**
- ❌ Requires separate API key
- ❌ Not free
- ❌ Additional infrastructure

---

## Recommendation

### Use **OpenAI Embeddings via Argo** (Option 1)

**Rationale:**
1. **Infrastructure already exists** - We have Argo access
2. **Free for research** - Argonne provides free access
3. **High quality** - OpenAI embeddings are excellent
4. **Consistent** - Same infrastructure as LLMs
5. **Minimal new code** - Just add embeddings endpoint

**Implementation Plan:**

#### Step 1: Verify Argo Supports Embeddings
```bash
# Test if Argo proxy supports embeddings
curl http://localhost:8000/v1/embeddings \
  -H "Authorization: Bearer dummy-key" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-3-small",
    "input": "test text"
  }'
```

#### Step 2: Add EmbeddingService Class
```python
# src/llm/embedding_service.py

from typing import List
import numpy as np
from openai import OpenAI

class EmbeddingService:
    """Service for generating text embeddings."""

    def __init__(self, base_url: str, api_key: str, model: str = "text-embedding-3-small"):
        self.client = OpenAI(base_url=base_url, api_key=api_key)
        self.model = model
        self._cache = {}  # Cache embeddings by hypothesis ID

    async def embed_hypothesis(self, hypothesis_id: str, text: str) -> np.ndarray:
        """Generate embedding for hypothesis text."""
        if hypothesis_id in self._cache:
            return self._cache[hypothesis_id]

        response = self.client.embeddings.create(
            model=self.model,
            input=text
        )
        embedding = np.array(response.data[0].embedding)
        self._cache[hypothesis_id] = embedding
        return embedding

    def cosine_similarity(self, emb1: np.ndarray, emb2: np.ndarray) -> float:
        """Calculate cosine similarity between two embeddings."""
        return np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))

    async def batch_similarity(
        self,
        hypotheses: List[Tuple[str, str]]  # List of (id, text) tuples
    ) -> np.ndarray:
        """Calculate similarity matrix for batch of hypotheses."""
        # Get all embeddings
        embeddings = [
            await self.embed_hypothesis(hyp_id, text)
            for hyp_id, text in hypotheses
        ]

        # Calculate pairwise similarities
        n = len(embeddings)
        similarity_matrix = np.zeros((n, n))
        for i in range(n):
            for j in range(i+1, n):
                sim = self.cosine_similarity(embeddings[i], embeddings[j])
                similarity_matrix[i, j] = sim
                similarity_matrix[j, i] = sim

        return similarity_matrix
```

#### Step 3: Integrate into ProximityAgent
```python
# src/agents/proximity.py

class ProximityAgent:
    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        embedding_service: EmbeddingService,  # NEW
        llm_provider: LLMProvider,  # For cluster summaries only
        ...
    ):
        self.embedding_service = embedding_service
        self.llm_provider = llm_provider  # Only for cluster summaries

    async def calculate_similarity(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis
    ) -> float:
        """Calculate semantic similarity using embeddings."""
        # Use full_description for embedding
        text1 = f"{hypothesis1.summary}. {hypothesis1.full_description}"
        text2 = f"{hypothesis2.summary}. {hypothesis2.full_description}"

        emb1 = await self.embedding_service.embed_hypothesis(str(hypothesis1.id), text1)
        emb2 = await self.embedding_service.embed_hypothesis(str(hypothesis2.id), text2)

        return self.embedding_service.cosine_similarity(emb1, emb2)

    async def generate_cluster_summary(self, cluster: List[Hypothesis]) -> str:
        """Generate cluster summary using LLM (BAML)."""
        # This is where we DO use LLM - for high-level synthesis
        return await self.baml_wrapper.generate_cluster_summary(
            hypotheses=[python_hypothesis_to_baml(h) for h in cluster]
        )
```

#### Step 4: Update BAML Functions
```baml
// Only for cluster summaries - NOT for similarity!
function GenerateClusterSummary(
  hypotheses: Hypothesis[] @description("Hypotheses in this cluster")
) -> string {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are an expert at identifying common themes across research hypotheses.

    {{ _.role("user") }}
    Analyze these related hypotheses and identify their common theme:

    {% for h in hypotheses %}
    - {{ h.summary }}
    {% endfor %}

    Provide a concise theme description (1-2 sentences) that captures what unites these hypotheses.
  "#
}
```

---

## Fallback Strategy

### If Argo Doesn't Support Embeddings

**Plan B:** Use Sentence-Transformers locally

1. Add dependency: `sentence-transformers`
2. Download model once: `all-MiniLM-L6-v2` (~90MB)
3. Same EmbeddingService interface
4. Runs on CPU, no API calls

**Implementation would be nearly identical**, just swap OpenAI client for SentenceTransformer model.

---

## Storage Strategy

### Where to Store Embeddings?

**Option A: Context Memory** (RECOMMENDED)
```python
# Store embeddings with hypotheses
await context_memory.set(f'embedding:{hypothesis.id}', embedding.tolist())

# Retrieve when needed
embedding = np.array(await context_memory.get(f'embedding:{hypothesis.id}'))
```

**Pros:**
- ✅ Uses existing infrastructure
- ✅ Persists across restarts
- ✅ Simple to implement

**Cons:**
- ⚠️ Embeddings are ~1-3KB each (1536 floats × 4 bytes)
- ⚠️ 100 hypotheses = ~150KB storage

**Option B: In-Memory Cache Only**
```python
# Just cache in EmbeddingService
self._cache[hypothesis_id] = embedding
```

**Pros:**
- ✅ Fast
- ✅ No storage overhead

**Cons:**
- ❌ Lost on restart (need to regenerate)
- ❌ Not shared across processes

**Recommendation:** Use Context Memory with in-memory cache as first check.

---

## What Needs To Be Spec'd

### Add to specs/011-proximity-agent.md

```markdown
## Technical Implementation

### Embedding-Based Similarity

The Proximity Agent uses **embedding-based similarity calculation** rather than LLM reasoning for computational efficiency.

**Embedding Service:**
- Model: OpenAI `text-embedding-3-small` (1536 dimensions)
- Access: Via Argo Gateway proxy
- Fallback: Local sentence-transformers if Argo unavailable

**Similarity Calculation:**
```python
similarity = cosine_similarity(embedding1, embedding2)
```

**LLM Usage:**
- ❌ NOT used for pairwise similarity
- ✅ ONLY used for cluster theme generation (via GenerateClusterSummary BAML function)

**Caching Strategy:**
- Embeddings cached in Context Memory (key: `embedding:{hypothesis_id}`)
- In-memory cache for active session
- Regenerate only if hypothesis text changes

**Performance:**
- 50 hypotheses: 50 embedding calls + O(n²) math operations
- Embedding call: ~100ms
- Total time: ~5 seconds (vs hours with LLM for each pair)
```

---

## Action Items Before Phase 14 Implementation

### Critical (MUST DO):
1. [ ] **Verify Argo supports embeddings endpoint** - Test curl command above
2. [ ] **Choose embedding model** - Recommend: `text-embedding-3-small`
3. [ ] **Update spec** - Add technical implementation section
4. [ ] **Create EmbeddingService class** - Implement before ProximityAgent

### Important (SHOULD DO):
5. [ ] **Test embedding quality** - Compare similar vs dissimilar hypotheses
6. [ ] **Decide on storage strategy** - Recommend: Context Memory + cache
7. [ ] **Add embedding tests** - Unit tests for EmbeddingService

### Nice-to-Have:
8. [ ] **Benchmark performance** - Measure embedding vs LLM approach
9. [ ] **Add embedding monitoring** - Track cache hit rate
10. [ ] **Document embedding model** - Add to tech docs

---

## Test Implications

### Real LLM Tests (Only 2 - Not 3+)

Because we use embeddings for similarity:

1. **test_similarity_understanding** - Tests that similar hypotheses cluster together
   - Uses embeddings for calculation
   - Verifies clustering makes sense

2. **test_cluster_coherence** - Tests LLM-generated cluster themes
   - DOES use LLM (GenerateClusterSummary BAML function)
   - Verifies theme quality

**No need for:**
- ❌ `test_semantic_similarity_llm` - Not using LLM for this!
- ❌ `test_llm_comparison_quality` - Not doing LLM comparisons!

**Token budget:** <50 per test (only cluster summaries use LLM)

---

## Integration with Supervisor

Supervisor already expects this:

```python
# From supervisor.py - already implemented!
'proximity': {'compute': 10.0, 'memory_mb': 256, 'timeout': 120}
```

**Why low compute?**
- Embeddings are fast API calls (~100ms each)
- Cosine similarity is simple math
- No heavy LLM reasoning needed

**Memory for embeddings:**
- 1536 dimensions × 4 bytes = ~6KB per hypothesis
- 50 hypotheses = ~300KB in memory
- 256MB is plenty!

---

## Summary

### ✅ Decision Made:
Use embeddings for similarity, LLM only for cluster summaries

### ❌ Decision Needed:
1. Which embedding model? (Recommend: OpenAI text-embedding-3-small via Argo)
2. Storage strategy? (Recommend: Context Memory + cache)
3. Update spec with technical details

### 🔧 Implementation Ready When:
1. Argo embeddings endpoint verified
2. EmbeddingService class implemented
3. Spec updated with technical section

**Estimated effort:** 2-3 hours for embedding infrastructure, then normal Phase 14 implementation

---

## Next Steps

1. **Right now:** Test if Argo supports embeddings
2. **If yes:** Implement EmbeddingService, update spec, proceed with Phase 14
3. **If no:** Use sentence-transformers fallback, document in spec

**User decision needed:** Which approach to take?

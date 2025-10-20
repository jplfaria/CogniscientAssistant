# AI Co-Scientist Example Workflows

This document provides detailed, real-world examples of using the AI Co-Scientist system for different research scenarios.

## Table of Contents

1. [Drug Repurposing](#drug-repurposing)
2. [Target Identification](#target-identification)
3. [Mechanism Discovery](#mechanism-discovery)
4. [Hypothesis Validation](#hypothesis-validation)
5. [Literature Synthesis](#literature-synthesis)
6. [Collaborative Research](#collaborative-research)

## Drug Repurposing

### Scenario
You want to identify FDA-approved drugs that could be repurposed for treating acute myeloid leukemia (AML).

### Step-by-Step Workflow

#### 1. Start Research Project

```bash
# Create a focused research goal
co-scientist research start \
  "Identify FDA-approved drugs that could be repurposed for acute myeloid leukemia treatment" \
  --domain oncology \
  --count 30 \
  --format json \
  > aml-research.json
```

**Expected Output:**
```json
{
  "research_id": "res_abc123",
  "goal": "Identify FDA-approved drugs...",
  "status": "initializing",
  "domain": "oncology",
  "created_at": "2025-01-20T10:00:00Z"
}
```

#### 2. Monitor Progress

```bash
# Check status periodically
watch -n 30 'co-scientist research status res_abc123'
```

**Expected Progress:**
- Initial: 0 hypotheses, status "initializing"
- After 5 min: 10-15 hypotheses, status "generating"
- After 15 min: 30 hypotheses, status "reviewing"
- After 30 min: 30 hypotheses, 20+ reviewed, status "active"

#### 3. Review Generated Hypotheses

```bash
# List all hypotheses with basic info
co-scientist hypotheses list res_abc123 \
  --format table \
  --sort-by elo \
  --limit 10
```

**Sample Output:**
```
ID          Summary                           Elo    Status
hyp_001     Metformin targets AMPK in AML    1450   reviewed
hyp_002     Statins induce apoptosis...      1380   reviewed
hyp_003     Imatinib combination therapy     1420   reviewed
...
```

#### 4. Deep Dive on Top Candidates

```bash
# Get detailed information on top hypothesis
co-scientist hypotheses show hyp_001 --format markdown
```

**Expected Details:**
- Full description with mechanism
- Literature citations (5-10 papers)
- Experimental protocol
- Safety assessment
- Review scores

#### 5. Run Comprehensive Tournament

```bash
# Execute tournament ranking
co-scientist results top res_abc123 \
  --count 10 \
  --format json \
  > top-candidates.json
```

This will:
1. Run pairwise comparisons (45 matches for 10 hypotheses)
2. Execute multi-turn debates for top tier
3. Update Elo ratings
4. Return ranked list

#### 6. Evolve Promising Candidates

```bash
# Refine top 3 hypotheses
for id in $(jq -r '.[0:3].id' top-candidates.json); do
  co-scientist hypotheses evolve $id \
    --strategy refine \
    --focus "clinical_trial_design"
done
```

Evolution adds:
- Stronger literature support
- More detailed protocols
- Clinical trial considerations
- Risk mitigation strategies

#### 7. Add Expert Knowledge

```bash
# Submit your own hypothesis
co-scientist hypotheses submit res_abc123 \
  --summary "KIRA6 targets IRE1α pathway in AML" \
  --description "Based on recent Nature paper..." \
  --protocol "In vitro cell line studies followed by..." \
  --citations "PMID:12345678, PMID:87654321"
```

#### 8. Comparative Analysis

```bash
# Compare top system hypothesis with yours
co-scientist hypotheses compare hyp_001 hyp_custom_01 \
  --aspects mechanism,feasibility,novelty \
  --format markdown
```

#### 9. Export Results

```bash
# Generate NIH-style grant proposal
co-scientist results export res_abc123 \
  --format nih \
  --hypotheses hyp_001,hyp_002,hyp_003 \
  --output aml-repurposing-proposal.pdf

# Export all data as JSON
co-scientist results export res_abc123 \
  --format json \
  --include-reviews \
  --output aml-complete-data.json

# Create markdown summary
co-scientist results summary res_abc123 \
  --format markdown \
  --top 5 \
  > aml-summary.md
```

### Expected Outcomes

- **30 initial hypotheses** generated from literature
- **10-15 high-quality candidates** after review (Elo > 1400)
- **3-5 top prospects** with detailed protocols
- **1-2 unexpected discoveries** (e.g., KIRA6 compound)

### Time Investment

- **Initial setup**: 5 minutes
- **Hypothesis generation**: 15-30 minutes (automated)
- **Review and ranking**: 30-45 minutes (automated)
- **Expert evaluation**: 1-2 hours (manual)
- **Export and analysis**: 30 minutes

**Total**: ~3-4 hours of human time over 1-2 days

---

## Target Identification

### Scenario
Identify novel therapeutic targets for liver fibrosis with focus on epigenetic mechanisms.

### Workflow

#### 1. Comprehensive Search

```bash
# Start broad exploration
co-scientist research start \
  "Identify novel therapeutic targets for liver fibrosis focusing on epigenetic mechanisms" \
  --domain biology \
  --count 50 \
  --max-iterations 15 \
  --output fibrosis-research.json
```

**Parameters Explained:**
- `count 50`: Generate more hypotheses for broader coverage
- `max-iterations 15`: Allow more refinement cycles

#### 2. Interactive Guidance

```bash
# Launch interactive chat
co-scientist chat res_xyz789

# Example interactions:
> "Focus on histone demethylases"
> "Exclude targets that lack small molecule inhibitors"
> "Prioritize targets with hepatic stellate cell specificity"
```

#### 3. Cluster Analysis

```bash
# Identify research themes
co-scientist hypotheses cluster res_xyz789 \
  --min-cluster-size 3 \
  --format table
```

**Sample Output:**
```
Cluster    Size    Theme                          Representative
1          12      KDM family inhibitors          hyp_042
2          8       HDAC-based approaches          hyp_018
3          7       DNA methylation targets        hyp_031
4          15      Combination strategies         hyp_056
5          8       Novel epigenetic readers       hyp_073
```

#### 4. Targeted Evolution

```bash
# Evolve cluster representatives
co-scientist hypotheses evolve-cluster \
  res_xyz789 \
  --cluster 1 \
  --strategy refine \
  --iterations 3
```

#### 5. Literature Deep Dive

```bash
# Request detailed literature analysis
co-scientist hypotheses analyze hyp_042 \
  --literature-depth comprehensive \
  --max-papers 50 \
  --format markdown \
  > kdm4a-literature.md
```

#### 6. Experimental Protocol Generation

```bash
# Generate detailed protocols for top targets
for id in hyp_042 hyp_018 hyp_031; do
  co-scientist protocol generate $id \
    --detail-level high \
    --include-alternatives \
    --output protocols/${id}-protocol.pdf
done
```

#### 7. Multi-Format Export

```bash
# Create comprehensive research package
mkdir fibrosis-targets-package

# NIH grant format
co-scientist results export res_xyz789 \
  --format nih \
  --top 3 \
  --output fibrosis-targets-package/grant-proposal.pdf

# Detailed spreadsheet
co-scientist results export res_xyz789 \
  --format excel \
  --include-all-metadata \
  --output fibrosis-targets-package/targets-database.xlsx

# Literature citations
co-scientist results export res_xyz789 \
  --format bibtex \
  --output fibrosis-targets-package/references.bib

# Summary presentation
co-scientist results export res_xyz789 \
  --format slides \
  --template research-presentation \
  --output fibrosis-targets-package/presentation.pptx
```

### Expected Outcomes

- **50+ initial targets** identified
- **15-20 high-confidence targets** (Elo > 1400)
- **4-5 novel targets** not in current clinical trials
- **Cluster analysis** revealing 5-7 distinct mechanisms
- **3 lead targets** for experimental validation

---

## Mechanism Discovery

### Scenario
Understand why cf-PICIs (phage-inducible chromosomal islands) are maintained across bacterial species despite apparent fitness costs.

### Workflow

#### 1. Hypothesis-Driven Exploration

```bash
# Frame as a research question
co-scientist research start \
  "Why are cf-PICIs found in many bacterial species despite apparent fitness costs?" \
  --domain microbiology \
  --approach hypothesis-driven \
  --count 25
```

#### 2. Structured Hypothesis Generation

```bash
# Generate hypotheses using different strategies
co-scientist hypotheses generate-batch res_mech456 \
  --strategies literature,debate,assumptions \
  --count-per-strategy 10
```

**Strategies Explained:**
- `literature`: Mine existing research
- `debate`: Simulate scientific arguments
- `assumptions`: Challenge fundamental assumptions

#### 3. Mechanistic Simulation

```bash
# Test hypotheses through simulation
co-scientist hypotheses simulate hyp_mech_12 \
  --simulation-type molecular-dynamics \
  --parameters default \
  --output simulation-results.json
```

#### 4. Cross-Species Analysis

```bash
# Compare mechanism across species
co-scientist hypotheses analyze-conservation hyp_mech_12 \
  --species "E. coli,S. aureus,V. cholerae" \
  --phylogeny-aware \
  --output conservation-analysis.pdf
```

#### 5. Collaborative Refinement

```bash
# Share with colleague for input
co-scientist hypotheses share hyp_mech_12 \
  --collaborator colleague@university.edu \
  --permissions comment,rate

# Incorporate feedback
co-scientist hypotheses update hyp_mech_12 \
  --incorporate-feedback \
  --reviewer colleague@university.edu
```

#### 6. Integration with Experimental Data

```bash
# Upload experimental results
co-scientist data upload \
  --research res_mech456 \
  --type "growth-curves" \
  --file growth-data.csv

# Re-evaluate hypotheses against data
co-scientist hypotheses rerank res_mech456 \
  --consider-experimental-data \
  --data-weight 0.7
```

#### 7. Timeline Reconstruction

```bash
# Generate research narrative
co-scientist results narrative res_mech456 \
  --style timeline \
  --include-dead-ends \
  --output mechanism-discovery-journey.md
```

### Expected Outcomes

- **25 mechanistic hypotheses** generated
- **3-5 testable mechanisms** identified
- **Experimental protocols** for each mechanism
- **Comparative analysis** across species
- **Discovery of conditional benefits** (e.g., stress response)

---

## Hypothesis Validation

### Scenario
You have a preliminary hypothesis and want to validate and strengthen it before experimental work.

### Workflow

#### 1. Submit Initial Hypothesis

```bash
# Enter your hypothesis
co-scientist hypotheses submit res_validation \
  --summary "Autophagy dysfunction drives neurodegeneration in Alzheimer's" \
  --description "$(cat my-hypothesis.txt)" \
  --protocol "$(cat my-protocol.txt)" \
  --confidence 0.6
```

#### 2. Comprehensive Review

```bash
# Request multi-level review
co-scientist hypotheses review hyp_mine_01 \
  --review-types initial,full,deep-verification,observation \
  --output detailed-review.json
```

#### 3. Literature Validation

```bash
# Check novelty and grounding
co-scientist hypotheses validate hyp_mine_01 \
  --check-novelty \
  --literature-depth comprehensive \
  --output validation-report.md
```

**Report Includes:**
- **Novelty score**: 0.7 (moderately novel)
- **Similar work**: 5 related papers found
- **Supporting evidence**: 12 papers support mechanism
- **Contradictory evidence**: 2 papers challenge assumption
- **Gaps identified**: 3 unexplored aspects

#### 4. Identify Weaknesses

```bash
# Generate critique
co-scientist hypotheses critique hyp_mine_01 \
  --perspective skeptical \
  --output critique.md
```

#### 5. Strengthen Hypothesis

```bash
# Evolve to address weaknesses
co-scientist hypotheses evolve hyp_mine_01 \
  --strategy refine \
  --address-weaknesses \
  --focus "experimental-validation"
```

#### 6. Generate Alternative Hypotheses

```bash
# Create variants for comparison
co-scientist hypotheses generate-alternatives hyp_mine_01 \
  --count 5 \
  --variation-type mechanism \
  --output alternatives.json
```

#### 7. Tournament Validation

```bash
# Compete against system-generated alternatives
co-scientist hypotheses tournament \
  --hypotheses hyp_mine_01,hyp_alt_01,hyp_alt_02,hyp_alt_03 \
  --format debate \
  --output tournament-results.json
```

#### 8. Refined Output

```bash
# Export validated, strengthened hypothesis
co-scientist hypotheses export hyp_mine_01_refined \
  --format nih \
  --include-validation-history \
  --output validated-hypothesis.pdf
```

### Expected Outcomes

- **Strengthened hypothesis** with better literature support
- **Identified weaknesses** and mitigation strategies
- **5 alternative mechanisms** for comparison
- **Tournament validation** showing competitive performance
- **Publication-ready** hypothesis statement

---

## Literature Synthesis

### Scenario
Synthesize recent literature on a topic to identify knowledge gaps and research opportunities.

### Workflow

#### 1. Literature-Focused Research

```bash
# Start with literature emphasis
co-scientist research start \
  "Synthesize recent advances in CRISPR base editing for therapeutic applications" \
  --domain "molecular-biology" \
  --mode literature-synthesis \
  --date-range "2023-2025"
```

#### 2. Systematic Literature Search

```bash
# Configure comprehensive search
co-scientist literature search res_synth \
  --databases "pubmed,arxiv,biorxiv" \
  --keywords "CRISPR,base-editing,therapeutic" \
  --max-papers 200 \
  --quality-filter high
```

#### 3. Theme Extraction

```bash
# Identify major themes
co-scientist literature analyze-themes res_synth \
  --method clustering \
  --min-theme-size 5 \
  --output themes.json
```

#### 4. Gap Analysis

```bash
# Identify understudied areas
co-scientist literature find-gaps res_synth \
  --approach citation-analysis \
  --include-emerging-topics \
  --output gaps-report.md
```

#### 5. Generate Gap-Focused Hypotheses

```bash
# Create hypotheses targeting gaps
co-scientist hypotheses generate res_synth \
  --focus knowledge-gaps \
  --count 20 \
  --output gap-hypotheses.json
```

#### 6. Timeline Analysis

```bash
# Track field evolution
co-scientist literature timeline res_synth \
  --granularity monthly \
  --metrics "publications,citations,topics" \
  --output evolution-timeline.html
```

#### 7. Synthesis Report

```bash
# Generate comprehensive review
co-scientist results synthesize res_synth \
  --format review-article \
  --sections "intro,themes,gaps,future-directions" \
  --citations-style nature \
  --output crispr-synthesis.md
```

### Expected Outcomes

- **200 papers analyzed** systematically
- **8-10 major themes** identified
- **5-7 knowledge gaps** highlighted
- **20 gap-focused hypotheses** generated
- **Timeline visualization** of field evolution
- **Review article draft** ready for refinement

---

## Collaborative Research

### Scenario
Multiple researchers working together on a complex problem.

### Workflow

#### 1. Team Research Project

```bash
# Create shared project
co-scientist research start \
  "Develop novel immunotherapies for pancreatic cancer" \
  --domain oncology \
  --mode collaborative \
  --team-members "alice@uni.edu,bob@uni.edu,carol@uni.edu"
```

#### 2. Parallel Hypothesis Generation

```bash
# Each researcher generates hypotheses independently
# Alice (small molecules)
co-scientist hypotheses generate res_team \
  --focus "small-molecule-immunomodulators" \
  --count 15 \
  --author alice@uni.edu

# Bob (cell therapy)
co-scientist hypotheses generate res_team \
  --focus "CAR-T-modifications" \
  --count 15 \
  --author bob@uni.edu

# Carol (combination therapy)
co-scientist hypotheses generate res_team \
  --focus "combination-strategies" \
  --count 15 \
  --author carol@uni.edu
```

#### 3. Cross-Review

```bash
# Each member reviews others' hypotheses
co-scientist hypotheses review-batch res_team \
  --reviewer bob@uni.edu \
  --author-filter alice@uni.edu \
  --review-type full
```

#### 4. Consensus Building

```bash
# Identify consensus favorites
co-scientist hypotheses consensus res_team \
  --reviewers "alice@uni.edu,bob@uni.edu,carol@uni.edu" \
  --threshold 0.7 \
  --output consensus-hypotheses.json
```

#### 5. Synergy Discovery

```bash
# Find complementary hypotheses
co-scientist hypotheses find-synergies res_team \
  --method semantic-similarity \
  --min-similarity 0.6 \
  --output synergies.json
```

#### 6. Combination Hypotheses

```bash
# Generate combination strategies
co-scientist hypotheses combine \
  hyp_alice_05 hyp_bob_12 \
  --strategy synergistic \
  --output hyp_combined_01.json
```

#### 7. Team Tournament

```bash
# Run team-wide tournament
co-scientist hypotheses tournament res_team \
  --all-hypotheses \
  --weighted-by-expertise \
  --output team-rankings.json
```

#### 8. Collaborative Export

```bash
# Generate multi-author grant
co-scientist results export res_team \
  --format nih-r01 \
  --authors "Alice Smith,Bob Johnson,Carol Williams" \
  --contributions-section \
  --output team-grant-proposal.pdf
```

### Expected Outcomes

- **45 diverse hypotheses** (15 per researcher)
- **Cross-pollination** of ideas through review
- **Consensus identification** on best approaches
- **5-7 combination strategies** identified
- **Unified grant proposal** with clear contributions

---

## Automation and Scripting

### Automated Weekly Research Updates

```bash
#!/bin/bash
# weekly-research-update.sh

RESEARCH_ID="res_ongoing_123"
DATE=$(date +%Y-%m-%d)

# Generate new hypotheses
co-scientist hypotheses generate $RESEARCH_ID --count 10

# Run reviews
co-scientist hypotheses review-all $RESEARCH_ID --review-type initial

# Update rankings
co-scientist results top $RESEARCH_ID --update-elo

# Generate report
co-scientist results summary $RESEARCH_ID \
  --format markdown \
  --include-changes \
  --since "7 days ago" \
  --output reports/update-$DATE.md

# Email report (if configured)
co-scientist notify send \
  --recipients "team@university.edu" \
  --subject "Weekly Research Update: $DATE" \
  --body reports/update-$DATE.md
```

### Continuous Hypothesis Testing

```bash
#!/bin/bash
# continuous-testing.sh

RESEARCH_ID="res_experimental"

while true; do
  # Check for new experimental data
  if co-scientist data check-updates $RESEARCH_ID; then
    echo "New data available, re-evaluating hypotheses..."

    # Re-rank hypotheses against new data
    co-scientist hypotheses rerank $RESEARCH_ID \
      --consider-experimental-data

    # Identify invalidated hypotheses
    co-scientist hypotheses validate-against-data $RESEARCH_ID \
      --mark-invalidated

    # Generate new hypotheses based on findings
    co-scientist hypotheses generate $RESEARCH_ID \
      --mode data-driven \
      --count 5

    echo "Re-evaluation complete."
  fi

  # Wait 1 hour
  sleep 3600
done
```

---

## Best Practices Across All Workflows

### 1. Version Control

```bash
# Track all exports with git
git init research-project
git add results/
git commit -m "Initial hypothesis generation"
```

### 2. Reproducibility

```bash
# Save full configuration
co-scientist config export \
  --include-seeds \
  --include-model-versions \
  --output config-snapshot.yaml
```

### 3. Cost Management

```bash
# Set budget limits
co-scientist config set \
  --max-monthly-cost 500 \
  --alert-threshold 400

# Check current usage
co-scientist usage summary --month current
```

### 4. Quality Checks

```bash
# Validate before major decisions
co-scientist hypotheses validate-batch res_xyz \
  --min-elo 1400 \
  --quality-checks all \
  --output validation-report.json
```

### 5. Documentation

```bash
# Generate methodology documentation
co-scientist research document res_xyz \
  --include-methods \
  --include-parameters \
  --format markdown \
  --output methods-section.md
```

---

## Conclusion

These example workflows demonstrate the flexibility of the AI Co-Scientist system across different research scenarios. Adapt these patterns to your specific needs and combine elements from multiple workflows as appropriate.

For more information, see:
- [User Guide](user-guide.md) - Comprehensive system documentation
- [CLI User Guide](cli-user-guide.md) - Detailed command reference
- [API Reference](api-reference.md) - Programmatic access

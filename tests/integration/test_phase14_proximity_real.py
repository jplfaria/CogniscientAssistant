"""Phase 14 Real LLM Tests - Proximity Agent.

This module tests the Proximity Agent's actual behavior with real LLMs
to verify that it exhibits expected AI capabilities in cluster summarization.

Note: The Proximity Agent uses embeddings (not LLMs) for similarity calculation.
LLMs are ONLY used for generating cluster summaries via GenerateClusterSummary.
"""

import pytest
from uuid import uuid4

from src.agents.proximity import ProximityAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    ExperimentalProtocol,
    ResearchGoal,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.argo_provider import ArgoLLMProvider


@pytest.mark.real_llm
class TestProximityAgentRealLLM:
    """Tests for Proximity Agent with real LLM models.

    Focus: Cluster theme generation quality (the ONLY LLM-based operation).
    Similarity calculation uses embeddings and is tested separately.
    """

    async def test_cluster_theme_generation_quality(self):
        """Test that Claude generates meaningful cluster themes.

        Verifies:
        - Identifies common themes across similar hypotheses
        - Generates concise, accurate cluster descriptions
        - Extracts shared concepts correctly
        - Identifies distinguishing features
        - Selects representative hypothesis appropriately
        """
        # Create real agent with Claude
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        proximity_agent = ProximityAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        # Create research goal
        research_goal = ResearchGoal(
            description="Develop novel therapeutic approaches for acute myeloid leukemia (AML)",
            constraints=[
                "Focus on drug repurposing or combination therapies",
                "Target leukemic stem cells",
                "Consider metabolic vulnerabilities"
            ]
        )

        # Create a cluster of related hypotheses about AML metabolism
        hypotheses = [
            Hypothesis(
                id=uuid4(),
                summary="Metformin targets AMPK pathway to inhibit AML cell proliferation",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                Metformin, a widely-used diabetes drug, activates AMPK which inhibits
                mTOR signaling and reduces protein synthesis in rapidly dividing AML cells.
                AMPK activation also promotes autophagy, which can induce apoptosis in
                leukemic cells. This metabolic stress approach may be particularly effective
                against chemotherapy-resistant leukemic stem cells.
                """,
                novelty_claim="Repurposing metformin to target metabolic vulnerabilities in AML",
                assumptions=["AMPK activation is lethal to AML cells", "Metformin reaches therapeutic levels"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Test metformin efficacy in AML cell lines and mouse models",
                    methodology="In vitro growth inhibition assays, AML xenograft studies with metformin treatment",
                    required_resources=["AML cell lines", "Mouse models", "Metformin"],
                    timeline="12 months",
                    success_metrics=["IC50 < 1mM", "Reduced tumor burden in vivo"],
                    potential_challenges=["Drug concentration in bone marrow", "Resistance mechanisms"],
                    safety_considerations=["Well-established safety profile in diabetes"]
                ),
                supporting_evidence=[],
                confidence_score=0.78,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="Rapamycin inhibits mTOR signaling to target leukemic stem cells",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                Rapamycin, an mTOR inhibitor, disrupts protein synthesis and metabolic
                pathways essential for leukemic stem cell maintenance. mTOR inhibition
                reduces oxidative phosphorylation and forces AML cells to rely on glycolysis,
                which can be further targeted. Rapamycin has shown promise in preclinical
                AML models, particularly against stem cell populations.
                """,
                novelty_claim="Targeting mTOR pathway to eliminate leukemic stem cells",
                assumptions=["mTOR is essential for LSC survival", "Rapamycin penetrates bone marrow"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Evaluate rapamycin against AML stem cells",
                    methodology="Stem cell enrichment, in vitro colony assays, engraftment studies",
                    required_resources=["AML patient samples", "Flow cytometry", "Rapamycin"],
                    timeline="18 months",
                    success_metrics=["Reduced LSC frequency", "Impaired engraftment"],
                    potential_challenges=["Immunosuppressive effects", "Resistance development"],
                    safety_considerations=["Monitor for infections", "Drug interactions"]
                ),
                supporting_evidence=[],
                confidence_score=0.75,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="Metformin + rapamycin combination for synergistic AML inhibition",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                Combining metformin (AMPK activator) with rapamycin (mTOR inhibitor)
                creates a two-pronged metabolic attack on AML cells. Metformin upstream
                activation of AMPK reinforces rapamycin's mTOR inhibition, while also
                independently reducing mitochondrial complex I activity. This combination
                may prevent escape mechanisms and achieve deeper responses.
                """,
                novelty_claim="Dual metabolic targeting with metformin-rapamycin combination",
                assumptions=["Combination is more effective than monotherapy", "Toxicity is manageable"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Test synergy of metformin and rapamycin in AML",
                    methodology="Combination dose-response studies, synergy analysis, in vivo efficacy",
                    required_resources=["Both drugs", "AML models", "Metabolomics platform"],
                    timeline="24 months",
                    success_metrics=["Synergistic growth inhibition", "Superior in vivo efficacy"],
                    potential_challenges=["Optimal dosing ratios", "Overlapping toxicities"],
                    safety_considerations=["Monitor metabolic side effects", "Drug-drug interactions"]
                ),
                supporting_evidence=[],
                confidence_score=0.82,
                generation_method="debate",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
        ]

        # Identify clusters (this will call the real LLM for cluster summaries)
        clusters = await proximity_agent.identify_clusters(
            hypotheses=hypotheses,
            research_goal=research_goal
        )

        # Verify cluster was created (all 3 hypotheses are about AML metabolism)
        assert len(clusters) >= 1, "Should identify at least one cluster"

        # Get the main cluster (should contain most/all hypotheses)
        main_cluster = max(clusters, key=lambda c: len(c.member_ids))
        assert len(main_cluster.member_ids) >= 2, "Main cluster should have multiple members"

        # Verify theme generation quality
        assert main_cluster.theme is not None, "Cluster should have a theme"
        assert len(main_cluster.theme) > 10, "Theme should be descriptive"

        theme_lower = main_cluster.theme.lower()

        # Theme should capture the metabolic focus
        metabolic_markers = [
            'metabolic', 'metabolism', 'ampk', 'mtor',
            'pathway', 'targeting', 'inhibit', 'signaling'
        ]
        metabolic_count = sum(1 for marker in metabolic_markers if marker in theme_lower)
        assert metabolic_count >= 2, \
            f"Cluster theme should reflect metabolic focus, found {metabolic_count} markers in: {main_cluster.theme}"

        # Verify shared concepts identified
        assert len(main_cluster.shared_concepts) > 0, "Should identify shared concepts"

        # Check for relevant shared concepts
        shared_lower = ' '.join(main_cluster.shared_concepts).lower()
        concept_markers = ['aml', 'metabolic', 'mtor', 'ampk', 'stem', 'cell']
        concept_count = sum(1 for marker in concept_markers if marker in shared_lower)
        assert concept_count >= 2, \
            f"Shared concepts should include key themes, found {concept_count} markers"

        # Verify representative hypothesis selected
        assert main_cluster.representative_id is not None, "Should select representative hypothesis"
        assert main_cluster.representative_id in main_cluster.member_ids, \
            "Representative must be a cluster member"

        # Verify distinguishing features identified
        # (May be empty if all hypotheses are very similar, but if present should be meaningful)
        if main_cluster.distinguishing_features:
            assert len(main_cluster.distinguishing_features) > 0
            # Features should be specific
            features_text = ' '.join(main_cluster.distinguishing_features).lower()
            assert len(features_text) > 10, "Distinguishing features should be specific"

        # Verify internal similarity calculated
        assert 0.0 <= main_cluster.internal_similarity <= 1.0, \
            "Internal similarity should be in [0, 1] range"

    async def test_cluster_coherence_with_diverse_hypotheses(self):
        """Test clustering behavior with diverse hypotheses.

        Verifies:
        - Can identify multiple distinct clusters
        - Each cluster has coherent theme
        - Themes differentiate between clusters
        - Outlier hypotheses properly handled
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()
        argo_provider = ArgoLLMProvider()

        proximity_agent = ProximityAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider,
            config={'similarity_threshold': 0.6}  # Lower threshold to ensure clustering
        )

        research_goal = ResearchGoal(
            description="Develop novel therapeutic approaches across multiple disease areas",
            constraints=["Focus on mechanistic understanding", "Consider clinical feasibility"]
        )

        # Create hypotheses from different domains
        hypotheses = [
            # Cluster 1: Cardiovascular / Lipid metabolism
            Hypothesis(
                id=uuid4(),
                summary="Statins reduce cardiovascular risk through HMG-CoA reductase inhibition",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="Statins inhibit HMG-CoA reductase, the rate-limiting enzyme in cholesterol synthesis, reducing LDL cholesterol levels and cardiovascular events.",
                novelty_claim="Optimized statin dosing for primary prevention",
                assumptions=["LDL reduction translates to clinical benefit"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Optimize statin dosing strategies",
                    methodology="Retrospective analysis and prospective trial",
                    required_resources=["Patient cohorts", "Lipid assays"],
                    timeline="24 months",
                    success_metrics=["Reduced cardiovascular events"],
                    potential_challenges=["Patient adherence"],
                    safety_considerations=["Monitor liver function"]
                ),
                supporting_evidence=[],
                confidence_score=0.85,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="PCSK9 inhibitors for aggressive lipid lowering in high-risk patients",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="PCSK9 inhibitors block PCSK9 protein, increasing LDL receptor recycling and dramatically lowering LDL cholesterol beyond what statins achieve.",
                novelty_claim="PCSK9 inhibition for extreme lipid lowering",
                assumptions=["Further LDL reduction provides additional benefit"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Evaluate PCSK9 inhibitors in high-risk patients",
                    methodology="Phase 3 clinical trial with cardiovascular outcomes",
                    required_resources=["PCSK9 inhibitor", "Patient recruitment"],
                    timeline="36 months",
                    success_metrics=["LDL < 50 mg/dL", "Reduced events"],
                    potential_challenges=["Cost", "Injection burden"],
                    safety_considerations=["Monitor for immune responses"]
                ),
                supporting_evidence=[],
                confidence_score=0.80,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),

            # Cluster 2: Oncology / Immunotherapy
            Hypothesis(
                id=uuid4(),
                summary="Anti-PD-1 checkpoint blockade to unleash T-cell responses in melanoma",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="Blocking PD-1 removes T-cell inhibition, allowing immune system to attack melanoma. Multiple trials show durable responses.",
                novelty_claim="Optimized PD-1 blockade scheduling for melanoma",
                assumptions=["T-cells are present but suppressed"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Optimize anti-PD-1 dosing schedule",
                    methodology="Phase 2 trial testing dosing intervals",
                    required_resources=["Anti-PD-1 antibody", "Melanoma patients"],
                    timeline="30 months",
                    success_metrics=["Improved response rate", "Reduced toxicity"],
                    potential_challenges=["Immune-related adverse events"],
                    safety_considerations=["Monitor for autoimmunity"]
                ),
                supporting_evidence=[],
                confidence_score=0.88,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="CAR-T cells targeting CD19 for treatment of B-cell leukemias",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="Engineer patient T-cells to express chimeric antigen receptor targeting CD19 on B-cell leukemias. Produces dramatic responses in refractory patients.",
                novelty_claim="Improved CAR-T manufacturing for broader access",
                assumptions=["CD19 is stably expressed", "CAR-T persist in vivo"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Streamline CAR-T manufacturing process",
                    methodology="Process optimization and clinical validation",
                    required_resources=["Cell manufacturing facility", "Patient samples"],
                    timeline="36 months",
                    success_metrics=["Faster production", "Similar efficacy"],
                    potential_challenges=["Manufacturing complexity", "Cost"],
                    safety_considerations=["Cytokine release syndrome", "Neurotoxicity"]
                ),
                supporting_evidence=[],
                confidence_score=0.82,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
        ]

        # Identify clusters
        clusters = await proximity_agent.identify_clusters(
            hypotheses=hypotheses,
            research_goal=research_goal
        )

        # Verify multiple clusters identified (cardiovascular vs oncology)
        assert len(clusters) >= 2, \
            f"Should identify at least 2 distinct clusters (cardiovascular, oncology), got {len(clusters)}"

        # Verify each cluster has meaningful theme
        for cluster in clusters:
            assert cluster.theme is not None, f"Cluster {cluster.cluster_id} should have theme"
            assert len(cluster.theme) > 10, f"Cluster {cluster.cluster_id} theme should be descriptive"

            # Theme should not be generic
            generic_phrases = ['cluster of', 'group of', 'set of']
            theme_lower = cluster.theme.lower()
            is_too_generic = any(phrase in theme_lower for phrase in generic_phrases) and len(cluster.theme) < 50
            assert not is_too_generic, \
                f"Cluster theme should be specific, not generic: {cluster.theme}"

        # Verify themes differentiate clusters
        themes = [c.theme.lower() for c in clusters]

        # Check that at least one cluster mentions cardiovascular/lipid concepts
        cardio_markers = ['cardiovascular', 'lipid', 'cholesterol', 'ldl', 'statin']
        has_cardio_cluster = any(
            any(marker in theme for marker in cardio_markers)
            for theme in themes
        )

        # Check that at least one cluster mentions oncology/immune concepts
        onco_markers = ['cancer', 'oncology', 'immune', 'tumor', 'melanoma', 'car-t', 'checkpoint']
        has_onco_cluster = any(
            any(marker in theme for marker in onco_markers)
            for theme in themes
        )

        # At least one distinction should be clear
        assert has_cardio_cluster or has_onco_cluster, \
            f"Cluster themes should reflect domain differences. Themes: {themes}"

        # Verify each cluster has shared concepts
        for cluster in clusters:
            assert len(cluster.shared_concepts) > 0, \
                f"Cluster {cluster.cluster_id} should have shared concepts"

    async def test_semantic_similarity_understanding(self):
        """Test that cluster summaries reflect semantic similarity.

        Verifies:
        - Summaries accurately reflect hypothesis relationships
        - Similar mechanisms grouped appropriately
        - Different approaches distinguished in features
        - Representative hypothesis is truly representative
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()
        argo_provider = ArgoLLMProvider()

        proximity_agent = ProximityAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider,
            config={'similarity_threshold': 0.5}
        )

        research_goal = ResearchGoal(
            description="Develop novel approaches to combat antimicrobial resistance",
            constraints=["Consider both treatment and prevention", "Address multiple resistance mechanisms"]
        )

        # Create hypotheses about antimicrobial resistance with subtle differences
        hypotheses = [
            Hypothesis(
                id=uuid4(),
                summary="Bacteriophage therapy targeting carbapenem-resistant bacteria",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                Use engineered bacteriophages to specifically target and lyse carbapenem-resistant
                Enterobacteriaceae. Phages co-evolve with bacteria, potentially overcoming resistance.
                Cocktails of multiple phages prevent resistance development.
                """,
                novelty_claim="Personalized phage therapy for resistant infections",
                assumptions=["Phages can be quickly matched to bacterial strains"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Develop phage therapy protocol for resistant infections",
                    methodology="Phage isolation and characterization, efficacy testing",
                    required_resources=["Phage library", "Bacterial isolates"],
                    timeline="18 months",
                    success_metrics=["Bacterial clearance in models"],
                    potential_challenges=["Regulatory pathway", "Phage resistance"],
                    safety_considerations=["Endotoxin release", "Immune responses"]
                ),
                supporting_evidence=[],
                confidence_score=0.72,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="CRISPR-based antimicrobial targeting resistance genes",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                Deliver CRISPR-Cas systems to bacteria via phagemids to selectively cut and
                inactivate antibiotic resistance genes. This approach reverses resistance by
                eliminating resistance plasmids while leaving commensal bacteria intact.
                """,
                novelty_claim="CRISPR antimicrobials targeting resistance genes",
                assumptions=["CRISPR delivery is efficient", "Selective targeting is achievable"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Develop CRISPR antimicrobials for resistance",
                    methodology="CRISPR system design, delivery optimization, efficacy testing",
                    required_resources=["CRISPR constructs", "Phagemid vectors"],
                    timeline="24 months",
                    success_metrics=["Resistance gene elimination", "Selective killing"],
                    potential_challenges=["Delivery efficiency", "Specificity"],
                    safety_considerations=["Off-target effects", "Horizontal gene transfer"]
                ),
                supporting_evidence=[],
                confidence_score=0.68,
                generation_method="debate",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="Adjuvants that disable resistance mechanisms in combination with antibiotics",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                Develop small molecules that inhibit bacterial resistance mechanisms (efflux pumps,
                beta-lactamases, etc.) to be used alongside existing antibiotics. This resurrects
                the efficacy of older antibiotics against resistant strains.
                """,
                novelty_claim="Novel adjuvant classes for antibiotic potentiation",
                assumptions=["Adjuvants reach therapeutic levels", "Toxicity is acceptable"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Identify and validate resistance mechanism inhibitors",
                    methodology="High-throughput screening, synergy testing, optimization",
                    required_resources=["Compound libraries", "Resistant strains"],
                    timeline="30 months",
                    success_metrics=["Antibiotic MIC reduction >4-fold", "In vivo efficacy"],
                    potential_challenges=["Target specificity", "Pharmacokinetics"],
                    safety_considerations=["Host toxicity", "Microbiome effects"]
                ),
                supporting_evidence=[],
                confidence_score=0.80,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1200.0
            ),
        ]

        # Identify clusters
        clusters = await proximity_agent.identify_clusters(
            hypotheses=hypotheses,
            research_goal=research_goal
        )

        # Verify clustering occurred
        assert len(clusters) >= 1, "Should identify at least one cluster"

        # Find the main cluster
        main_cluster = max(clusters, key=lambda c: len(c.member_ids))

        # Verify theme captures antimicrobial resistance focus
        assert main_cluster.theme is not None
        theme_lower = main_cluster.theme.lower()

        # Theme should reflect the antimicrobial resistance domain
        resistance_markers = [
            'resistance', 'antimicrobial', 'antibiotic', 'bacteria',
            'resistant', 'infection', 'therapy', 'treatment'
        ]
        resistance_count = sum(1 for marker in resistance_markers if marker in theme_lower)
        assert resistance_count >= 2, \
            f"Theme should capture resistance focus, found {resistance_count} markers in: {main_cluster.theme}"

        # Verify shared concepts are relevant
        if main_cluster.shared_concepts:
            shared_text = ' '.join(main_cluster.shared_concepts).lower()
            # Should mention resistance-related concepts
            assert any(marker in shared_text for marker in resistance_markers), \
                f"Shared concepts should be relevant to antimicrobial resistance: {main_cluster.shared_concepts}"

        # Verify distinguishing features if present
        if main_cluster.distinguishing_features and len(main_cluster.distinguishing_features) > 0:
            features_text = ' '.join(main_cluster.distinguishing_features).lower()

            # Features should be specific (mention phage, CRISPR, adjuvant, etc.)
            specific_markers = ['phage', 'crispr', 'adjuvant', 'molecule', 'gene', 'delivery']
            specific_count = sum(1 for marker in specific_markers if marker in features_text)
            assert specific_count >= 1, \
                f"Distinguishing features should be specific: {main_cluster.distinguishing_features}"

        # Verify representative hypothesis is actually in the cluster
        assert main_cluster.representative_id in main_cluster.member_ids, \
            "Representative must be a cluster member"

        # Verify internal similarity is reasonable
        # (Should be moderate to high for related hypotheses, but not perfect)
        assert 0.3 <= main_cluster.internal_similarity <= 1.0, \
            f"Internal similarity should be reasonable for related hypotheses: {main_cluster.internal_similarity}"

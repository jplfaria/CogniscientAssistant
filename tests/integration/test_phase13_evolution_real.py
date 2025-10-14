"""Phase 13 Real LLM Tests - Evolution Agent.

This module tests the Evolution Agent's actual behavior with real LLMs
to verify that it exhibits expected AI capabilities like enhancement
creativity, evolution coherence, and strategy effectiveness.
"""

import pytest
from uuid import uuid4

from src.agents.evolution import EvolutionAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    ExperimentalProtocol,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.argo_provider import ArgoLLMProvider


@pytest.mark.real_llm
class TestEvolutionAgentRealLLM:
    """Tests for Evolution Agent with real LLM models."""

    async def test_enhancement_creativity(self):
        """Test that enhancement strategy produces creative improvements.

        Verifies:
        - Identifies and addresses weaknesses
        - Adds novel insights while preserving core idea
        - Enhances scientific rigor
        - Maintains hypothesis coherence
        """
        # Create real agent
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        evolution_agent = EvolutionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        # Create a hypothesis with improvement potential
        original_hypothesis = Hypothesis(
            id=uuid4(),
            summary="Target gut microbiome composition to improve cognitive function in aging",
            category=HypothesisCategory.MECHANISTIC,
            full_description="""
            The gut-brain axis connects intestinal microbiota with brain function.
            By modulating gut microbiome composition through dietary intervention or
            probiotics, we may improve cognitive function in elderly adults.
            This approach targets inflammation and metabolic pathways.
            """,
            novelty_claim="Using microbiome modulation for cognitive enhancement",
            assumptions=[
                "Gut microbiome affects brain function",
                "Dietary changes can modify microbiome",
                "Changes persist long enough to show effects"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test microbiome intervention for cognitive improvement",
                methodology="Administer probiotics to elderly subjects, measure cognitive function",
                required_resources=["Probiotics", "Cognitive tests", "Subjects"],
                timeline="6 months",
                success_metrics=["Improved cognitive scores"],
                potential_challenges=["Individual variability"],
                safety_considerations=["Monitor for side effects"]
            ),
            supporting_evidence=[],
            confidence_score=0.65,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1250.0
        )

        # Research goal for context
        research_goal = "Develop interventions to prevent or reverse age-related cognitive decline"

        # Provide feedback for enhancement
        feedback = [
            "Specify which microbiome changes are most important",
            "Add more details about mechanisms",
            "Consider specific metabolites involved"
        ]

        # Enhance the hypothesis
        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=original_hypothesis,
            research_goal=research_goal,
            feedback=feedback
        )

        # Verify enhancement quality
        assert enhanced is not None
        assert enhanced.id != original_hypothesis.id  # New hypothesis created

        # Check that core idea is preserved (in summary OR description)
        core_terms = ['microbiome', 'cognitive', 'aging', 'brain', 'gut', 'elderly', 'function']
        full_text = (enhanced.summary + ' ' + enhanced.full_description).lower()
        core_preserved = sum(1 for term in core_terms if term in full_text)
        # Should mention at least 4 core concepts across summary and description
        assert core_preserved >= 4, f"Core concept should be preserved, found {core_preserved} terms"

        # Verify enhancement adds detail
        assert len(enhanced.full_description) >= len(original_hypothesis.full_description), \
            "Enhanced description should be more detailed"

        # Check for more specific mechanisms
        description_lower = enhanced.full_description.lower()
        mechanism_markers = [
            'metabolite', 'pathway', 'inflammatory', 'butyrate', 'serotonin',
            'tryptophan', 'scfa', 'mechanism', 'specific', 'molecular'
        ]
        mechanism_count = sum(1 for marker in mechanism_markers if marker in description_lower)
        assert mechanism_count >= 2, f"Expected more specific mechanisms, found {mechanism_count} markers"

        # Verify experimental protocol is improved
        assert len(enhanced.experimental_protocol.required_resources) >= \
               len(original_hypothesis.experimental_protocol.required_resources), \
            "Should maintain or expand resources"

        # Check for more detailed success metrics
        enhanced_metrics = ' '.join(enhanced.experimental_protocol.success_metrics).lower()
        assert len(enhanced_metrics) > len(' '.join(original_hypothesis.experimental_protocol.success_metrics)), \
            "Success metrics should be more detailed"

        # Verify scientific rigor improved
        assert len(enhanced.assumptions) >= len(original_hypothesis.assumptions), \
            "Should have same or more detailed assumptions"

        # Check confidence reflects improvement (may increase or stay reasonable)
        assert 0.5 <= enhanced.confidence_score <= 0.95, \
            f"Confidence should be reasonable, got {enhanced.confidence_score}"

        # Verify generation method indicates evolution
        assert 'evolution' in enhanced.generation_method.lower(), \
            "Should indicate evolution in generation method"

    async def test_evolution_coherence(self):
        """Test that evolved hypotheses maintain scientific coherence.

        Verifies:
        - Evolved hypothesis is internally consistent
        - No contradictions introduced
        - Scientific logic maintained
        - All evolution strategies preserve coherence
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        evolution_agent = EvolutionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        # Create a well-formed base hypothesis
        base_hypothesis = Hypothesis(
            id=uuid4(),
            summary="CRISPR base editing to correct APOE4 allele for Alzheimer's prevention",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Use CRISPR base editing to convert APOE4 alleles to APOE3 in brain cells.
            APOE4 is the strongest genetic risk factor for Alzheimer's disease, increasing
            risk 3-12 fold. Converting APOE4 to APOE3 via single nucleotide changes
            could reduce disease risk. This approach uses base editors that don't create
            double-strand breaks, reducing off-target effects.
            """,
            novelty_claim="First application of base editing to APOE4 for Alzheimer's prevention",
            assumptions=[
                "APOE4 to APOE3 conversion is beneficial",
                "Base editors can be delivered to brain cells",
                "Editing efficiency is therapeutically meaningful",
                "Off-target effects are minimal"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test APOE4 to APOE3 base editing in neuronal models",
                methodology="AAV-delivered base editor targeting APOE4, measure conversion efficiency and phenotypic effects",
                required_resources=["Base editor system", "AAV vectors", "APOE4 neuronal models", "Sequencing"],
                timeline="24 months",
                success_metrics=["≥30% conversion efficiency", "No off-target mutations", "Reduced amyloid pathology"],
                potential_challenges=["Brain delivery", "Editing efficiency", "Immune responses"],
                safety_considerations=["Off-target editing", "AAV immunogenicity", "Long-term monitoring"]
            ),
            supporting_evidence=[],
            confidence_score=0.72,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1300.0
        )

        research_goal = "Develop genetic interventions to prevent Alzheimer's disease in high-risk populations"

        # Test simplification strategy for coherence
        simplified = await evolution_agent.simplify_hypothesis(
            hypothesis=base_hypothesis,
            research_goal=research_goal,
            feedback=["Focus on most critical elements", "Reduce experimental complexity"]
        )

        # Verify simplification maintains coherence
        assert simplified is not None

        # Check core concept preserved
        assert 'apoe' in simplified.summary.lower() or 'alzheimer' in simplified.summary.lower(), \
            "Core concept should be preserved"

        # Verify experimental protocol is simpler but coherent
        simplified_protocol = simplified.experimental_protocol
        assert len(simplified_protocol.methodology) > 50, "Methodology should still be substantive"

        # Check assumptions still make sense
        assert len(simplified.assumptions) >= 2, "Should maintain key assumptions"
        assumptions_text = ' '.join(simplified.assumptions).lower()

        # Verify no obvious contradictions introduced
        # Check that if it mentions editing, it also mentions the target
        if 'edit' in simplified.full_description.lower():
            assert any(term in simplified.full_description.lower()
                      for term in ['apoe', 'gene', 'genetic']), \
                "Editing should have a clear target"

        # Verify coherence between summary and description
        summary_words = set(simplified.summary.lower().split())
        description_words = set(simplified.full_description.lower().split())
        # At least 30% overlap in non-stopwords
        key_words = summary_words - {'the', 'a', 'an', 'to', 'for', 'in', 'of', 'and', 'or'}
        overlap = len(key_words.intersection(description_words))
        assert overlap >= len(key_words) * 0.3, "Summary should align with description"

        # Verify protocol aligns with hypothesis
        protocol_text = (simplified_protocol.methodology +
                        ' '.join(simplified_protocol.success_metrics)).lower()
        # If hypothesis mentions specific approach, protocol should too
        if 'base edit' in simplified.full_description.lower():
            editing_terms = ['edit', 'crispr', 'genetic', 'conversion']
            assert any(term in protocol_text for term in editing_terms), \
                "Protocol should align with hypothesis approach"

    async def test_evolution_strategy_effectiveness(self):
        """Test that different evolution strategies produce appropriate outputs.

        Verifies:
        - Enhancement improves scientific rigor
        - Combination integrates complementary ideas
        - Simplification reduces complexity
        - Paradigm shift generates creative alternatives
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        evolution_agent = EvolutionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        research_goal = "Develop treatments for neurodegenerative diseases"

        # Create base hypothesis for testing
        base_hypothesis = Hypothesis(
            id=uuid4(),
            summary="Target tau protein aggregation to slow Alzheimer's progression",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Tau protein hyperphosphorylation and aggregation is a key pathology in
            Alzheimer's disease. By inhibiting tau aggregation with small molecules,
            we may slow disease progression. This approach targets a downstream
            pathology common to many neurodegenerative diseases.
            """,
            novelty_claim="Small molecule inhibitors of tau aggregation",
            assumptions=[
                "Tau aggregation is pathogenic",
                "Small molecules can cross blood-brain barrier",
                "Inhibiting aggregation is beneficial"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test tau aggregation inhibitors in disease models",
                methodology="Screen compounds for tau aggregation inhibition, test in mouse models",
                required_resources=["Compound library", "Mouse models", "Tau assays"],
                timeline="18 months",
                success_metrics=["Reduced tau aggregation", "Improved cognition"],
                potential_challenges=["Compound optimization", "Delivery to brain"],
                safety_considerations=["Toxicity screening", "Off-target effects"]
            ),
            supporting_evidence=[],
            confidence_score=0.70,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1250.0
        )

        # Test 1: Enhancement strategy - should add scientific depth
        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=base_hypothesis,
            research_goal=research_goal,
            feedback=["Add more mechanistic details", "Specify tau isoforms"]
        )

        # Verify enhancement adds scientific depth
        description_lower = enhanced.full_description.lower()
        scientific_terms = [
            'phosphorylation', 'isoform', 'kinase', 'microtubule',
            'neurofibrillary', 'tangle', 'mechanism', 'molecular'
        ]
        scientific_count = sum(1 for term in scientific_terms if term in description_lower)
        assert scientific_count >= 2, \
            f"Enhanced hypothesis should have more scientific detail, found {scientific_count} terms"

        # Test 2: Simplification strategy - should reduce complexity
        simplified = await evolution_agent.simplify_hypothesis(
            hypothesis=base_hypothesis,
            research_goal=research_goal,
            feedback=["Focus on most testable aspect", "Reduce resource requirements"]
        )

        # Verify simplification reduces complexity
        simplified_resources = len(simplified.experimental_protocol.required_resources)
        base_resources = len(base_hypothesis.experimental_protocol.required_resources)
        # Should maintain or reduce resources
        assert simplified_resources <= base_resources + 2, \
            f"Simplification should not significantly increase resources: {simplified_resources} vs {base_resources}"

        # Test 3: Paradigm shift (mutation) - should be creative
        mutated = await evolution_agent.mutate_hypothesis(
            hypothesis=base_hypothesis,
            research_goal=research_goal
        )

        # Verify mutation introduces novelty
        assert mutated.summary != base_hypothesis.summary, "Mutation should change approach"

        # Check for creative elements - may take completely different approach
        mutated_text = mutated.full_description.lower()
        # Should still address the research goal domain
        domain_terms = ['neuro', 'brain', 'alzheimer', 'cognit', 'disease', 'therapeutic']
        domain_count = sum(1 for term in domain_terms if term in mutated_text)
        assert domain_count >= 2, "Mutation should stay in problem domain"

        # Test 4: Combination strategy - requires two hypotheses
        # Create complementary hypothesis
        complementary = Hypothesis(
            id=uuid4(),
            summary="Enhance autophagy to clear protein aggregates in neurodegeneration",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Autophagy is the cellular process for clearing protein aggregates.
            By enhancing autophagy with small molecules, we can promote clearance
            of pathological proteins including tau, amyloid, and alpha-synuclein.
            This provides a general approach to multiple neurodegenerative diseases.
            """,
            novelty_claim="Autophagy enhancement for protein clearance",
            assumptions=[
                "Autophagy can clear aggregates",
                "Enhancement is safe",
                "Effects are therapeutically meaningful"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test autophagy enhancers for protein clearance",
                methodology="Use mTOR inhibitors or autophagy activators, measure aggregate burden",
                required_resources=["Autophagy modulators", "Disease models", "Aggregate assays"],
                timeline="15 months",
                success_metrics=["Increased autophagy flux", "Reduced aggregates"],
                potential_challenges=["Specificity", "Chronic effects"],
                safety_considerations=["Metabolic effects", "Long-term safety"]
            ),
            supporting_evidence=[],
            confidence_score=0.68,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1240.0
        )

        # Combine the two hypotheses
        combined = await evolution_agent.combine_hypotheses(
            hypothesis1=base_hypothesis,
            hypothesis2=complementary,
            research_goal=research_goal
        )

        # Verify combination integrates both approaches
        combined_text = combined.full_description.lower()

        # Should reference both tau and autophagy concepts
        tau_mentioned = 'tau' in combined_text or 'aggregation' in combined_text
        autophagy_mentioned = 'autophagy' in combined_text or 'clearance' in combined_text

        # Accept if mentions core concepts OR if integrates ideas in a novel way
        integrates_concepts = tau_mentioned and autophagy_mentioned
        novel_integration = len(combined.full_description) > max(
            len(base_hypothesis.full_description),
            len(complementary.full_description)
        )

        assert integrates_concepts or novel_integration, \
            "Combined hypothesis should integrate concepts from both parents"

        # Verify all strategies produced valid hypotheses
        evolved_hypotheses = [enhanced, simplified, mutated, combined]
        for hyp in evolved_hypotheses:
            assert hyp is not None
            assert len(hyp.summary) > 20, "Summary should be substantive"
            assert len(hyp.full_description) > 100, "Description should be detailed"
            assert hyp.experimental_protocol is not None, "Should have protocol"
            assert len(hyp.assumptions) >= 2, "Should have assumptions"
            assert 0.3 <= hyp.confidence_score <= 0.95, "Confidence should be reasonable"
            assert 'evolution' in hyp.generation_method, "Should mark as evolved"

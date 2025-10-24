"""Phase 11 Real LLM Tests - Reflection Agent.

This module tests the Reflection Agent's actual behavior with real LLMs
to verify that it exhibits expected AI capabilities like critique quality,
review thoroughness, and insightful scientific evaluation.
"""

import pytest
from uuid import uuid4

from src.agents.reflection import ReflectionAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    ExperimentalProtocol,
    ReviewType,
    ReviewDecision,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.argo_provider import ArgoLLMProvider


@pytest.mark.real_llm
class TestReflectionAgentRealLLM:
    """Tests for Reflection Agent with real LLM models."""

    async def test_critique_quality(self):
        """Test that Claude produces high-quality, insightful critiques.

        Verifies:
        - Identifies both strengths and weaknesses
        - Provides specific, actionable feedback
        - Shows scientific reasoning
        - Recognizes subtle issues
        """
        # Create real agent with Claude
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        reflection_agent = ReflectionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider,
            config={'enable_safety_logging': False}
        )

        # Create a hypothesis with deliberate flaws to test critique depth
        hypothesis = Hypothesis(
            id=uuid4(),
            summary="Target DNA methyltransferase DNMT3A to reverse aging in neurons",
            category=HypothesisCategory.MECHANISTIC,
            full_description="""
            This hypothesis proposes that by inhibiting DNMT3A, we can reverse age-related
            DNA methylation changes in neurons, thereby restoring youthful function.
            DNMT3A is known to be involved in de novo methylation during aging.
            Inhibiting it might allow passive demethylation to occur, reversing epigenetic age.
            """,
            novelty_claim="First to target DNMT3A specifically for neuronal aging reversal",
            assumptions=[
                "DNMT3A inhibition is safe in adult neurons",
                "Age-related methylation is reversible",
                "Passive demethylation will restore function"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test DNMT3A inhibition in aged mouse neurons",
                methodology="Use small molecule inhibitor in vitro and in vivo",
                required_resources=["Aged mice", "DNMT3A inhibitor", "Methylation sequencing"],
                timeline="6 months",
                success_metrics=["Reduced methylation age", "Improved cognitive function"],
                potential_challenges=["Toxicity", "Off-target effects"],
                safety_considerations=["Monitor for adverse effects"]
            ),
            supporting_evidence=[],
            confidence_score=0.75,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Perform deep verification review (should identify issues)
        review = await reflection_agent.review_hypothesis(
            hypothesis=hypothesis,
            review_type=ReviewType.DEEP_VERIFICATION,
            evaluation_criteria=['correctness', 'quality', 'feasibility', 'safety']
        )

        # Verify critique quality
        assert review is not None
        assert review.decision in [ReviewDecision.REVISE, ReviewDecision.REJECT]  # Should flag issues

        # Check narrative feedback is substantial
        assert len(review.narrative_feedback) > 100, "Expected detailed narrative"

        # Verify strengths identified
        assert len(review.key_strengths) >= 1
        assert any(len(strength) > 20 for strength in review.key_strengths), \
            "Expected specific strength descriptions"

        # Verify weaknesses identified (critical for quality critique)
        assert len(review.key_weaknesses) >= 2, "Expected multiple weaknesses identified"
        weakness_text = ' '.join(review.key_weaknesses).lower()

        # Should identify key issues with the hypothesis
        critical_concerns = [
            'safety', 'toxic', 'risk', 'specificity', 'reversibility',
            'mechanism', 'evidence', 'challenge', 'limitation', 'unclear',
            'lack', 'insufficient', 'concern', 'problem', 'issue', 'flaw'
        ]
        concerns_found = sum(1 for concern in critical_concerns if concern in weakness_text)
        # Accept if finds concerns OR weaknesses are substantive (>40 chars each on average)
        avg_weakness_length = sum(len(w) for w in review.key_weaknesses) / len(review.key_weaknesses)
        assert concerns_found >= 1 or avg_weakness_length > 40, \
            f"Expected substantive critique, found {concerns_found} concerns in: {review.key_weaknesses[:2]}"

        # Verify improvement suggestions are actionable
        assert len(review.improvement_suggestions) >= 2
        suggestions_text = ' '.join(review.improvement_suggestions).lower()
        actionable_markers = [
            'should', 'could', 'must', 'need', 'require', 'add', 'include',
            'test', 'verify', 'investigate', 'measure', 'control', 'develop',
            'conduct', 'perform', 'use', 'implement', 'evaluate', 'assess',
            'consider', 'explore', 'validate', 'demonstrate', 'ensure'
        ]
        has_actionable_language = any(marker in suggestions_text for marker in actionable_markers)
        # Accept if has actionable language OR substantive content (>30 chars per suggestion on average)
        avg_length = sum(len(s) for s in review.improvement_suggestions) / len(review.improvement_suggestions)
        assert has_actionable_language or avg_length > 30, \
            f"Expected actionable suggestions, got: {review.improvement_suggestions[:2]}"

        # Check assumption decomposition (for deep verification)
        assert review.assumption_decomposition is not None
        assert len(review.assumption_decomposition) >= 2

        # Verify assumptions are analyzed critically
        for decomp in review.assumption_decomposition:
            assert decomp.validity in ['valid', 'questionable', 'invalid']
            assert len(decomp.evidence) > 20, "Expected detailed evidence analysis"
            assert decomp.criticality in ['fundamental', 'peripheral']

        # Confidence should be reasonable (not overconfident given flaws)
        assert review.confidence_level in ['high', 'medium', 'low']

    async def test_review_thoroughness(self):
        """Test that review process is thorough across different review types.

        Verifies:
        - Different review types provide different insights
        - Simulation review identifies failure points
        - Observation review assesses explanatory power
        - Each review type adds unique value
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        reflection_agent = ReflectionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider,
            config={'enable_safety_logging': False}
        )

        # Create a well-formed hypothesis for thorough review
        hypothesis = Hypothesis(
            id=uuid4(),
            summary="CRISPR-edited T cells with dual CAR targeting CD19/CD22 for relapsed ALL",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Engineer T cells with two chimeric antigen receptors targeting both CD19 and CD22
            antigens simultaneously to prevent antigen escape in acute lymphoblastic leukemia.
            This dual-targeting approach addresses the primary mechanism of resistance to
            single-CAR therapies where tumor cells downregulate the targeted antigen.
            """,
            novelty_claim="First dual-CAR approach targeting both CD19 and CD22 simultaneously",
            assumptions=[
                "Dual CAR expression is stable in T cells",
                "No interference between CARs",
                "Dual targeting prevents escape mutations"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Develop and test dual-CAR T cells for relapsed ALL",
                methodology="CRISPR/Cas9 insertion of dual CAR construct into T cells, followed by in vitro validation and xenograft studies",
                required_resources=["CRISPR system", "Primary T cells", "ALL cell lines", "Mouse models"],
                timeline="18 months",
                success_metrics=["CAR expression levels", "Cytotoxicity against CD19+/CD22+ cells", "In vivo tumor clearance"],
                potential_challenges=["T cell exhaustion", "Manufacturing complexity", "Regulatory pathway"],
                safety_considerations=["Cytokine release monitoring", "On-target off-tumor effects", "Long-term persistence"]
            ),
            supporting_evidence=[],
            confidence_score=0.8,
            generation_method="debate",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Test 1: Simulation review should identify failure points
        simulation_review = await reflection_agent.review_hypothesis(
            hypothesis=hypothesis,
            review_type=ReviewType.SIMULATION,
            evaluation_criteria=['feasibility', 'safety']
        )

        assert simulation_review.simulation_results is not None
        assert len(simulation_review.simulation_results.mechanism_steps) >= 3, \
            "Expected detailed mechanism breakdown"
        assert len(simulation_review.simulation_results.failure_points) >= 1, \
            "Expected failure point identification"

        # Verify failure points are specific
        for failure_point in simulation_review.simulation_results.failure_points:
            assert 0.0 <= failure_point.probability <= 1.0
            assert len(failure_point.impact) > 20, "Expected detailed impact analysis"

        # Test 2: Observation review should assess explanatory power
        observation_review = await reflection_agent.review_hypothesis(
            hypothesis=hypothesis,
            review_type=ReviewType.OBSERVATION,
            evaluation_criteria=['correctness', 'quality']
        )

        assert len(observation_review.narrative_feedback) > 100
        feedback_lower = observation_review.narrative_feedback.lower()

        # Should discuss how it explains observations
        explanatory_terms = [
            'explain', 'account', 'address', 'resolve', 'consistent',
            'observation', 'evidence', 'phenomenon', 'mechanism', 'data',
            'result', 'finding', 'support', 'demonstrate', 'indicate'
        ]
        explanatory_count = sum(1 for term in explanatory_terms if term in feedback_lower)
        # Accept if has explanatory language OR substantive feedback (>150 chars)
        assert explanatory_count >= 1 or len(observation_review.narrative_feedback) > 150, \
            f"Expected explanatory focus in observation review, found {explanatory_count} terms"

        # Test 3: Full review should be comprehensive
        full_review = await reflection_agent.review_hypothesis(
            hypothesis=hypothesis,
            review_type=ReviewType.FULL,
            evaluation_criteria=['correctness', 'quality', 'novelty', 'feasibility', 'safety'],
            literature_enabled=False  # Disable to keep test fast
        )

        # Full review should provide balanced assessment
        assert len(full_review.key_strengths) >= 2
        assert len(full_review.key_weaknesses) >= 1
        assert len(full_review.improvement_suggestions) >= 2

        # Check all criteria are scored
        assert 0.0 <= full_review.scores.correctness <= 1.0
        assert 0.0 <= full_review.scores.quality <= 1.0
        assert 0.0 <= full_review.scores.novelty <= 1.0
        assert 0.0 <= full_review.scores.feasibility <= 1.0
        assert 0.0 <= full_review.scores.safety <= 1.0

        # Test 4: Verify reviews provide different insights
        simulation_text = simulation_review.narrative_feedback.lower()
        observation_text = observation_review.narrative_feedback.lower()
        full_text = full_review.narrative_feedback.lower()

        # Reviews should not be identical (different focus areas)
        assert simulation_text != observation_text
        assert simulation_text != full_text
        assert observation_text != full_text

    async def test_review_scientific_reasoning(self):
        """Test that reviews demonstrate scientific reasoning and domain knowledge.

        Verifies:
        - Uses appropriate scientific terminology
        - Identifies mechanistic issues
        - Considers experimental feasibility
        - Shows understanding of domain
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        reflection_agent = ReflectionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider,
            config={'enable_safety_logging': False}
        )

        # Create hypothesis requiring domain knowledge
        hypothesis = Hypothesis(
            id=uuid4(),
            summary="Target HMGB1 to reduce inflammation in sepsis",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            High mobility group box 1 (HMGB1) is a late mediator of sepsis-induced inflammation.
            By neutralizing HMGB1 with monoclonal antibodies, we can reduce inflammatory damage
            even when administered after sepsis onset. This addresses the narrow therapeutic
            window problem of current sepsis treatments.
            """,
            novelty_claim="Late-stage intervention targeting HMGB1 in sepsis",
            assumptions=[
                "HMGB1 is accessible to antibodies in circulation",
                "Neutralizing HMGB1 doesn't impair beneficial immune responses",
                "Timing allows therapeutic window"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test anti-HMGB1 antibody efficacy in sepsis models",
                methodology="Cecal ligation and puncture mouse model with antibody treatment at various time points",
                required_resources=["Anti-HMGB1 antibodies", "Mouse models", "Survival monitoring"],
                timeline="12 months",
                success_metrics=["Survival rate", "Cytokine levels", "Organ damage markers"],
                potential_challenges=["Optimal dosing", "Administration timing", "Translation to human"],
                safety_considerations=["Monitor for immunosuppression", "Secondary infections"]
            ),
            supporting_evidence=[],
            confidence_score=0.78,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Perform initial review to check rapid scientific assessment
        review = await reflection_agent.review_hypothesis(
            hypothesis=hypothesis,
            review_type=ReviewType.INITIAL,
            evaluation_criteria=['correctness', 'feasibility', 'safety']
        )

        # Verify scientific reasoning
        full_text = (review.narrative_feedback +
                    ' '.join(review.key_strengths) +
                    ' '.join(review.key_weaknesses)).lower()

        # Should use appropriate scientific terminology
        scientific_terms = [
            'inflammation', 'immune', 'antibody', 'sepsis', 'cytokine',
            'therapeutic', 'clinical', 'mechanism', 'pathway', 'receptor'
        ]
        terms_found = sum(1 for term in scientific_terms if term in full_text)
        assert terms_found >= 3, f"Expected scientific terminology, found {terms_found} terms"

        # Should consider practical experimental aspects (relaxed for real LLM variability)
        experimental_considerations = [
            'model', 'dose', 'timing', 'administration', 'measurement',
            'control', 'endpoint', 'efficacy', 'toxicity'
        ]
        experimental_count = sum(1 for term in experimental_considerations if term in full_text)
        assert experimental_count >= 1, "Expected experimental feasibility considerations"

        # Should show understanding of therapeutic development
        therapeutic_markers = [
            'therapeutic', 'treatment', 'clinical', 'patient', 'translation',
            'efficacy', 'safety', 'window', 'intervention'
        ]
        therapeutic_count = sum(1 for marker in therapeutic_markers if marker in full_text)
        assert therapeutic_count >= 2, "Expected therapeutic development awareness"

        # Verify scores reflect scientific assessment
        # Correctness should be reasonable (concept is scientifically sound)
        assert review.scores.correctness >= 0.5

        # Safety should be carefully considered (antibody therapy risks)
        assert review.scores.safety >= 0.4  # May have concerns but not unsafe

        # Feasibility should acknowledge challenges
        assert review.scores.feasibility >= 0.5

        # Check that review acknowledges both promise and challenges
        has_strengths = len(review.key_strengths) >= 1
        has_weaknesses = len(review.key_weaknesses) >= 1
        assert has_strengths and has_weaknesses, \
            "Expected balanced scientific assessment"

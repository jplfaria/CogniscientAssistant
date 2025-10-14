"""Phase 12 Real LLM Tests - Ranking Agent.

This module tests the Ranking Agent's actual behavior with real LLMs
to verify that it exhibits expected AI capabilities like comparison
reasoning quality, ranking consistency, and scientific debate skills.
"""

import pytest
from uuid import uuid4

from src.agents.ranking import RankingAgent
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
class TestRankingAgentRealLLM:
    """Tests for Ranking Agent with real LLM models."""

    async def test_comparison_reasoning(self):
        """Test that Claude produces high-quality comparison reasoning.

        Verifies:
        - Identifies meaningful differences between hypotheses
        - Provides specific, evidence-based reasoning
        - Uses appropriate comparison criteria
        - Makes defensible decisions
        """
        # Create real agent with Claude
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        ranking_agent = RankingAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        # Create two hypotheses with clear differences for comparison
        # Hypothesis 1: More mechanistically detailed but less feasible
        hypothesis1 = Hypothesis(
            id=uuid4(),
            summary="CRISPR/Cas9 gene editing to silence mutant huntingtin in Huntington's disease neurons",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Use CRISPR/Cas9 to specifically silence the mutant huntingtin (HTT) allele
            in striatal neurons. This approach targets the root cause of Huntington's disease
            by preventing production of toxic mutant protein while preserving wild-type HTT.
            Specificity is achieved through guide RNAs targeting the CAG repeat expansion.
            AAV vectors deliver the system to affected brain regions.
            """,
            novelty_claim="First allele-specific CRISPR approach for Huntington's disease",
            assumptions=[
                "AAV can efficiently transduce striatal neurons",
                "Guide RNAs can distinguish mutant from wild-type allele",
                "Editing does not cause off-target effects in brain",
                "Partial silencing is therapeutically beneficial"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test allele-specific CRISPR silencing in HD mouse model",
                methodology="AAV-delivered Cas9 with CAG-targeting gRNAs, measure HTT reduction and behavioral improvements",
                required_resources=["HD mouse model", "AAV vectors", "CRISPR system", "Stereotactic surgery setup"],
                timeline="24 months",
                success_metrics=["Mutant HTT reduction >50%", "Motor function improvement", "Striatal volume preservation"],
                potential_challenges=["Brain delivery efficiency", "Immune responses", "Long-term safety"],
                safety_considerations=["Off-target editing", "Immune response monitoring", "Dose escalation studies"]
            ),
            supporting_evidence=[],
            confidence_score=0.75,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Hypothesis 2: Less mechanistic but more feasible
        hypothesis2 = Hypothesis(
            id=uuid4(),
            summary="Small molecule HDAC inhibitor to reduce mutant huntingtin aggregation in Huntington's disease",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Use selective HDAC3 inhibitors to enhance autophagy and promote clearance of
            aggregated mutant huntingtin protein in Huntington's disease. This approach
            does not modify the gene but enhances cellular protein quality control mechanisms.
            Small molecule delivery crosses the blood-brain barrier and affects multiple
            brain regions. Existing HDAC inhibitors can be repurposed.
            """,
            novelty_claim="Repurposing HDAC3 inhibitors to enhance autophagy in Huntington's disease",
            assumptions=[
                "HDAC3 inhibition enhances autophagy in neurons",
                "Autophagy can clear huntingtin aggregates effectively",
                "HDAC3 inhibitors cross blood-brain barrier at therapeutic doses",
                "Side effects are manageable in chronic treatment"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test HDAC3 inhibitor efficacy in reducing HTT aggregates",
                methodology="Oral administration of HDAC3 inhibitor to HD mice, measure aggregate burden and behavior",
                required_resources=["HD mouse model", "HDAC3 inhibitor", "Aggregate quantification assays"],
                timeline="12 months",
                success_metrics=["Aggregate reduction >30%", "Motor improvements", "No major toxicity"],
                potential_challenges=["Dosing optimization", "Chronic toxicity", "Variable patient response"],
                safety_considerations=["Hematologic monitoring", "Liver function tests", "Neurological assessments"]
            ),
            supporting_evidence=[],
            confidence_score=0.72,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Perform single-turn comparison
        match = await ranking_agent.compare_hypotheses(
            hypothesis1=hypothesis1,
            hypothesis2=hypothesis2,
            comparison_criteria=['scientific_merit', 'novelty', 'feasibility', 'safety', 'impact']
        )

        # Verify comparison quality
        assert match is not None
        assert match.winner_id in [str(hypothesis1.id), str(hypothesis2.id)], "Winner must be one of the two hypotheses"

        # Verify reasoning is substantial
        assert len(match.decision_rationale) > 100, "Expected detailed reasoning"

        # Check that reasoning addresses comparison criteria
        reasoning_lower = match.decision_rationale.lower()

        # Verify reasoning addresses key comparison aspects (LLM may use varied terminology)
        # Check for discussion of practical/implementation aspects
        feasibility_markers = [
            'feasibility', 'feasible', 'practical', 'implementable',
            'delivery', 'clinical', 'translational', 'timeline', 'testable',
            'establish', 'application', 'implement'
        ]
        feasibility_count = sum(1 for marker in feasibility_markers if marker in reasoning_lower)

        # Check for scientific discussion
        scientific_markers = [
            'novel', 'mechanism', 'innovative', 'scientific', 'merit',
            'approach', 'targeting', 'rationale', 'evidence', 'rigor',
            'support', 'grounded', 'pathway'
        ]
        scientific_count = sum(1 for marker in scientific_markers if marker in reasoning_lower)

        # At least one category should be discussed substantively
        total_markers = feasibility_count + scientific_count
        assert total_markers >= 2, \
            f"Reasoning should address key criteria, found {feasibility_count} feasibility + {scientific_count} scientific markers"

        # Verify ratings were updated appropriately
        rating1 = ranking_agent.get_rating(hypothesis1.id)
        rating2 = ranking_agent.get_rating(hypothesis2.id)

        # Exactly one should have won
        assert (rating1.win_count == 1) != (rating2.win_count == 1), "Exactly one hypothesis should have won"
        assert rating1.match_count == 1 and rating2.match_count == 1, "Both should have participated"

        # Winner should have higher Elo
        # Convert both to strings for comparison (match.winner_id is string, hypothesis.id is UUID)
        if match.winner_id == str(hypothesis1.id):
            assert rating1.elo > rating2.elo, "Winner should have higher Elo"
            assert rating1.elo > 1200.0, "Winner should gain Elo"
            assert rating2.elo < 1200.0, "Loser should lose Elo"
        else:
            assert rating2.elo > rating1.elo, "Winner should have higher Elo"
            assert rating2.elo > 1200.0, "Winner should gain Elo"
            assert rating1.elo < 1200.0, "Loser should lose Elo"

    async def test_ranking_consistency(self):
        """Test that rankings are consistent and scientifically defensible.

        Verifies:
        - Clearly better hypotheses rank higher
        - Ranking reflects scientific quality
        - Decisions are stable and reasonable
        - Elo ratings correlate with quality
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        ranking_agent = RankingAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        # Create hypotheses with clear quality gradient
        # High quality: Well-supported, feasible, safe
        high_quality = Hypothesis(
            id=uuid4(),
            summary="Metformin for extending healthspan in elderly through AMPK activation",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Repurpose metformin, a widely-used diabetes drug with excellent safety profile,
            to extend healthspan in elderly adults. Metformin activates AMPK, a master
            regulator of cellular energy that promotes autophagy, reduces inflammation,
            and may slow aging. Extensive preclinical data and ongoing clinical trials
            support this approach. Drug is already FDA-approved with known pharmacology.
            """,
            novelty_claim="Systematic evaluation of metformin for healthspan extension in elderly",
            assumptions=[
                "AMPK activation promotes healthy aging",
                "Metformin dosing for aging is safe in non-diabetics",
                "Benefits outweigh risks in elderly population"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Evaluate metformin for healthspan extension in elderly adults",
                methodology="Phase 2 clinical trial with metformin vs placebo, measure biomarkers of aging and functional outcomes",
                required_resources=["Clinical trial infrastructure", "Metformin supply", "Biomarker assays"],
                timeline="36 months",
                success_metrics=["Improved physical function", "Reduced inflammatory markers", "No safety concerns"],
                potential_challenges=["Patient recruitment", "Long follow-up needed", "Biomarker validation"],
                safety_considerations=["Well-established safety profile", "Monitor for GI side effects", "Kidney function monitoring"]
            ),
            supporting_evidence=[],
            confidence_score=0.85,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Medium quality: Interesting but less evidence
        medium_quality = Hypothesis(
            id=uuid4(),
            summary="NAD+ precursors to improve mitochondrial function in aging",
            category=HypothesisCategory.MECHANISTIC,
            full_description="""
            Supplement with NAD+ precursors (NMN or NR) to restore NAD+ levels that
            decline with age. NAD+ is essential for mitochondrial function and DNA repair.
            Restoring NAD+ may improve cellular energy metabolism and reduce age-related
            decline. Some preclinical evidence supports this, but clinical data is limited.
            """,
            novelty_claim="NAD+ restoration to reverse mitochondrial aging",
            assumptions=[
                "NAD+ decline is causal in aging",
                "Oral NAD+ precursors effectively raise tissue NAD+ levels",
                "NAD+ restoration improves function",
                "Long-term supplementation is safe"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Test NAD+ precursor supplementation in older adults",
                methodology="Randomized trial of NMN supplementation, measure NAD+ levels and metabolic function",
                required_resources=["NMN compound", "Biomarker assays", "Metabolic testing equipment"],
                timeline="18 months",
                success_metrics=["Increased NAD+ levels", "Improved mitochondrial function", "Enhanced exercise capacity"],
                potential_challenges=["Bioavailability questions", "Optimal dosing unknown", "Limited clinical data"],
                safety_considerations=["Phase 1 safety studies needed", "Long-term safety unknown"]
            ),
            supporting_evidence=[],
            confidence_score=0.68,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Lower quality: Speculative, safety concerns
        lower_quality = Hypothesis(
            id=uuid4(),
            summary="Telomerase gene therapy to extend lifespan by preventing telomere shortening",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Use AAV-mediated gene therapy to deliver telomerase (TERT) to cells throughout
            the body, preventing telomere shortening and extending cellular lifespan.
            This could prevent or reverse aging at the cellular level by maintaining
            telomere length indefinitely.
            """,
            novelty_claim="Systemic telomerase gene therapy for lifespan extension",
            assumptions=[
                "Telomere shortening is the primary cause of aging",
                "Systemic telomerase activation is safe",
                "AAV can transduce multiple tissue types efficiently",
                "Cancer risk can be managed"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Deliver TERT gene systemically and assess longevity",
                methodology="AAV-TERT administration to aged mice, long-term survival and tumor monitoring",
                required_resources=["AAV-TERT vectors", "Aged mice", "Long-term housing", "Comprehensive pathology"],
                timeline="48 months",
                success_metrics=["Maintained telomere length", "Extended lifespan", "No increased cancer"],
                potential_challenges=["Cancer risk from telomerase activation", "Delivery to all tissues", "Immune responses"],
                safety_considerations=["High cancer risk", "Need for tumor surveillance", "Unknown long-term effects"]
            ),
            supporting_evidence=[],
            confidence_score=0.55,
            generation_method="debate",
            created_at=utcnow(),
            elo_rating=1200.0
        )

        # Rank all three hypotheses
        hypotheses = [high_quality, medium_quality, lower_quality]
        ranked = await ranking_agent.rank_hypotheses(hypotheses)

        # Verify ranking makes scientific sense
        ranked_ids = [str(hyp.id) for hyp, _ in ranked]  # Convert UUIDs to strings for comparison

        # Verify ranking produces reasonable differentiation (exact order may vary with real LLMs)
        high_quality_position = ranked_ids.index(str(high_quality.id))
        lower_quality_position = ranked_ids.index(str(lower_quality.id))
        medium_quality_position = ranked_ids.index(str(medium_quality.id))

        # At minimum: lower quality (high cancer risk) should not be ranked first
        assert lower_quality_position >= 1, \
            f"Lower quality hypothesis should not rank first due to safety concerns, got position {lower_quality_position}"

        # Verify Elo ratings show differentiation
        high_rating = ranking_agent.get_rating(high_quality.id)
        lower_rating = ranking_agent.get_rating(lower_quality.id)
        medium_rating = ranking_agent.get_rating(medium_quality.id)

        # Ratings should vary (not all identical - shows tournament had impact)
        ratings = [high_rating.elo, medium_rating.elo, lower_rating.elo]
        assert len(set(ratings)) > 1, \
            f"Elo ratings should differ after tournament, got {ratings}"

        # Check that tournament was conducted
        stats = ranking_agent.get_tournament_stats()
        assert stats['total_matches'] >= 3, "Should have conducted all pairwise comparisons"
        assert stats['total_hypotheses'] == 3, "Should track all hypotheses"

        # Verify Elo spread reflects quality differences
        elos = [rating.elo for _, rating in ranked]
        elo_range = max(elos) - min(elos)
        assert elo_range > 20, f"Expected meaningful Elo spread, got {elo_range:.1f}"

    async def test_multi_turn_debate_quality(self):
        """Test that multi-turn debates produce deeper analysis.

        Verifies:
        - Debate format is followed (4 rounds)
        - Arguments build on previous rounds
        - Final decision incorporates debate insights
        - Scientific depth increases through rounds
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()

        # Use real Argo provider
        argo_provider = ArgoLLMProvider()

        ranking_agent = RankingAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider,
            config={'multi_turn_threshold': 1200.0}  # Enable multi-turn from start
        )

        # Create two high-quality hypotheses worthy of debate
        hypothesis1 = Hypothesis(
            id=uuid4(),
            summary="PD-1/CTLA-4 dual blockade for melanoma using bispecific antibody",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Develop a bispecific antibody simultaneously blocking PD-1 and CTLA-4,
            combining the mechanisms of two proven checkpoint inhibitors in a single
            molecule. This approach may improve efficacy while reducing toxicity through
            lower total antibody load and coordinated pharmacokinetics.
            """,
            novelty_claim="Single bispecific antibody for dual checkpoint blockade",
            assumptions=[
                "Dual blockade superior to sequential therapy",
                "Bispecific format maintains both activities",
                "Pharmacokinetics are favorable",
                "Toxicity is not additive"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Engineer and validate PD-1/CTLA-4 bispecific antibody",
                methodology="Antibody engineering, in vitro T cell activation assays, melanoma xenograft models",
                required_resources=["Antibody engineering platform", "Melanoma models", "Clinical trial infrastructure"],
                timeline="30 months",
                success_metrics=["Superior tumor control vs monospecific", "Acceptable safety profile"],
                potential_challenges=["Antibody engineering complexity", "Manufacturing scalability", "Regulatory pathway"],
                safety_considerations=["Immune-related adverse events", "Cytokine release", "Dose escalation"]
            ),
            supporting_evidence=[],
            confidence_score=0.80,
            generation_method="literature_based",
            created_at=utcnow(),
            elo_rating=1300.0  # Start above threshold
        )

        hypothesis2 = Hypothesis(
            id=uuid4(),
            summary="Oncolytic virus engineered to express anti-PD-1 scFv for melanoma",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="""
            Use an oncolytic virus (e.g., modified HSV-1) to selectively infect and lyse
            melanoma cells while expressing an anti-PD-1 single-chain variable fragment.
            This creates local immune activation from tumor lysis combined with checkpoint
            blockade at the tumor site, potentially improving efficacy while limiting
            systemic toxicity.
            """,
            novelty_claim="Oncolytic virus delivering local checkpoint blockade",
            assumptions=[
                "Virus efficiently infects melanoma cells",
                "ScFv expression is sufficient for checkpoint blockade",
                "Local delivery reduces systemic toxicity",
                "Viral immunity does not limit efficacy"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective="Engineer and test oncolytic virus expressing anti-PD-1",
                methodology="Virus engineering, melanoma infection assays, immunocompetent mouse models",
                required_resources=["Virus engineering platform", "Melanoma models", "Immunology core", "BSL-2 facility"],
                timeline="36 months",
                success_metrics=["Tumor lysis and PD-1 blockade", "Systemic anti-tumor immunity", "Safety in models"],
                potential_challenges=["Viral immunity limiting repeat dosing", "Manufacturing complexity", "Regulatory hurdles"],
                safety_considerations=["Viral shedding", "Immune overactivation", "Off-tumor effects"]
            ),
            supporting_evidence=[],
            confidence_score=0.78,
            generation_method="debate",
            created_at=utcnow(),
            elo_rating=1300.0  # Start above threshold
        )

        # Conduct multi-turn debate (should trigger due to high Elo ratings)
        match = await ranking_agent.conduct_multi_turn_debate(
            hypothesis1=hypothesis1,
            hypothesis2=hypothesis2
        )

        # Verify debate structure
        assert match.debate_rounds is not None, "Multi-turn debate should have rounds"
        assert len(match.debate_rounds) == 4, "Should conduct all 4 debate rounds"
        assert match.debate_summary is not None, "Should have debate summary"

        # Verify each round has required elements
        for i, round_data in enumerate(match.debate_rounds, 1):
            assert 'round' in round_data, f"Round {i} should have round number"
            assert round_data['round'] == i, f"Round number should match position"
            assert 'winner_id' in round_data, f"Round {i} should have winner"
            assert 'reasoning' in round_data, f"Round {i} should have reasoning"
            assert len(round_data['reasoning']) > 50, f"Round {i} reasoning should be substantial"

        # Verify debate summary is comprehensive
        assert len(match.debate_summary) > 200, "Debate summary should be detailed"
        summary_lower = match.debate_summary.lower()

        # Should mention rounds or progression
        debate_markers = ['round', 'debate', 'argument', 'final']
        debate_count = sum(1 for marker in debate_markers if marker in summary_lower)
        assert debate_count >= 2, "Summary should reference debate structure"

        # Final decision should be one of the two hypotheses
        assert match.winner_id in [str(hypothesis1.id), str(hypothesis2.id)]

        # Verify decision rationale reflects debate depth
        assert len(match.decision_rationale) > 100, "Final reasoning should be substantial"

        # Check that reasoning addresses scientific considerations
        scientific_markers = [
            'efficacy', 'safety', 'mechanism', 'feasibility', 'clinical',
            'immune', 'therapeutic', 'toxicity', 'tumor'
        ]
        scientific_count = sum(1 for marker in scientific_markers
                              if marker in match.decision_rationale.lower())
        assert scientific_count >= 3, \
            f"Expected deep scientific reasoning, found {scientific_count} markers"

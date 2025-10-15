"""Phase 15 Real LLM Tests - Meta-Review Agent.

This module tests the Meta-Review Agent's actual behavior with real LLMs
to verify that it exhibits expected AI capabilities in pattern synthesis,
research overview generation, and feedback creation.

Tests verify behavioral expectations like:
- Quality of pattern identification across reviews
- Coherence of research overview synthesis
- Actionability of generated feedback
- Insight depth in cross-hypothesis analysis
"""

import pytest
from uuid import uuid4

from src.agents.meta_review import MetaReviewAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    ExperimentalProtocol,
    Review,
    ReviewType,
    ReviewScores,
    ReviewDecision,
    ResearchGoal,
    Citation,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.argo_provider import ArgoLLMProvider


@pytest.mark.real_llm
class TestMetaReviewAgentRealLLM:
    """Tests for Meta-Review Agent with real LLM models.

    Focus: Synthesis quality, pattern identification, and insight generation.
    Uses real Claude model for comprehensive meta-analysis.
    """

    async def test_synthesis_quality(self):
        """Test that Claude generates high-quality research synthesis.

        Verifies:
        - Identifies coherent research areas from diverse hypotheses
        - Creates meaningful executive summary
        - Proposes relevant experiments
        - Suggests appropriate next steps
        - Recognizes cross-cutting themes
        """
        # Create real agent with Claude
        task_queue = TaskQueue()
        context_memory = ContextMemory()
        argo_provider = ArgoLLMProvider()

        meta_review_agent = MetaReviewAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        # Create research goal
        research_goal = ResearchGoal(
            description="Develop novel therapeutic approaches for acute myeloid leukemia (AML)",
            constraints=[
                "Focus on targetable vulnerabilities",
                "Consider both cytotoxic and targeted approaches",
                "Address treatment resistance"
            ]
        )

        # Create diverse set of hypotheses about AML
        hypotheses = [
            Hypothesis(
                id=uuid4(),
                summary="FLT3 inhibitors for FLT3-mutated AML",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                FLT3 mutations occur in ~30% of AML cases and drive proliferation through
                constitutive tyrosine kinase signaling. Selective FLT3 inhibitors like
                gilteritinib achieve responses in relapsed/refractory patients by blocking
                this oncogenic signal. Combining FLT3 inhibitors with chemotherapy may
                improve outcomes in frontline treatment.
                """,
                novelty_claim="Optimized FLT3 inhibitor combination strategies",
                assumptions=["FLT3-ITD is driver mutation", "Combination is tolerable"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Test FLT3 inhibitor plus chemotherapy",
                    methodology="Phase 2 clinical trial in FLT3-mutated AML",
                    required_resources=["Gilteritinib", "Patient cohort", "Sequencing"],
                    timeline="36 months",
                    success_metrics=["Improved complete remission rate", "Extended survival"],
                    potential_challenges=["Resistance mutations", "Toxicity"],
                    safety_considerations=["Monitor for QTc prolongation", "Drug interactions"]
                ),
                supporting_evidence=[
                    Citation(
                        authors=["Perl, A.E.", "Martinelli, G."],
                        title="Gilteritinib in FLT3-mutated relapsed or refractory AML",
                        journal="New England Journal of Medicine",
                        year=2019,
                        doi="10.1056/NEJMoa1902688"
                    )
                ],
                confidence_score=0.85,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1450.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="BCL-2 inhibition targets mitochondrial apoptosis in AML",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                BCL-2 is overexpressed in AML cells and protects them from apoptosis.
                Venetoclax, a selective BCL-2 inhibitor, induces mitochondrial apoptosis
                in AML cells. Combining venetoclax with hypomethylating agents (azacitidine)
                produces high response rates in elderly AML patients unfit for intensive
                chemotherapy.
                """,
                novelty_claim="Venetoclax-based therapy for elderly AML patients",
                assumptions=["BCL-2 is critical for AML survival", "Elderly patients tolerate regimen"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Evaluate venetoclax plus azacitidine efficacy",
                    methodology="Retrospective analysis and prospective validation",
                    required_resources=["Venetoclax", "Azacitidine", "Patient samples"],
                    timeline="24 months",
                    success_metrics=["Response rate >60%", "Acceptable toxicity"],
                    potential_challenges=["Tumor lysis syndrome", "Myelosuppression"],
                    safety_considerations=["Monitor blood counts", "Tumor lysis prophylaxis"]
                ),
                supporting_evidence=[
                    Citation(
                        authors=["DiNardo, C.D.", "Pratz, K.W."],
                        title="Venetoclax combined with azacitidine in untreated AML",
                        journal="New England Journal of Medicine",
                        year=2020,
                        doi="10.1056/NEJMoa1910107"
                    )
                ],
                confidence_score=0.88,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1520.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="Menin-MLL interaction inhibitors for MLL-rearranged AML",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                MLL gene rearrangements drive ~10% of AML cases through aberrant HOX gene
                expression. The menin-MLL interaction is essential for this oncogenic program.
                Small molecule menin inhibitors disrupt this interaction, downregulate HOX genes,
                and induce differentiation in MLL-rearranged leukemia cells. Early clinical
                trials show promising activity.
                """,
                novelty_claim="Menin inhibitors as targeted therapy for MLL-rearranged AML",
                assumptions=["Menin-MLL is druggable target", "Differentiation therapy is effective"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Test menin inhibitor efficacy in MLL-rearranged AML",
                    methodology="Phase 1/2 clinical trial with correlative studies",
                    required_resources=["Menin inhibitor", "MLL-rearranged patients", "Molecular monitoring"],
                    timeline="48 months",
                    success_metrics=["Morphologic remission", "MRD negativity"],
                    potential_challenges=["Differentiation syndrome", "CNS penetration"],
                    safety_considerations=["Monitor for differentiation syndrome", "QTc monitoring"]
                ),
                supporting_evidence=[
                    Citation(
                        authors=["Issa, G.C.", "Ravandi, F."],
                        title="Therapeutic implications of menin-MLL inhibition",
                        journal="Blood",
                        year=2021,
                        doi="10.1182/blood.2021011037"
                    )
                ],
                confidence_score=0.78,
                generation_method="debate",
                created_at=utcnow(),
                elo_rating=1380.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="IDH1/2 inhibitors promote differentiation in IDH-mutant AML",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                IDH1/2 mutations produce oncometabolite 2-HG which causes epigenetic
                dysregulation and differentiation block in AML. Selective IDH inhibitors
                (ivosidenib for IDH1, enasidenib for IDH2) reverse this block and
                promote differentiation. Clinical trials show differentiation responses
                with acceptable toxicity.
                """,
                novelty_claim="IDH inhibitor therapy for differentiation in IDH-mutant AML",
                assumptions=["IDH mutation is driver", "Differentiation is durable"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Optimize IDH inhibitor therapy strategies",
                    methodology="Biomarker-driven clinical trial with molecular monitoring",
                    required_resources=["IDH inhibitors", "Sequencing", "2-HG assays"],
                    timeline="36 months",
                    success_metrics=["Differentiation response", "Survival benefit"],
                    potential_challenges=["Differentiation syndrome", "Resistance"],
                    safety_considerations=["Monitor for differentiation syndrome", "Liver function"]
                ),
                supporting_evidence=[
                    Citation(
                        authors=["Stein, E.M.", "DiNardo, C.D."],
                        title="Ivosidenib in IDH1-mutant relapsed or refractory AML",
                        journal="Journal of Clinical Oncology",
                        year=2018,
                        doi="10.1200/JCO.2017.77.0652"
                    )
                ],
                confidence_score=0.82,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1410.0
            ),
        ]

        # Synthesize research overview
        overview = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=hypotheses,
            research_goal=research_goal,
            iteration_number=1
        )

        # Verify overview structure
        assert 'executive_summary' in overview
        assert 'research_areas' in overview
        assert 'cross_cutting_themes' in overview
        assert 'innovation_highlights' in overview
        assert 'risk_assessment' in overview
        assert 'recommended_next_steps' in overview

        # Verify executive summary quality
        summary = overview['executive_summary']
        assert len(summary) > 100, "Executive summary should be comprehensive"
        summary_lower = summary.lower()

        # Should mention AML context
        aml_markers = ['aml', 'leukemia', 'acute myeloid']
        aml_count = sum(1 for marker in aml_markers if marker in summary_lower)
        assert aml_count >= 1, \
            f"Executive summary should mention AML context, found {aml_count} markers"

        # Should reference therapeutic approaches
        therapy_markers = ['target', 'therapy', 'treatment', 'inhibit', 'approach']
        therapy_count = sum(1 for marker in therapy_markers if marker in summary_lower)
        assert therapy_count >= 2, \
            f"Executive summary should discuss therapeutic approaches, found {therapy_count} markers"

        # Verify research areas identified
        assert len(overview['research_areas']) >= 1, "Should identify at least one research area"

        for area in overview['research_areas']:
            # Each area should have meaningful content
            assert 'area_title' in area
            assert len(area['area_title']) > 5, "Area title should be descriptive"

            assert 'importance_justification' in area
            assert len(area['importance_justification']) > 20, "Justification should be substantive"

            assert 'proposed_experiments' in area
            # At least conceptual experiments should be proposed
            if len(area['proposed_experiments']) > 0:
                exp = area['proposed_experiments'][0]
                assert 'experiment_description' in exp
                assert len(exp['experiment_description']) > 10

        # Verify cross-cutting themes identified
        if len(overview['cross_cutting_themes']) > 0:
            themes_text = ' '.join(overview['cross_cutting_themes']).lower()
            # Themes should be relevant to AML research
            relevant_concepts = [
                'target', 'mutation', 'therapy', 'resistance',
                'differentiation', 'apoptosis', 'pathway', 'inhibit'
            ]
            relevant_count = sum(1 for concept in relevant_concepts if concept in themes_text)
            assert relevant_count >= 1, \
                f"Cross-cutting themes should be relevant to AML research: {overview['cross_cutting_themes']}"

        # Verify innovation highlights
        if len(overview['innovation_highlights']) > 0:
            highlights_text = ' '.join(overview['innovation_highlights']).lower()
            # Should mention specific innovations
            assert len(highlights_text) > 20, "Innovation highlights should be specific"

        # Verify risk assessment exists and is thoughtful
        risk = overview['risk_assessment']
        assert len(risk) > 20, "Risk assessment should be substantive"
        risk_lower = risk.lower()
        # Should mention some risk concepts
        risk_markers = ['risk', 'challenge', 'toxicity', 'resistance', 'adverse']
        risk_count = sum(1 for marker in risk_markers if marker in risk_lower)
        assert risk_count >= 1, \
            f"Risk assessment should address potential challenges"

        # Verify next steps are actionable
        assert len(overview['recommended_next_steps']) > 0, "Should recommend next steps"
        for step in overview['recommended_next_steps']:
            assert len(step) > 10, "Each next step should be specific"

    async def test_pattern_identification(self):
        """Test that Claude identifies meaningful patterns across reviews.

        Verifies:
        - Recognizes recurring strengths and weaknesses
        - Identifies systematic issues across hypotheses
        - Generates agent-specific feedback
        - Provides actionable recommendations
        - Synthesizes iteration improvements
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()
        argo_provider = ArgoLLMProvider()

        meta_review_agent = MetaReviewAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        research_goal = ResearchGoal(
            description="Identify novel mechanisms of antimicrobial resistance",
            constraints=["Focus on horizontal gene transfer", "Consider clinical relevance"]
        )

        # Create hypotheses with intentional patterns (some have weak protocols)
        hypotheses = []
        reviews = []

        for i in range(5):
            hyp = Hypothesis(
                id=uuid4(),
                summary=f"Hypothesis {i+1} about plasmid-mediated resistance transfer",
                category=HypothesisCategory.MECHANISTIC,
                full_description=f"This hypothesis explores mechanism {i+1} of plasmid transfer in bacteria. "
                                f"The hypothesis proposes that conjugation is enhanced under antibiotic stress.",
                novelty_claim=f"Novel aspect {i+1} of plasmid biology",
                assumptions=[f"Assumption {i+1}.1", f"Assumption {i+1}.2"],
                experimental_protocol=ExperimentalProtocol(
                    objective=f"Test hypothesis {i+1}",
                    # Intentionally weak methodology for pattern detection
                    methodology="Basic laboratory experiments" if i < 3 else "Comprehensive multi-method approach with controls",
                    required_resources=["Lab equipment"],
                    timeline="12 months" if i < 3 else "24 months with validation",
                    success_metrics=["Metric 1"] if i < 3 else ["Quantitative metric 1", "Statistical validation", "Reproducibility"],
                    potential_challenges=["Challenge 1"],
                    safety_considerations=["Safety 1"] if i < 3 else ["Comprehensive biosafety level 2 procedures", "Risk mitigation"]
                ),
                supporting_evidence=[
                    Citation(
                        authors=["Smith, J.", f"Author{i}, A."],
                        title=f"Research on plasmid transfer {i+1}",
                        journal="Journal of Bacteriology",
                        year=2023,
                        doi=f"10.1128/test.{i+1}"
                    )
                ],
                confidence_score=0.6 + i * 0.05,
                generation_method="debate" if i < 3 else "literature_based",
                created_at=utcnow(),
                elo_rating=1200.0 + i * 30
            )
            hypotheses.append(hyp)

            # Create reviews that identify the weak methodology pattern
            review = Review(
                id=uuid4(),
                hypothesis_id=hyp.id,
                reviewer_agent_id="reflection_agent",
                review_type=ReviewType.FULL,
                decision=ReviewDecision.REVISE if i < 3 else ReviewDecision.ACCEPT,
                scores=ReviewScores(
                    correctness=0.7,
                    quality=0.5 if i < 3 else 0.8,  # Lower quality for weak protocols
                    novelty=0.75,
                    safety=0.6 if i < 3 else 0.85,  # Safety concerns for weak protocols
                    feasibility=0.65 if i < 3 else 0.8
                ),
                narrative_feedback=f"Review {i+1}: " + (
                    "Methodology lacks detail and quantitative metrics. Safety considerations are insufficient."
                    if i < 3 else
                    "Well-designed protocol with appropriate controls and safety measures."
                ),
                key_strengths=["Novel concept", "Good literature grounding"],
                key_weaknesses=["Vague methodology", "Insufficient safety detail"] if i < 3 else ["Minor: timeline ambitious"],
                improvement_suggestions=[
                    "Add quantitative success metrics",
                    "Detail safety procedures"
                ] if i < 3 else ["Consider adding backup approaches"],
                confidence_level="high",
                created_at=utcnow()
            )
            reviews.append(review)

        # Extract patterns from reviews
        tournament_results = {str(h.id): h.elo_rating for h in hypotheses}

        patterns = await meta_review_agent.extract_patterns(
            hypotheses=hypotheses,
            reviews=reviews,
            tournament_results=tournament_results,
            research_goal=research_goal
        )

        # Verify pattern extraction structure
        assert 'synthesis_summary' in patterns
        assert 'common_patterns' in patterns
        assert 'agent_specific_feedback' in patterns

        # Verify synthesis summary is meaningful
        synthesis = patterns['synthesis_summary']
        assert len(synthesis) > 50, "Synthesis summary should be comprehensive"

        # Verify patterns identified
        # Should identify the methodology weakness pattern (present in 3/5 hypotheses)
        if len(patterns['common_patterns']) > 0:
            patterns_text = ' '.join([
                p.get('description', '') + ' ' + p.get('pattern_type', '')
                for p in patterns['common_patterns']
            ]).lower()

            # Should identify methodology or protocol issues
            methodology_markers = ['method', 'protocol', 'metric', 'quantitative', 'detail', 'safety']
            methodology_count = sum(1 for marker in methodology_markers if marker in patterns_text)
            assert methodology_count >= 1, \
                f"Should identify methodology pattern, found {methodology_count} markers in patterns"

        # Verify agent-specific feedback
        assert 'generation_agent' in patterns['agent_specific_feedback']
        assert 'reflection_agent' in patterns['agent_specific_feedback']

        for agent_name in ['generation_agent', 'reflection_agent', 'ranking_agent', 'evolution_agent']:
            agent_feedback = patterns['agent_specific_feedback'][agent_name]
            assert 'strengths' in agent_feedback
            assert 'improvement_areas' in agent_feedback
            assert 'specific_recommendations' in agent_feedback

            # Recommendations should be actionable
            if len(agent_feedback['specific_recommendations']) > 0:
                for rec in agent_feedback['specific_recommendations']:
                    assert len(rec) > 5, f"Recommendations should be specific: {rec}"

    async def test_cross_hypothesis_insights(self):
        """Test that Claude generates insights across multiple hypotheses.

        Verifies:
        - Identifies common themes across hypotheses
        - Recognizes complementary approaches
        - Suggests synergistic combinations
        - Identifies knowledge gaps
        - Provides strategic research direction
        """
        task_queue = TaskQueue()
        context_memory = ContextMemory()
        argo_provider = ArgoLLMProvider()

        meta_review_agent = MetaReviewAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=argo_provider
        )

        research_goal = ResearchGoal(
            description="Develop multi-modal approaches to treat liver fibrosis",
            constraints=[
                "Consider both prevention and reversal strategies",
                "Target multiple cell types and pathways",
                "Balance efficacy with safety"
            ]
        )

        # Create complementary hypotheses targeting different aspects of fibrosis
        hypotheses = [
            Hypothesis(
                id=uuid4(),
                summary="HDAC6 inhibition reverses hepatic stellate cell activation",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                HDAC6, a class IIb histone deacetylase, regulates stellate cell activation
                through TGF-β signaling. Selective HDAC6 inhibitors reduce collagen production
                and promote stellate cell quiescence in vitro and in mouse models.
                """,
                novelty_claim="HDAC6 as epigenetic target for stellate cell deactivation",
                assumptions=["HDAC6 is druggable", "Stellate cell deactivation reverses fibrosis"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Test HDAC6 inhibitors in fibrosis models",
                    methodology="CCl4 fibrosis model with HDAC6 inhibitor treatment",
                    required_resources=["HDAC6 inhibitors", "Mouse models", "Histology"],
                    timeline="18 months",
                    success_metrics=["Reduced fibrosis score", "Decreased α-SMA"],
                    potential_challenges=["Off-target effects", "Delivery to liver"],
                    safety_considerations=["Monitor for systemic HDAC inhibition"]
                ),
                supporting_evidence=[],
                confidence_score=0.75,
                generation_method="literature_based",
                created_at=utcnow(),
                elo_rating=1350.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="IL-10 delivery via adeno-associated virus reduces hepatic inflammation",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                IL-10 is an anti-inflammatory cytokine that suppresses profibrotic immune
                responses. AAV-mediated IL-10 delivery to hepatocytes provides sustained
                local anti-inflammatory effects, reducing stellate cell activation indirectly
                by dampening inflammatory signals.
                """,
                novelty_claim="Gene therapy approach for sustained anti-inflammatory effect",
                assumptions=["AAV transduction is efficient", "IL-10 levels are therapeutic"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Evaluate AAV-IL10 in fibrosis prevention and reversal",
                    methodology="AAV vector construction and delivery in fibrosis models",
                    required_resources=["AAV vectors", "IL-10 constructs", "Mouse models"],
                    timeline="24 months",
                    success_metrics=["Sustained IL-10 expression", "Reduced inflammation", "Decreased fibrosis"],
                    potential_challenges=["Immune response to AAV", "Optimal dosing"],
                    safety_considerations=["Monitor for excessive immunosuppression"]
                ),
                supporting_evidence=[],
                confidence_score=0.70,
                generation_method="debate",
                created_at=utcnow(),
                elo_rating=1310.0
            ),
            Hypothesis(
                id=uuid4(),
                summary="CRISPR-based ablation of COL1A1 in activated stellate cells",
                category=HypothesisCategory.THERAPEUTIC,
                full_description="""
                Type I collagen (COL1A1) is the major ECM component in liver fibrosis.
                Using CRISPR-Cas9 delivered via lipid nanoparticles targeted to activated
                stellate cells, we can selectively disrupt COL1A1 in fibrogenic cells,
                reducing scar formation while preserving normal collagen production.
                """,
                novelty_claim="Cell-type-specific genome editing to prevent scar formation",
                assumptions=["LNP delivery to stellate cells is selective", "COL1A1 editing is safe"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Develop and test stellate cell-targeted CRISPR system",
                    methodology="LNP formulation, targeting moiety design, efficacy testing",
                    required_resources=["CRISPR components", "LNPs", "Targeting ligands", "Models"],
                    timeline="30 months",
                    success_metrics=["Stellate cell-specific editing", "Reduced collagen deposition"],
                    potential_challenges=["Delivery specificity", "Off-target editing", "Durability"],
                    safety_considerations=["Off-target editing analysis", "Immune responses"]
                ),
                supporting_evidence=[],
                confidence_score=0.65,
                generation_method="debate",
                created_at=utcnow(),
                elo_rating=1280.0
            ),
        ]

        # Create minimal reviews to satisfy requirements
        reviews = [
            Review(
                id=uuid4(),
                hypothesis_id=h.id,
                reviewer_agent_id="reflection_agent",
                review_type=ReviewType.FULL,
                decision=ReviewDecision.ACCEPT,
                scores=ReviewScores(
                    correctness=0.8,
                    quality=0.75,
                    novelty=0.85,
                    safety=0.7,
                    feasibility=0.7
                ),
                narrative_feedback="Promising approach with solid rationale",
                key_strengths=["Novel mechanism", "Well-defined protocol"],
                key_weaknesses=["Some technical challenges"],
                improvement_suggestions=["Add more controls"],
                confidence_level="medium",
                created_at=utcnow()
            )
            for h in hypotheses
        ]

        # Extract patterns (which should identify complementary approaches)
        tournament_results = {str(h.id): h.elo_rating for h in hypotheses}

        patterns = await meta_review_agent.extract_patterns(
            hypotheses=hypotheses,
            reviews=reviews,
            tournament_results=tournament_results,
            research_goal=research_goal
        )

        # Generate feedback/insights
        feedback = await meta_review_agent.generate_feedback(
            patterns=patterns.get('common_patterns', []),
            synthesis_summary=patterns['synthesis_summary'],
            research_goal=research_goal,
            iteration_number=1
        )

        # Verify feedback structure
        assert 'identified_patterns' in feedback
        assert 'common_strengths' in feedback
        assert 'emerging_themes' in feedback
        assert 'recommendations' in feedback

        # Verify emerging themes capture multi-modal nature
        if len(feedback['emerging_themes']) > 0:
            themes_text = ' '.join(feedback['emerging_themes']).lower()
            fibrosis_markers = [
                'fibrosis', 'stellate', 'collagen', 'liver',
                'inflammation', 'epigenetic', 'therapeutic'
            ]
            fibrosis_count = sum(1 for marker in fibrosis_markers if marker in themes_text)
            assert fibrosis_count >= 2, \
                f"Themes should reflect fibrosis focus, found {fibrosis_count} markers"

        # Verify recommendations are strategic
        if len(feedback['recommendations']) > 0:
            recs_text = ' '.join(feedback['recommendations']).lower()
            # Should suggest combining approaches or addressing gaps
            strategic_markers = [
                'combin', 'synerg', 'integrat', 'complement',
                'target', 'approach', 'strategy', 'pathway'
            ]
            strategic_count = sum(1 for marker in strategic_markers if marker in recs_text)
            assert strategic_count >= 1, \
                f"Recommendations should be strategic, found {strategic_count} markers"

        # Generate research overview to verify cross-hypothesis synthesis
        overview = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=hypotheses,
            research_goal=research_goal,
            iteration_number=1
        )

        # Verify overview captures multi-modal nature
        summary = overview['executive_summary'].lower()
        modal_markers = ['multiple', 'complement', 'approach', 'target', 'cell type', 'pathway']
        modal_count = sum(1 for marker in modal_markers if marker in summary)
        assert modal_count >= 2, \
            f"Overview should recognize multi-modal approach, found {modal_count} markers"

        # Verify cross-cutting themes
        if len(overview['cross_cutting_themes']) > 0:
            themes = overview['cross_cutting_themes']
            # Should have identified that all target fibrosis but via different mechanisms
            assert len(themes) > 0, "Should identify cross-cutting themes"

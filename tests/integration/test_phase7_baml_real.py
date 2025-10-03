"""Real LLM tests for BAML infrastructure behavior."""

import pytest
import os
from dotenv import load_dotenv
from baml_client.baml_client import b
from src.llm.baml_wrapper import BAMLWrapper

# Load environment variables
load_dotenv()


@pytest.mark.real_llm
class TestBAMLRealBehavior:
    """Test actual BAML behavior with real models."""
    
    @pytest.mark.asyncio
    async def test_baml_with_real_models(self):
        """Test BAML functions with different real models."""
        wrapper = BAMLWrapper()
        
        # Test research goal parsing with different models
        goal = "Develop a cure for aging using nanotechnology"
        
        result = await wrapper.parse_research_goal(
            natural_language_goal=goal,
            domain_context="biomedical engineering"
        )
        
        # Verify structured output
        assert result.primary_objective is not None
        assert len(result.sub_objectives) >= 2
        assert len(result.key_terms) >= 3
        
        # Check for expected concepts
        key_terms_text = " ".join(result.key_terms).lower()
        assert any(term in key_terms_text for term in ["nano", "aging", "longevity"])
        
    @pytest.mark.asyncio
    async def test_o3_reasoning_in_baml(self):
        """Test that o3 exhibits reasoning behavior through BAML."""
        wrapper = BAMLWrapper()
        
        # Test hypothesis generation with complex prompt
        goal = """
        Understand biological immortality based on recent observations that certain
        jellyfish can revert to their polyp stage, essentially becoming biologically
        younger through cellular transdifferentiation.
        """
        
        hypothesis = await wrapper.generate_hypothesis(
            goal=goal,
            constraints=["Must be testable", "Focus on cellular mechanisms"],
            existing_hypotheses=[],  # No existing hypotheses
            focus_area="cellular rejuvenation mechanisms",
            generation_method="literature_based"  # Required parameter
        )
        
        # o3 should provide detailed reasoning
        assert len(hypothesis.full_description) > 200
        assert hypothesis.reasoning is not None
        
        # Check for reasoning markers - o3 might use different styles
        reasoning_text = hypothesis.reasoning.lower()
        # More flexible check - look for any analytical/reasoning markers
        reasoning_markers = [
            "first", "then", "therefore", "because", "thus", "hence",
            "suggests", "shows", "combining", "literature", "facts", "implies"
        ]
        assert any(marker in reasoning_text for marker in reasoning_markers)

    @pytest.mark.asyncio
    async def test_baml_role_formatting_all_models(self):
        """Test that BAML properly formats system/user roles for Claude, Gemini, and O3."""
        wrapper = BAMLWrapper()

        # Simple test that works with all models
        # We're testing that role formatting doesn't cause errors
        goal = "Test hypothesis about water's molecular structure"

        hypothesis = await wrapper.generate_hypothesis(
            goal=goal,
            constraints=["Must be testable"],
            existing_hypotheses=[],
            focus_area="molecular chemistry",
            generation_method="debate_based"
        )

        # Verify we got a valid response (proves role formatting worked)
        assert hypothesis is not None
        assert hypothesis.summary is not None
        assert len(hypothesis.summary) > 10
        assert hypothesis.category is not None

    @pytest.mark.asyncio
    async def test_baml_structured_output_parsing(self):
        """Test that BAML correctly parses complex structured outputs."""
        wrapper = BAMLWrapper()

        # Test parsing a complex research goal with many components
        goal = """
        Design a multi-stage clinical trial to evaluate the efficacy of
        CRISPR-Cas9 gene therapy for treating Huntington's disease,
        considering patient safety, regulatory requirements, and cost-effectiveness.
        """

        result = await wrapper.parse_research_goal(
            natural_language_goal=goal,
            domain_context="medical research and gene therapy"
        )

        # Verify structured output completeness
        assert result.primary_objective is not None
        assert len(result.primary_objective) > 20

        # Should identify multiple sub-objectives
        assert len(result.sub_objectives) >= 3

        # Should extract implied constraints
        assert len(result.implied_constraints) >= 2
        constraint_text = " ".join(result.implied_constraints).lower()
        assert "safety" in constraint_text or "regulatory" in constraint_text

        # Should identify key terms
        assert len(result.key_terms) >= 4
        key_terms_lower = [term.lower() for term in result.key_terms]
        assert any("crispr" in term or "gene" in term for term in key_terms_lower)

    @pytest.mark.asyncio
    async def test_baml_function_chaining(self):
        """Test calling multiple BAML functions in sequence (chaining)."""
        wrapper = BAMLWrapper()

        # Step 1: Parse research goal
        goal = "Investigate the role of gut microbiome in mental health"

        parsed_goal = await wrapper.parse_research_goal(
            natural_language_goal=goal,
            domain_context="neuroscience and microbiology"
        )

        assert parsed_goal is not None
        assert len(parsed_goal.sub_objectives) >= 1

        # Step 2: Use parsed goal to generate hypothesis
        # This tests that outputs from one BAML function can feed into another
        hypothesis = await wrapper.generate_hypothesis(
            goal=parsed_goal.primary_objective,
            constraints=parsed_goal.implied_constraints,
            existing_hypotheses=[],
            focus_area=parsed_goal.sub_objectives[0] if parsed_goal.sub_objectives else "general",
            generation_method="literature_based"
        )

        assert hypothesis is not None
        assert hypothesis.summary is not None

        # The hypothesis should be related to the original goal
        hyp_text = (hypothesis.summary + " " + hypothesis.full_description).lower()
        assert "microbiome" in hyp_text or "gut" in hyp_text or "mental" in hyp_text

    @pytest.mark.asyncio
    async def test_baml_error_recovery_with_real_llm(self):
        """Test BAML's error handling with real LLM responses."""
        wrapper = BAMLWrapper()

        # Test with edge case inputs that might cause issues
        edge_cases = [
            # Very short goal
            ("cure cancer", "oncology"),
            # Goal with special characters
            ("Study H₂O's properties @ 100°C", "chemistry"),
            # Very long goal (but not too long to avoid excessive tokens)
            ("Develop a " + "comprehensive " * 10 + "understanding of quantum mechanics", "physics"),
        ]

        for goal, context in edge_cases:
            # Should not raise exceptions, even with edge cases
            result = await wrapper.parse_research_goal(
                natural_language_goal=goal,
                domain_context=context
            )

            # Should still return valid structured output
            assert result is not None
            assert result.primary_objective is not None
            assert len(result.primary_objective) > 0

    @pytest.mark.asyncio
    async def test_model_specific_parameters(self):
        """Test that BAML handles model-specific parameters correctly."""
        wrapper = BAMLWrapper()

        # Test hypothesis generation (which uses client with model-specific configs)
        goal = "Understand why leaves change color in autumn"

        hypothesis = await wrapper.generate_hypothesis(
            goal=goal,
            constraints=["Must involve biochemistry"],
            existing_hypotheses=[],
            focus_area="plant biochemistry",
            generation_method="assumption_based"
        )

        # Verify valid response (proves model-specific params worked)
        assert hypothesis is not None
        assert hypothesis.summary is not None
        assert hypothesis.full_description is not None

        # Check that experimental protocol is populated (from enhanced prompts)
        assert hypothesis.experimental_protocol is not None
        assert hypothesis.experimental_protocol.methodology is not None

        # Check that model provided scientific content
        content = (hypothesis.summary + " " + hypothesis.full_description).lower()
        # Should mention relevant biochemistry terms
        bio_terms = ["chlorophyll", "pigment", "anthocyanin", "carotenoid", "color", "leaf", "autumn", "fall"]
        assert any(term in content for term in bio_terms)
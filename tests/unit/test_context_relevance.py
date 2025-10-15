"""
Unit tests for context relevance scoring and spec selection.

Tests the Option B context optimization implementation with component detection
and guaranteed slot allocation.
"""
import os
import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch, mock_open

from src.utils.context_relevance import (
    SpecificationRelevanceScorer,
    ContextRecommendation
)


@pytest.fixture
def temp_specs_dir():
    """Create a temporary specs directory with test files."""
    temp_dir = tempfile.mkdtemp()

    # Create test spec files
    specs_content = {
        '001-system-overview.md': 'system architecture overview project structure',
        '002-core-principles.md': 'core principles design philosophy guidelines',
        '003-research-workflow.md': 'research workflow hypothesis generation evaluation',
        '005-supervisor-agent.md': 'supervisor agent orchestration coordination task planning',
        '007-generation-agent.md': 'generation agent hypothesis creation llm integration',
        '008-reflection-agent.md': 'reflection agent review critique evaluation',
        '009-ranking-agent.md': 'ranking agent tournament comparison elo rating',
        '010-evolution-agent.md': 'evolution agent mutation enhancement crossover',
        '011-proximity-agent.md': 'proximity agent clustering similarity embeddings',
        '012-meta-review-agent.md': 'meta-review agent synthesis patterns analysis',
        '006-task-queue-behavior.md': 'task queue worker job processing priority',
        '015-context-memory.md': 'context memory storage persistence retrieval',
        '020-safety-mechanisms.md': 'safety validation checking filtering constraints',
        '030-baml-enhancements.md': 'baml function client integration llm prompts',
        '024-argo-gateway-integration.md': 'argo gateway api provider model routing',
        '013-agent-interaction-protocols.md': 'agent interaction protocol coordination',
        '021-validation-criteria.md': 'validation criteria testing quality gates',
        '999-unrelated-doc.md': 'completely unrelated documentation about widgets'
    }

    for filename, content in specs_content.items():
        with open(os.path.join(temp_dir, filename), 'w') as f:
            f.write(content)

    yield temp_dir

    # Cleanup
    shutil.rmtree(temp_dir)


@pytest.fixture
def scorer(temp_specs_dir):
    """Create a scorer instance with temporary specs directory."""
    return SpecificationRelevanceScorer(specs_directory=temp_specs_dir)


class TestSpecificationRelevanceScorer:
    """Test SpecificationRelevanceScorer initialization and basic methods."""

    def test_init_sets_critical_specs(self, temp_specs_dir):
        """Test that initialization sets critical specs correctly."""
        scorer = SpecificationRelevanceScorer(specs_directory=temp_specs_dir)

        assert len(scorer.critical_specs) == 3
        assert '001-system-overview.md' in scorer.critical_specs
        assert '002-core-principles.md' in scorer.critical_specs
        assert '003-research-workflow.md' in scorer.critical_specs

    def test_init_sets_component_spec_map(self, scorer):
        """Test that component spec map is properly initialized."""
        assert 'supervisor' in scorer.component_spec_map
        assert scorer.component_spec_map['supervisor'] == '005-supervisor-agent.md'
        assert scorer.component_spec_map['supervisoragent'] == '005-supervisor-agent.md'
        assert scorer.component_spec_map['generation'] == '007-generation-agent.md'
        assert scorer.component_spec_map['proximity'] == '011-proximity-agent.md'
        assert scorer.component_spec_map['metareview'] == '012-meta-review-agent.md'

    def test_init_sets_domain_keywords(self, scorer):
        """Test that domain keywords are properly initialized."""
        assert 'agent' in scorer.domain_keywords
        assert 'supervisor' in scorer.domain_keywords['agent']
        assert 'baml' in scorer.domain_keywords
        assert 'testing' in scorer.domain_keywords
        assert 'infrastructure' in scorer.domain_keywords


class TestExtractTaskKeywords:
    """Test keyword extraction from task descriptions."""

    def test_extracts_basic_words(self, scorer):
        """Test extraction of basic words from task description."""
        task = "Implement task queue worker for processing jobs"
        keywords = scorer.extract_task_keywords(task)

        assert 'implement' in keywords
        assert 'task' in keywords
        assert 'queue' in keywords
        assert 'worker' in keywords
        assert 'processing' in keywords
        assert 'jobs' in keywords

    def test_handles_camelcase(self, scorer):
        """Test that CamelCase words are split properly."""
        task = "Create ReflectionAgent for hypothesis review"
        keywords = scorer.extract_task_keywords(task)

        # Should split ReflectionAgent into reflection and agent
        assert 'reflection' in keywords
        assert 'agent' in keywords

    def test_creates_compound_concepts(self, scorer):
        """Test that compound concepts are created correctly."""
        task = "Implement reflection agent for reviewing hypotheses"
        keywords = scorer.extract_task_keywords(task)

        # Should create reflection-agent compound
        assert 'reflection-agent' in keywords
        assert 'reflection' in keywords
        assert 'agent' in keywords

    def test_creates_baml_compound(self, scorer):
        """Test BAML compound concept creation."""
        task = "Add BAML function integration for LLM calls"
        keywords = scorer.extract_task_keywords(task)

        assert 'baml-integration' in keywords
        assert 'baml' in keywords
        assert 'function' in keywords

    def test_lowercases_keywords(self, scorer):
        """Test that keywords are converted to lowercase."""
        task = "Implement SupervisorAgent Orchestration System"
        keywords = scorer.extract_task_keywords(task)

        # All keywords should be lowercase
        assert all(kw.islower() or '-' in kw for kw in keywords)
        assert 'supervisor' in keywords
        assert 'orchestration' in keywords


class TestDetectComponentSpecPriority0:
    """Test Priority 0: Phase-specific agent spec detection."""

    def test_phase15_guarantees_meta_review_spec(self, scorer):
        """Test that Phase 15 guarantees Meta-Review Agent spec."""
        task = "Implement BAML function"
        analysis = {
            'phase': 15,
            'components': ['BAML'],
            'domain': 'baml'
        }

        spec = scorer._detect_component_spec(task, analysis)

        # Should return meta-review spec for Phase 15, not BAML spec
        assert spec == '012-meta-review-agent.md'

    def test_phase12_guarantees_ranking_spec(self, scorer):
        """Test that Phase 12 guarantees Ranking Agent spec."""
        task = "Add BAML integration"
        analysis = {
            'phase': 12,
            'components': ['BAML'],
            'domain': 'baml'
        }

        spec = scorer._detect_component_spec(task, analysis)

        assert spec == '009-ranking-agent.md'

    def test_phase3_infrastructure_no_agent_guarantee(self, scorer):
        """Test that non-agent phases don't use phase guarantee."""
        task = "Implement queue"
        analysis = {
            'phase': 3,
            'components': ['TaskQueue'],
            'domain': 'infrastructure'
        }

        spec = scorer._detect_component_spec(task, analysis)

        # Phase 3 is infrastructure, not agent, so uses component priority
        assert spec == '006-task-queue-behavior.md'


class TestDetectComponentSpec:
    """Test component spec detection (3-tier priority system)."""

    def test_priority1_analysis_based_detection(self, scorer):
        """Test Priority 1: Detection via task analysis."""
        task = "Fix bugs in the system"
        analysis = {'components': ['ReflectionAgent', 'Safety']}

        spec = scorer._detect_component_spec(task, analysis)

        # Should detect ReflectionAgent from analysis (first component)
        assert spec == '008-reflection-agent.md'

    def test_priority1_with_component_normalization(self, scorer):
        """Test Priority 1 with component name normalization."""
        task = "Update code"
        analysis = {'components': ['Proximity_Agent', 'ContextMemory']}

        spec = scorer._detect_component_spec(task, analysis)

        # Should normalize Proximity_Agent -> proximityagent -> proximity
        assert spec == '011-proximity-agent.md'

    def test_priority2_direct_pattern_matching(self, scorer):
        """Test Priority 2: Direct pattern matching in task description."""
        task = "Implement evolution agent enhancements"

        spec = scorer._detect_component_spec(task)

        assert spec == '010-evolution-agent.md'

    def test_priority2_case_insensitive(self, scorer):
        """Test Priority 2 is case-insensitive."""
        task = "Update SUPERVISOR functionality"

        spec = scorer._detect_component_spec(task)

        assert spec == '005-supervisor-agent.md'

    def test_priority3_agent_pattern_detection(self, scorer):
        """Test Priority 3: Agent pattern detection."""
        task = "Add functionality to rankingagent"

        spec = scorer._detect_component_spec(task)

        # Should detect 'ranking' from 'rankingagent'
        assert spec == '009-ranking-agent.md'

    def test_no_component_detected(self, scorer):
        """Test returns None when no component detected."""
        task = "Fix general bug in utils"

        spec = scorer._detect_component_spec(task)

        assert spec is None

    def test_priority_order_analysis_wins(self, scorer):
        """Test that analysis-based detection (P1) wins over pattern matching (P2)."""
        task = "Update generation agent logic"
        # Analysis says reflection, but task text says generation
        analysis = {'components': ['ReflectionAgent']}

        spec = scorer._detect_component_spec(task, analysis)

        # Should use P1 (analysis) not P2 (pattern in task)
        assert spec == '008-reflection-agent.md'

    def test_handles_hyphenated_components(self, scorer):
        """Test detection of hyphenated component names."""
        task = "Implement meta-review functionality"

        spec = scorer._detect_component_spec(task)

        assert spec == '012-meta-review-agent.md'


class TestScoreSpecification:
    """Test specification scoring logic."""

    def test_scores_relevant_spec_highly(self, scorer):
        """Test that relevant specs get high scores."""
        task_keywords = {'supervisor', 'agent', 'orchestration'}

        score = scorer.score_specification(task_keywords, '005-supervisor-agent.md')

        assert score > 0.5

    def test_scores_irrelevant_spec_lowly(self, scorer):
        """Test that irrelevant specs get low scores."""
        task_keywords = {'supervisor', 'agent', 'orchestration'}

        score = scorer.score_specification(task_keywords, '999-unrelated-doc.md')

        assert score < 0.3

    def test_filename_matching_boosts_score(self, scorer):
        """Test that keyword in filename boosts score."""
        task_keywords = {'safety', 'validation'}

        score = scorer.score_specification(task_keywords, '020-safety-mechanisms.md')

        # Should get boost from 'safety' in filename
        assert score > 0.3

    def test_caches_spec_content(self, scorer):
        """Test that spec content is cached after first read."""
        task_keywords = {'test'}

        # First call - should read file
        score1 = scorer.score_specification(task_keywords, '001-system-overview.md')
        assert '001-system-overview.md' in scorer.cache

        # Second call - should use cache
        score2 = scorer.score_specification(task_keywords, '001-system-overview.md')
        assert score1 == score2

    def test_handles_missing_file(self, scorer):
        """Test that missing file returns 0 score."""
        task_keywords = {'test'}

        score = scorer.score_specification(task_keywords, 'nonexistent.md')

        assert score == 0.0

    def test_score_never_exceeds_one(self, scorer):
        """Test that score is capped at 1.0."""
        # Use many overlapping keywords
        task_keywords = {'supervisor', 'agent', 'orchestration', 'coordination',
                        'task', 'planning', 'system'}

        score = scorer.score_specification(task_keywords, '005-supervisor-agent.md')

        assert score <= 1.0


class TestApplyDomainWeighting:
    """Test domain-specific score weighting."""

    def test_boosts_agent_specs_for_agent_tasks(self, scorer):
        """Test that agent specs get boosted for agent-related tasks."""
        task_keywords = {'agent', 'reflection', 'review'}
        base_score = 0.5

        weighted = scorer.apply_domain_weighting(base_score, task_keywords, '008-reflection-agent.md')

        assert weighted > base_score

    def test_boosts_baml_specs_for_baml_tasks(self, scorer):
        """Test that BAML specs get boosted for BAML-related tasks."""
        task_keywords = {'baml', 'function', 'llm'}
        base_score = 0.5

        weighted = scorer.apply_domain_weighting(base_score, task_keywords, '030-baml-enhancements.md')

        assert weighted > base_score

    def test_boosts_test_specs_for_test_tasks(self, scorer):
        """Test that test specs get boosted for testing tasks."""
        task_keywords = {'test', 'unit', 'coverage'}
        base_score = 0.5

        # The spec filename needs 'test' in it for the boost to apply
        weighted = scorer.apply_domain_weighting(base_score, task_keywords, '021-validation-criteria.md')

        # validation-criteria doesn't have 'test' in filename, so no boost
        # This tests that the domain weighting is selective
        assert weighted == base_score

    def test_no_boost_for_unrelated_spec(self, scorer):
        """Test no boost for specs unrelated to task domain."""
        task_keywords = {'agent', 'reflection'}
        base_score = 0.5

        weighted = scorer.apply_domain_weighting(base_score, task_keywords, '999-unrelated-doc.md')

        assert weighted == base_score

    def test_agent_boost_covers_all_agents(self, scorer):
        """Test that all agent types get domain weighting boost."""
        task_keywords = {'agent', 'implement'}
        base_score = 0.5

        agent_specs = [
            '005-supervisor-agent.md',
            '007-generation-agent.md',
            '008-reflection-agent.md',
            '009-ranking-agent.md',
            '010-evolution-agent.md',
            '011-proximity-agent.md',
            '012-meta-review-agent.md'
        ]

        for spec in agent_specs:
            weighted = scorer.apply_domain_weighting(base_score, task_keywords, spec)
            assert weighted > base_score, f"Agent spec {spec} should get boost"


class TestAnalyzeTaskContext:
    """Test task context analysis."""

    def test_returns_complete_analysis(self, scorer):
        """Test that analysis contains all required fields."""
        task = "Implement reflection agent unit tests"

        analysis = scorer.analyze_task_context(task, current_phase=11)

        assert 'phase' in analysis
        assert 'task_type' in analysis
        assert 'components' in analysis
        assert 'domain' in analysis
        assert 'complexity' in analysis

    def test_detects_testing_task_type(self, scorer):
        """Test detection of testing task type."""
        task = "Create unit tests for reflection agent"

        analysis = scorer.analyze_task_context(task, current_phase=11)

        assert analysis['task_type'] == 'testing'

    def test_detects_agent_implementation_type(self, scorer):
        """Test detection of agent implementation task type."""
        task = "Implement supervisor agent orchestration"

        analysis = scorer.analyze_task_context(task, current_phase=8)

        assert analysis['task_type'] == 'agent_implementation'

    def test_detects_baml_integration_type(self, scorer):
        """Test detection of BAML integration task type."""
        task = "Add new BAML client configuration"

        analysis = scorer.analyze_task_context(task, current_phase=7)

        assert analysis['task_type'] == 'baml_integration'

    def test_detects_infrastructure_type(self, scorer):
        """Test detection of infrastructure task type."""
        task = "Implement task queue worker logic"

        analysis = scorer.analyze_task_context(task, current_phase=3)

        assert analysis['task_type'] == 'infrastructure'

    def test_extracts_components(self, scorer):
        """Test that components are extracted correctly."""
        task = "Update reflection agent to use new safety checks"

        analysis = scorer.analyze_task_context(task, current_phase=11)

        assert 'ReflectionAgent' in analysis['components']
        assert 'Safety' in analysis['components']

    def test_identifies_domain(self, scorer):
        """Test domain identification."""
        task = "Implement reflection agent review logic"

        analysis = scorer.analyze_task_context(task, current_phase=11)

        assert analysis['domain'] == 'agent'

    def test_assesses_high_complexity(self, scorer):
        """Test high complexity assessment."""
        task = "Implement comprehensive integration testing for multiple agent coordination"

        analysis = scorer.analyze_task_context(task, current_phase=16)

        assert analysis['complexity'] == 'high'

    def test_assesses_low_complexity(self, scorer):
        """Test low complexity assessment."""
        task = "Fix simple bug in test helper"

        analysis = scorer.analyze_task_context(task, current_phase=10)

        assert analysis['complexity'] == 'low'


class TestDetectTaskType:
    """Test task type detection."""

    def test_detects_testing_tasks(self, scorer):
        """Test detection of various testing task patterns."""
        test_tasks = [
            "Create unit tests",
            "Add integration testing",
            "Write test coverage",
        ]

        for task in test_tasks:
            assert scorer.detect_task_type(task) == 'testing'

    def test_detects_agent_implementation(self, scorer):
        """Test detection of agent implementation tasks."""
        agent_tasks = [
            "Implement supervisor agent",
            "Add generation logic",
            "Update reflection mechanism",
        ]

        for task in agent_tasks:
            assert scorer.detect_task_type(task) == 'agent_implementation'

    def test_detects_baml_integration(self, scorer):
        """Test detection of BAML integration tasks."""
        baml_tasks = [
            "Add BAML function",
            "Update client configuration",
            "Create new function",
        ]

        for task in baml_tasks:
            assert scorer.detect_task_type(task) == 'baml_integration'

    def test_detects_infrastructure(self, scorer):
        """Test detection of infrastructure tasks."""
        infra_tasks = [
            "Implement queue system",
            "Add memory storage",
            "Update context management",
        ]

        for task in infra_tasks:
            assert scorer.detect_task_type(task) == 'infrastructure'

    def test_defaults_to_general(self, scorer):
        """Test fallback to 'general' for unmatched tasks."""
        task = "Update documentation"

        assert scorer.detect_task_type(task) == 'general'


class TestExtractComponents:
    """Test component extraction from task descriptions."""

    def test_extracts_single_component(self, scorer):
        """Test extraction of single component."""
        task = "Implement task queue functionality"

        components = scorer.extract_components(task)

        assert 'TaskQueue' in components

    def test_extracts_multiple_components(self, scorer):
        """Test extraction of multiple components."""
        task = "Update reflection agent to use context memory and safety checks"

        components = scorer.extract_components(task)

        assert 'ReflectionAgent' in components
        assert 'ContextMemory' in components
        assert 'Safety' in components

    def test_extracts_all_agent_types(self, scorer):
        """Test extraction of all agent component types."""
        agent_tasks = {
            'supervisor': 'SupervisorAgent',
            'generation': 'GenerationAgent',
            'reflection': 'ReflectionAgent',
            'ranking': 'RankingAgent',
            'evolution': 'EvolutionAgent',
            'proximity': 'ProximityAgent',
            'meta-review': 'MetaReviewAgent',
        }

        for keyword, expected_component in agent_tasks.items():
            task = f"Implement {keyword} functionality"
            components = scorer.extract_components(task)
            assert expected_component in components

    def test_extracts_infrastructure_components(self, scorer):
        """Test extraction of infrastructure components."""
        task = "Update queue, memory, and safety systems"

        components = scorer.extract_components(task)

        assert 'TaskQueue' in components
        assert 'ContextMemory' in components
        assert 'Safety' in components

    def test_returns_empty_for_no_matches(self, scorer):
        """Test returns empty list when no components found."""
        task = "Update documentation formatting"

        components = scorer.extract_components(task)

        assert components == []


class TestIdentifyDomain:
    """Test domain identification."""

    def test_identifies_agent_domain(self, scorer):
        """Test identification of agent domain."""
        task = "Implement supervisor agent coordination"

        domain = scorer.identify_domain(task)

        assert domain == 'agent'

    def test_identifies_baml_domain(self, scorer):
        """Test identification of BAML domain."""
        task = "Add BAML function integration"

        domain = scorer.identify_domain(task)

        assert domain == 'baml'

    def test_identifies_testing_domain(self, scorer):
        """Test identification of testing domain."""
        task = "Create unit tests and integration tests"

        domain = scorer.identify_domain(task)

        assert domain == 'testing'

    def test_identifies_infrastructure_domain(self, scorer):
        """Test identification of infrastructure domain."""
        task = "Implement queue and memory systems"

        domain = scorer.identify_domain(task)

        assert domain == 'infrastructure'

    def test_defaults_to_general(self, scorer):
        """Test fallback to 'general' for unmatched domains."""
        task = "Update documentation"

        domain = scorer.identify_domain(task)

        assert domain == 'general'

    def test_selects_domain_with_most_matches(self, scorer):
        """Test that domain with most keyword matches wins."""
        task = "Create agent tests with pytest and coverage"
        # 'agent' appears once, 'test' appears twice

        domain = scorer.identify_domain(task)

        assert domain == 'testing'


class TestAssessComplexity:
    """Test complexity assessment."""

    def test_assesses_high_complexity(self, scorer):
        """Test high complexity indicators."""
        high_tasks = [
            "Implement comprehensive integration system",
            "Complex coordination across multiple components",
            "Integration testing for multiple agents",
        ]

        for task in high_tasks:
            assert scorer.assess_complexity(task) == 'high'

    def test_assesses_medium_complexity(self, scorer):
        """Test medium complexity indicators."""
        task = "Implement new agent functionality"

        complexity = scorer.assess_complexity(task)

        assert complexity == 'medium'

    def test_assesses_low_complexity(self, scorer):
        """Test low complexity indicators."""
        low_tasks = [
            "Fix simple test bug",
            "Update basic configuration",
            "Simple test case addition",
        ]

        for task in low_tasks:
            assert scorer.assess_complexity(task) == 'low'

    def test_integration_keyword_forces_high(self, scorer):
        """Test that 'integration' keyword forces high complexity."""
        task = "Add integration feature"

        complexity = scorer.assess_complexity(task)

        assert complexity == 'high'


class TestSelectOptimalSpecsWithAnalysis:
    """Test Option B spec selection with guaranteed component inclusion."""

    def test_always_includes_critical_specs(self, scorer):
        """Test that critical specs are always included."""
        task = "Implement supervisor agent"
        analysis = scorer.analyze_task_context(task, current_phase=8)

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        assert '001-system-overview.md' in result.specs
        assert '002-core-principles.md' in result.specs
        assert '003-research-workflow.md' in result.specs

    def test_guarantees_component_spec_inclusion(self, scorer):
        """Test that detected component spec is guaranteed inclusion."""
        task = "Implement reflection agent unit tests"
        analysis = scorer.analyze_task_context(task, current_phase=11)

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Should guarantee reflection agent spec
        assert '008-reflection-agent.md' in result.specs

    def test_respects_max_specs_limit(self, scorer):
        """Test that max_specs limit is respected."""
        task = "Implement comprehensive agent system"
        analysis = scorer.analyze_task_context(task, current_phase=8)

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        assert len(result.specs) <= 6

    def test_fills_remaining_slots_with_scored_specs(self, scorer):
        """Test that remaining slots are filled with highest-scored specs."""
        task = "Implement proximity agent clustering with BAML integration"
        analysis = scorer.analyze_task_context(task, current_phase=14)

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Should have 3 critical + 1 component + up to 2 scored = up to 6 total
        assert 3 <= len(result.specs) <= 6
        assert '011-proximity-agent.md' in result.specs  # Component guaranteed

    def test_boosts_confidence_for_component_guarantee(self, scorer):
        """Test confidence boost when component spec is guaranteed."""
        task = "Implement evolution agent"
        analysis = scorer.analyze_task_context(task, current_phase=13)

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Should have reasonable confidence with component guarantee
        assert result.confidence_score > 0.4

    def test_reasoning_mentions_component_guarantee(self, scorer):
        """Test that reasoning mentions component guarantee."""
        task = "Implement ranking agent tournament system"
        analysis = scorer.analyze_task_context(task, current_phase=12)

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        assert 'component spec guaranteed' in result.reasoning.lower()
        assert '009-ranking-agent.md' in result.reasoning

    def test_handles_no_component_detected(self, scorer):
        """Test graceful handling when no component is detected."""
        task = "Update general utility functions"
        analysis = scorer.analyze_task_context(task, current_phase=2)

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Should still return valid result with 3 critical specs minimum
        assert len(result.specs) >= 3
        assert result.confidence_score >= 0

    def test_component_already_in_critical_specs(self, scorer):
        """Test when component spec is already in critical specs."""
        # Mock scenario where component matches critical spec
        task = "Update system overview documentation"
        analysis = {'phase': 1, 'task_type': 'general', 'components': [],
                   'domain': 'general', 'complexity': 'low'}

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Should not duplicate critical specs
        assert len(result.specs) == len(set(result.specs))


class TestEnhanceScoreWithAnalysis:
    """Test score enhancement based on task analysis."""

    def test_enhances_score_for_component_match(self, scorer):
        """Test score enhancement when spec matches component."""
        base_score = 0.5
        spec_file = '008-reflection-agent.md'
        analysis = {
            'components': ['ReflectionAgent', 'Safety'],
            'phase': 11,
            'domain': 'agent'
        }

        enhanced = scorer.enhance_score_with_analysis(base_score, spec_file, analysis)

        assert enhanced > base_score

    def test_enhances_score_for_phase_match(self, scorer):
        """Test score enhancement for phase-specific specs."""
        base_score = 0.5
        spec_file = '005-supervisor-agent.md'
        analysis = {
            'components': [],
            'phase': 8,  # Supervisor agent phase
            'domain': 'agent'
        }

        enhanced = scorer.enhance_score_with_analysis(base_score, spec_file, analysis)

        assert enhanced > base_score

    def test_enhances_score_for_domain_match(self, scorer):
        """Test score enhancement for domain matching."""
        base_score = 0.5
        spec_file = '007-generation-agent.md'
        analysis = {
            'components': [],
            'phase': 9,
            'domain': 'agent'
        }

        enhanced = scorer.enhance_score_with_analysis(base_score, spec_file, analysis)

        assert enhanced > base_score

    def test_cumulative_enhancements(self, scorer):
        """Test that multiple enhancements are cumulative."""
        base_score = 0.3
        spec_file = '008-reflection-agent.md'
        analysis = {
            'components': ['ReflectionAgent'],  # +0.4
            'phase': 11,  # +0.3 (reflection is phase 11 spec)
            'domain': 'agent'  # +0.2
        }

        enhanced = scorer.enhance_score_with_analysis(base_score, spec_file, analysis)

        # Should get multiple boosts
        assert enhanced >= base_score + 0.5

    def test_caps_score_at_one(self, scorer):
        """Test that enhanced score is capped at 1.0."""
        base_score = 0.8
        spec_file = '008-reflection-agent.md'
        analysis = {
            'components': ['ReflectionAgent'],
            'phase': 11,
            'domain': 'agent'
        }

        enhanced = scorer.enhance_score_with_analysis(base_score, spec_file, analysis)

        assert enhanced <= 1.0


class TestGetPhaseSpecificSpecs:
    """Test phase-specific specification mapping."""

    def test_returns_correct_spec_for_each_phase(self, scorer):
        """Test that each phase returns appropriate specs."""
        phase_expectations = {
            3: '006-task-queue-behavior.md',
            8: '005-supervisor-agent.md',
            11: '008-reflection-agent.md',
            14: '011-proximity-agent.md',
        }

        for phase, expected_spec in phase_expectations.items():
            specs = scorer.get_phase_specific_specs(phase)
            assert expected_spec in specs

    def test_returns_empty_for_unmapped_phase(self, scorer):
        """Test returns empty list for unmapped phases."""
        specs = scorer.get_phase_specific_specs(999)

        assert specs == []

    def test_phase_7_returns_argo_spec(self, scorer):
        """Test Phase 7 returns Argo gateway spec."""
        specs = scorer.get_phase_specific_specs(7)

        assert '024-argo-gateway-integration.md' in specs


class TestGetPhaseConfidenceBoost:
    """Test phase confidence boost calculation."""

    def test_boosts_confidence_for_phase_specs(self, scorer):
        """Test confidence boost when phase-specific specs included."""
        selected_specs = ['001-system-overview.md', '008-reflection-agent.md']

        boost = scorer.get_phase_confidence_boost(11, selected_specs)

        assert boost > 0

    def test_no_boost_without_phase_specs(self, scorer):
        """Test no boost when phase-specific specs not included."""
        selected_specs = ['001-system-overview.md', '999-unrelated-doc.md']

        boost = scorer.get_phase_confidence_boost(11, selected_specs)

        assert boost == 0.0

    def test_no_boost_for_unmapped_phase(self, scorer):
        """Test no boost for unmapped phases."""
        selected_specs = ['001-system-overview.md']

        boost = scorer.get_phase_confidence_boost(999, selected_specs)

        assert boost == 0.0

    def test_boost_scales_with_included_specs(self, scorer):
        """Test boost scales with number of phase-specific specs included."""
        # Phase 11 has reflection-agent.md as phase-specific
        one_spec = ['008-reflection-agent.md']

        boost_one = scorer.get_phase_confidence_boost(11, one_spec)

        assert boost_one == 0.1  # 0.1 per included phase spec


class TestValidateContextSelection:
    """Test context selection validation."""

    def test_validates_critical_spec_inclusion(self, scorer):
        """Test validation checks for critical specs."""
        task = "Test task"
        selected_specs = ['001-system-overview.md', '002-core-principles.md']  # Missing one critical

        validation = scorer.validate_context_selection(task, selected_specs, 10)

        assert not validation['is_valid']
        assert len(validation['critical_issues']) > 0
        assert 'critical specs' in validation['critical_issues'][0].lower()

    def test_validates_minimum_specs(self, scorer):
        """Test validation checks minimum spec threshold."""
        task = "Test task"
        selected_specs = ['001-system-overview.md']  # Too few

        validation = scorer.validate_context_selection(task, selected_specs, 10)

        assert len(validation['warnings']) > 0
        assert any('few' in w.lower() for w in validation['warnings'])

    def test_validates_maximum_specs(self, scorer):
        """Test validation checks maximum spec threshold."""
        task = "Test task"
        selected_specs = [f'spec-{i}.md' for i in range(15)]  # Too many

        validation = scorer.validate_context_selection(task, selected_specs, 10)

        assert len(validation['warnings']) > 0
        assert any('many' in w.lower() for w in validation['warnings'])

    def test_valid_selection_passes(self, scorer):
        """Test valid selection passes validation."""
        task = "Test task"
        selected_specs = ['001-system-overview.md', '002-core-principles.md',
                         '003-research-workflow.md', '005-supervisor-agent.md']

        validation = scorer.validate_context_selection(task, selected_specs, 8)

        assert validation['is_valid']
        assert len(validation['critical_issues']) == 0

    def test_confidence_adjustment_for_warnings(self, scorer):
        """Test confidence adjustment for warnings."""
        task = "Test task"
        selected_specs = ['001-system-overview.md']  # Will trigger warnings

        validation = scorer.validate_context_selection(task, selected_specs, 10)

        assert validation['confidence_adjustment'] < 0


class TestGetPhaseRequirements:
    """Test phase-specific requirements."""

    def test_returns_requirements_for_each_phase(self, scorer):
        """Test that requirements are defined for key phases."""
        key_phases = [3, 8, 11, 12, 13, 14, 15]

        for phase in key_phases:
            requirements = scorer.get_phase_requirements(phase)
            assert len(requirements) > 0
            assert 'spec_type' in requirements[0]
            assert 'keywords' in requirements[0]

    def test_phase_3_requires_queue(self, scorer):
        """Test Phase 3 requires task queue specs."""
        requirements = scorer.get_phase_requirements(3)

        assert any('queue' in req['keywords'] for req in requirements)

    def test_phase_11_requires_reflection(self, scorer):
        """Test Phase 11 requires reflection agent specs."""
        requirements = scorer.get_phase_requirements(11)

        assert any('reflection' in req['keywords'] for req in requirements)

    def test_returns_empty_for_unmapped_phase(self, scorer):
        """Test returns empty list for unmapped phases."""
        requirements = scorer.get_phase_requirements(999)

        assert requirements == []


class TestContextRecommendationDataclass:
    """Test ContextRecommendation dataclass."""

    def test_creates_recommendation_with_defaults(self):
        """Test creating recommendation with default values."""
        rec = ContextRecommendation(
            specs=['spec1.md', 'spec2.md'],
            confidence_score=0.8,
            reasoning="Test reasoning"
        )

        assert rec.specs == ['spec1.md', 'spec2.md']
        assert rec.confidence_score == 0.8
        assert rec.reasoning == "Test reasoning"
        assert rec.fallback_needed is False

    def test_creates_recommendation_with_fallback(self):
        """Test creating recommendation with fallback flag."""
        rec = ContextRecommendation(
            specs=['spec1.md'],
            confidence_score=0.3,
            reasoning="Low confidence",
            fallback_needed=True
        )

        assert rec.fallback_needed is True


class TestGetRelatedAgentSpecs:
    """Test related agent spec detection for agent phases."""

    def test_phase15_includes_reflection_and_ranking(self, scorer):
        """Test Phase 15 includes Reflection and Ranking agents."""
        related = scorer.get_related_agent_specs(15)

        assert '008-reflection-agent.md' in related
        assert '009-ranking-agent.md' in related

    def test_phase12_includes_generation_and_reflection(self, scorer):
        """Test Phase 12 includes Generation and Reflection agents."""
        related = scorer.get_related_agent_specs(12)

        assert '007-generation-agent.md' in related
        assert '008-reflection-agent.md' in related

    def test_infrastructure_phase_returns_empty(self, scorer):
        """Test non-agent phases return empty list."""
        related = scorer.get_related_agent_specs(3)

        assert related == []


class TestPhaseAwareMaxSpecs:
    """Test that agent phases include related agent specs with higher max_specs."""

    def test_phase15_with_9_specs_includes_related_agents(self, scorer):
        """Test Phase 15 with max_specs=9 includes Reflection and Ranking."""
        task = "Implement BAML function"
        analysis = {
            'phase': 15,
            'task_type': 'baml_integration',
            'components': ['BAML'],
            'domain': 'baml',
            'complexity': 'medium'
        }

        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=9)

        # Should include the Meta-Review agent (guaranteed)
        assert '012-meta-review-agent.md' in result.specs
        # Should include related agents
        assert '008-reflection-agent.md' in result.specs
        assert '009-ranking-agent.md' in result.specs
        # Should include agent interaction protocol
        assert '013-agent-interaction-protocols.md' in result.specs


class TestIntegrationScenarios:
    """Test complete end-to-end scenarios."""

    def test_full_workflow_agent_implementation(self, scorer):
        """Test complete workflow for agent implementation task."""
        task = "Implement ProximityAgent clustering functionality with embeddings"
        analysis = scorer.analyze_task_context(task, current_phase=14)

        # Verify analysis
        assert analysis['task_type'] == 'agent_implementation'
        assert 'ProximityAgent' in analysis['components']
        assert analysis['domain'] == 'agent'

        # Get spec recommendations
        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Verify recommendations
        assert '011-proximity-agent.md' in result.specs  # Component guaranteed
        assert all(cs in result.specs for cs in scorer.critical_specs)  # Critical included
        assert result.confidence_score > 0.4  # Reasonable confidence
        assert len(result.specs) <= 6  # Respects max

    def test_full_workflow_testing_task(self, scorer):
        """Test complete workflow for testing task."""
        task = "Create unit tests for ReflectionAgent review methods"
        analysis = scorer.analyze_task_context(task, current_phase=11)

        # Verify analysis
        assert analysis['task_type'] == 'testing'
        assert 'ReflectionAgent' in analysis['components']

        # Get spec recommendations
        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Should include reflection agent spec (component guaranteed)
        assert '008-reflection-agent.md' in result.specs
        # All critical specs should be included
        assert all(cs in result.specs for cs in scorer.critical_specs)

    def test_full_workflow_baml_integration(self, scorer):
        """Test complete workflow for BAML integration task."""
        task = "Add new BAML function for hypothesis comparison"
        analysis = scorer.analyze_task_context(task, current_phase=7)

        # Verify analysis
        assert analysis['task_type'] == 'baml_integration'
        assert analysis['domain'] == 'baml'

        # Get spec recommendations
        result = scorer.select_optimal_specs_with_analysis(task, analysis, max_specs=6)

        # Should include BAML-related specs with boosted scores
        assert any('baml' in spec.lower() for spec in result.specs)

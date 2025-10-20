# AI Co-Scientist Implementation Plan

This plan breaks down the implementation into atomic, testable units following TDD principles.

## Phase 1: Project Setup and Structure

- [x] Create project directory structure
- [x] Create pyproject.toml with dependencies
- [x] Set up development tools (pytest, mypy, ruff, coverage)
- [x] Create __init__.py files for all packages
- [x] Set up basic logging configuration
- [x] Create .gitignore for Python project

## Phase 2: Core Data Models

### Task Model
- [x] Create Task dataclass with id, type, priority fields
- [x] Add Task state enum (Pending, Assigned, Executing, Completed, Failed)
- [x] Add Task validation methods
- [x] Write comprehensive tests for Task model

### Hypothesis Model
- [x] Create Hypothesis dataclass with required fields from specs
- [x] Add hypothesis validation logic
- [x] Add serialization/deserialization methods
- [x] Write tests for Hypothesis model

### Review Model
- [x] Create Review dataclass for storing agent reviews
- [x] Add review type enum
- [x] Add review scoring methods
- [x] Write tests for Review model

## Phase 3: Task Queue Implementation

### Basic Queue Operations
- [x] Create TaskQueue class with basic structure
- [x] Implement enqueue method
- [x] Write tests for enqueue
- [x] Implement dequeue method with priority handling
- [x] Write tests for dequeue
- [x] Implement peek method
- [x] Write tests for peek

### Worker Management
- [x] Add worker registration methods
- [x] Write tests for worker registration
- [x] Implement task assignment logic
- [x] Write tests for task assignment
- [x] Add worker heartbeat tracking
- [x] Write tests for heartbeat tracking
- [x] Implement failure detection and recovery
- [x] Write tests for failure scenarios

### Queue State Management
- [x] Add queue statistics methods
- [x] Write tests for statistics
- [x] Implement queue persistence
- [x] Write tests for persistence
- [x] Add queue recovery on startup
- [x] Write tests for recovery

### Phase 3 Integration Test Updates
- [x] Update tests/integration/phase3_task_queue_workflow.py with expanded tests
- [x] Implement test_queue_capacity_limits
- [x] Implement test_task_overflow_handling  
- [x] Implement test_worker_heartbeat_timeout
- [x] Implement test_dead_letter_queue
- [x] Implement test_task_reassignment_on_failure
- [x] Implement test_starvation_prevention

## Phase 4: Context Memory Implementation

### Basic Storage
- [x] Create ContextMemory class structure
- [x] Implement file-based storage backend
- [x] Write tests for storage operations
- [x] Add key-value store methods
- [x] Write tests for key-value operations

### Hierarchical Organization
- [x] Implement iteration tracking
- [x] Write tests for iteration management
- [x] Add checkpoint functionality
- [x] Write tests for checkpoints
- [x] Implement aggregate storage
- [x] Write tests for aggregates

### Advanced Features
- [x] Add conflict resolution logic
- [x] Write tests for conflict resolution
- [x] Implement temporal guarantees
- [x] Write tests for temporal operations
- [x] Add memory cleanup/archival
- [x] Write tests for cleanup

### Integration Tests
- [x] Create tests/integration/test_phase4_memory_queue.py
- [x] Implement test_memory_storage_and_retrieval
- [x] Implement test_context_thread_isolation
- [x] Implement test_checkpoint_creation_and_recovery
- [x] Implement test_concurrent_write_conflict_resolution
- [x] Implement test_memory_version_history
- [x] Implement test_storage_overflow_handling
- [x] Implement test_agent_memory_integration (may_fail)
- [x] Implement test_memory_retrieval_performance (may_fail)
- [x] Implement test_periodic_archive_rotation (may_fail)
- [x] Implement test_garbage_collection (may_fail)

## Phase 5: Safety Framework

**Note**: Transitioned to lightweight safety system on 2025-01-18. Original heavy-handed 
specification archived due to API safety filter issues. See ADR-001 for details.

### Safety Models
- [x] Create SafetyLevel enum
- [x] Create SafetyCheck dataclass
- [x] Write tests for safety models

### Lightweight Safety System
- [x] Create SafetyConfig dataclass
- [x] Implement SafetyLogger for monitoring
- [x] Write tests for safety logger
- [x] Add configurable trust levels
- [x] Write tests for trust configuration
- [x] Create safety metrics collector
- [x] Write tests for metrics collection

### Safety Integration
- [x] Create optional safety middleware
- [x] Write tests for middleware
- [x] Add safety logging directory structure
- [x] Implement log rotation and cleanup

### Integration Tests  
- [x] Create tests/integration/test_phase5_safety_framework.py
- [x] Implement test_research_goal_logging
- [x] Implement test_hypothesis_monitoring
- [x] Implement test_trust_level_configuration
- [x] Implement test_safety_logger_disable
- [x] Implement test_pattern_report_generation
- [x] Implement test_audit_trail_creation
- [x] Implement test_safety_metrics_collection
- [x] Implement test_log_rotation (may_fail)
- [x] Implement test_performance_impact (may_fail)

## Phase 6: LLM Abstraction Layer

### Provider-Agnostic Interface
- [x] Create base LLMProvider abstract class
- [x] Define standard request/response formats
- [x] Write tests for abstraction interface
- [x] Implement request validation
- [x] Write tests for request validation

### Mock Provider Implementation
- [x] Create MockLLMProvider for testing
- [x] Implement configurable mock responses
- [x] Write tests for mock provider
- [x] Add response delay simulation
- [x] Write tests for async behavior

### Core Abstraction Features
- [x] Implement rate limiting logic
- [x] Write tests for rate limiting
- [x] Add model capability tracking
- [x] Write tests for capability management
- [x] Implement context window management
- [x] Write tests for context handling
- [x] Add provider-agnostic error handling
- [x] Write tests for error scenarios

### Phase 6 Integration Tests
- [x] Create tests/integration/test_phase6_llm_abstraction.py
- [x] Implement test_llm_abstraction_interface
- [x] Implement test_rate_limiting
- [x] Implement test_model_capability_tracking
- [x] Implement test_context_management
- [x] Implement test_provider_failover
- [x] Implement test_request_transformation
- [x] Implement test_smart_context_truncation (may_fail)
- [x] Implement test_llm_response_caching (may_fail)

## Phase 7: BAML Infrastructure Setup

### BAML Schemas (Data Models)
- [x] Set up baml_src directory structure
- [x] Create models.baml with core data types
- [x] Create BAML schema for Hypothesis
- [x] Create BAML schema for Review
- [x] Create BAML schema for SafetyCheck
- [x] Create BAML schema for Task
- [x] Create BAML schema for AgentRequest/Response
- [x] Write unit tests for Hypothesis schema
- [x] Write unit tests for Review schema
- [x] Write unit tests for SafetyCheck schema
- [x] Write unit tests for Task schema

### BAML Configuration
- [x] Create clients.baml with mock configuration
- [x] Add test client configurations
- [x] Set up environment variable mappings
- [x] Configure retry policies in BAML
- [x] Add timeout configurations

### BAML Functions
- [x] Create functions.baml file
- [x] Define GenerateHypothesis function
- [x] Define EvaluateHypothesis function
- [x] Define PerformSafetyCheck function
- [x] Define CompareHypotheses function
- [x] Write BAML test blocks for each function

### BAML Client Generation
- [x] Install BAML CLI tools
- [x] Generate Python clients from BAML
- [x] Create Python wrapper for BAML clients
- [x] Write tests for generated clients
- [x] Integrate with LLM abstraction layer

### Enhanced Error Handling & Debugging (BAML 0.209.0)
- [x] Implement enhanced BAML error handling with fallback history
- [x] Add BAML-specific logging configuration
- [x] Create retry mechanisms with exponential backoff
- [x] Write tests for enhanced error handling
- [x] Add BAML operation monitoring and metrics
- [x] Write tests for logging and monitoring

### Phase 7 Integration Tests
- [x] Create tests/integration/test_phase7_baml_infrastructure.py
- [x] Implement test_baml_schema_compilation
- [x] Implement test_baml_client_connectivity
- [x] Implement test_baml_mock_responses
- [x] Implement test_real_llm_calls (may_fail)
- [x] Implement test_enhanced_error_handling
- [x] Implement test_baml_logging_configuration
- [x] Implement test_retry_mechanisms
- [x] Implement test_fallback_client_selection
- [x] Implement test_circuit_breaker_integration

## Phase 7.5: Development Workflow Optimization

### Parallel Testing Configuration
- [x] Create parallel testing framework for BAML functions
- [x] Implement concurrent test execution with configurable workers
- [x] Add performance metrics and timing comparisons
- [x] Write tests for parallel testing framework
- [x] Create development workflow automation scripts
- [x] Write documentation for parallel testing benefits and usage

### Enhanced Development Workflow
- [x] Implement BAML client auto-regeneration on changes
- [x] Add hot-reloading for development iterations
- [x] Create comprehensive development workflow scripts
- [x] Write tests for workflow automation
- [x] Add performance benchmarking for development cycles

### Phase 7.5 Integration Tests
- [x] Create tests/integration/test_phase7_5_workflow_optimization.py
- [x] Implement test_parallel_testing_performance
- [x] Implement test_workflow_automation
- [x] Implement test_development_cycle_speed
- [x] Implement test_baml_hot_reloading

## Phase 8: Argo Gateway Integration

### Argo Proxy Setup
- [x] Install argo-proxy package (`pip install argo-proxy`)
- [x] Run initial configuration wizard
- [x] Create startup helper script
- [x] Test connectivity to Argo endpoints
- [x] Verify model access (gpt4o, gpt3.5-turbo, claude-opus-4, gemini-2.5-pro)
- [x] Create .env.example with proxy configuration
- [x] Document Argo setup process in README

### Argo Provider Implementation
- [x] Create ArgoLLMProvider class (implements LLMProvider)
- [x] Implement model mapping (logical → Argo names)
- [x] Add authentication header handling
- [x] Write tests for Argo provider
- [x] Implement Argo-specific error handling
- [x] Write tests for error scenarios

### Model Routing and Selection
- [x] Implement model selection logic
- [x] Add cost tracking per model
- [x] Create routing rules based on task type
- [x] Write tests for model routing
- [x] Implement usage monitoring
- [x] Write tests for cost tracking

### Reliability Features
- [x] Implement circuit breaker pattern
- [x] Add failover to alternate models
- [x] Create request queuing during outages
- [x] Write tests for reliability features
- [x] Add health check monitoring
- [x] Write tests for failover scenarios

### Integration with Abstraction Layer
- [x] Register ArgoProvider with abstraction layer
- [x] Map Argo models to capability matrix
- [x] Configure rate limits per model
- [x] Write integration tests
- [x] Test end-to-end LLM calls via Argo

### Phase 8 Integration Tests
- [x] Create tests/integration/test_phase8_argo_gateway.py
- [x] Implement test_argo_connectivity
- [x] Implement test_model_routing
- [x] Implement test_failover_behavior
- [x] Implement test_cost_tracking
- [x] Implement test_circuit_breaker
- [x] Implement test_request_queuing
- [x] Implement test_concurrent_requests
- [x] Implement test_proxy_failover (may_fail)
- [x] Implement test_rate_limiting (may_fail)

## Phase 9: Supervisor Agent

### Agent Structure
- [x] Create SupervisorAgent class
- [x] Implement agent initialization
- [x] Write tests for initialization

### Core Functions
- [x] Implement task distribution logic
- [x] Write tests for task distribution
- [x] Add resource allocation methods
- [x] Write tests for resource allocation
- [x] Implement progress monitoring
- [x] Write tests for progress monitoring

### Advanced Features
- [x] Add adaptive agent weighting
- [x] Write tests for adaptive weighting
- [x] Implement termination detection
- [x] Write tests for termination
- [x] Add recovery mechanisms
- [x] Write tests for recovery

### Phase 9 Integration Tests
- [x] Create tests/integration/test_phase9_supervisor_agent.py
- [x] Implement test_supervisor_initialization
- [x] Implement test_task_distribution_logic
- [x] Implement test_resource_allocation
- [x] Implement test_progress_monitoring
- [x] Implement test_adaptive_agent_weighting
- [x] Implement test_termination_detection
- [x] Implement test_supervisor_recovery
- [x] Implement test_multi_agent_coordination (may_fail)
- [x] Implement test_supervisor_performance (may_fail)

## Phase 10: Generation Agent

### Agent Structure
- [x] Create GenerationAgent class
- [x] Implement agent initialization
- [x] Write tests for initialization

### Generation Strategies
- [x] Implement literature-based generation
- [x] Write tests for literature generation
- [x] Add simulated debate generation
- [x] Write tests for debate generation
- [x] Implement assumption-based generation
- [x] Write tests for assumption generation
- [x] Add feedback-based generation
- [x] Write tests for feedback generation

### Integration
- [x] Connect to web search interface
- [x] Write integration tests
- [x] Add safety checks to generation
- [x] Write tests for safety integration

### Phase 10 Integration Tests
- [x] Create tests/integration/test_phase10_generation_agent.py
- [x] Implement test_generation_agent_initialization
- [x] Implement test_literature_based_generation
- [x] Implement test_simulated_debate_generation
- [x] Implement test_assumption_based_generation
- [x] Implement test_feedback_based_generation
- [x] Implement test_generation_safety_checks
- [x] Implement test_web_search_integration
- [x] Implement test_hypothesis_diversity (may_fail)
- [x] Implement test_generation_creativity_metrics (may_fail)

### Real LLM Tests
- [x] Create tests/integration/test_phase10_generation_real.py
- [x] Implement test_hypothesis_creativity with @pytest.mark.real_llm
- [x] Implement test_hypothesis_scientific_validity with @pytest.mark.real_llm
- [x] Verify behavioral expectations with actual models
- [x] Keep token usage minimal (<100 per test)

## Phase 11: Reflection Agent

### BAML Functions Required
- [x] Implement GenerateReview BAML function
- [x] Implement GenerateCritique BAML function
- [x] Add wrapper methods in BAMLWrapper
- [x] Update test mocks in conftest.py
- [x] Write tests for BAML functions

### Agent Structure
- [x] Create ReflectionAgent class
- [x] Implement agent initialization
- [x] Write tests for initialization

### Review Types
- [x] Implement initial review (uses GenerateReview)
- [x] Write tests for initial review
- [x] Add full review with literature (uses GenerateReview)
- [x] Write tests for full review
- [x] Implement deep verification (uses GenerateCritique)
- [x] Write tests for deep verification
- [x] Add observation review (uses GenerateReview)
- [x] Write tests for observation review
- [x] Implement simulation review (uses GenerateCritique)
- [x] Write tests for simulation review
- [x] Add tournament review (uses GenerateReview)
- [x] Write tests for tournament review

### Phase 11 Integration Tests
- [x] Create tests/integration/test_phase11_reflection_agent.py
- [x] Implement test_reflection_agent_initialization
- [x] Implement test_initial_review_process
- [x] Implement test_full_review_with_literature
- [x] Implement test_deep_verification_review
- [x] Implement test_observation_review
- [x] Implement test_simulation_review
- [x] Implement test_tournament_review
- [x] Implement test_review_consistency (may_fail)
- [x] Implement test_review_quality_metrics (may_fail)

### Real LLM Tests
- [x] Create tests/integration/test_phase11_reflection_real.py
- [x] Implement test_critique_quality with @pytest.mark.real_llm
- [x] Implement test_review_thoroughness with @pytest.mark.real_llm
- [x] Verify behavioral expectations with actual models
- [x] Keep token usage minimal (<100 per test)

## Phase 12: Ranking Agent

### BAML Functions Required
- [x] Implement GenerateComparisonReasoning BAML function
- [x] Add wrapper methods in BAMLWrapper
- [x] Update test mocks in conftest.py
- [x] Write tests for BAML functions

### Agent Structure
- [x] Create RankingAgent class
- [x] Implement Elo rating system
- [x] Write tests for Elo calculations

### Tournament System
- [x] Implement pairwise comparison (uses CompareHypotheses + GenerateComparisonReasoning)
- [x] Write tests for comparisons
- [x] Add multi-turn debates (uses GenerateComparisonReasoning)
- [x] Write tests for debates
- [x] Implement convergence detection
- [x] Write tests for convergence

### Phase 12 Integration Tests
- [x] Create tests/integration/test_phase12_ranking_agent.py
- [x] Implement test_ranking_agent_initialization
- [x] Implement test_elo_rating_calculations
- [x] Implement test_pairwise_comparison
- [x] Implement test_multi_turn_debates
- [x] Implement test_convergence_detection
- [x] Implement test_tournament_fairness
- [x] Implement test_ranking_stability
- [x] Implement test_large_scale_tournament (xpass - actually works)
- [x] Implement test_ranking_performance (xpass - actually works)

### Real LLM Tests
- [x] Create tests/integration/test_phase12_ranking_real.py
- [x] Implement test_comparison_reasoning with @pytest.mark.real_llm
- [x] Implement test_ranking_consistency with @pytest.mark.real_llm
- [x] Implement test_multi_turn_debate_quality with @pytest.mark.real_llm
- [x] Verify behavioral expectations with actual models
- [x] Keep token usage minimal (<200 per test)

## Phase 13: Evolution Agent

### BAML Functions Required
- [x] Implement EvolveHypothesis BAML function
- [x] Implement CrossoverHypotheses BAML function
- [x] Implement MutateHypothesis BAML function
- [x] Add wrapper methods in BAMLWrapper
- [x] Update test mocks in conftest.py
- [x] Write tests for BAML functions

### Agent Structure
- [x] Create EvolutionAgent class
- [x] Write tests for initialization

### Evolution Strategies
- [x] Implement enhancement strategy (uses EnhanceHypothesis + EvolveHypothesis)
- [x] Write tests for enhancement
- [x] Add combination strategy (uses CrossoverHypotheses)
- [x] Write tests for combination
- [x] Implement simplification strategy (uses EvolveHypothesis)
- [x] Write tests for simplification
- [x] Add paradigm shift strategy (uses MutateHypothesis)
- [x] Write tests for paradigm shifts

### Phase 13 Integration Tests
- [x] Create tests/integration/test_phase13_evolution_agent.py
- [x] Implement test_evolution_agent_initialization
- [x] Implement test_enhancement_strategy
- [x] Implement test_combination_strategy
- [x] Implement test_simplification_strategy
- [x] Implement test_paradigm_shift_strategy
- [x] Implement test_evolution_constraints
- [x] Implement test_hypothesis_lineage_tracking
- [x] Implement test_evolution_diversity (xpass - actually works)
- [x] Implement test_evolution_quality_metrics (xpass - actually works)

### Real LLM Tests
- [x] Create tests/integration/test_phase13_evolution_real.py
- [x] Implement test_enhancement_creativity with @pytest.mark.real_llm
- [x] Implement test_evolution_coherence with @pytest.mark.real_llm
- [x] Implement test_evolution_strategy_effectiveness with @pytest.mark.real_llm
- [x] Verify behavioral expectations with actual models (4 strategies: refine, combine, simplify, paradigm_shift)
- [x] Keep token usage minimal (<100 per test)

## Phase 14: Proximity Agent

**CRITICAL PREREQUISITE:** This phase uses embeddings (not LLM calls) for similarity calculation.

### Embedding Infrastructure (MUST DO FIRST)
- [x] Verify Argo supports embeddings endpoint (`/v1/embeddings`) - ✅ CONFIRMED WORKING
- [x] Create EmbeddingService class (src/llm/embedding_service.py)
  - [x] Implement `embed_hypothesis()` method (uses OpenAI text-embedding-3-small via Argo)
  - [x] Implement `cosine_similarity()` method (numpy math)
  - [x] Implement `batch_similarity()` method (parallel embedding generation)
  - [x] Add in-memory caching with Context Memory persistence
  - [x] Write unit tests for EmbeddingService
- [x] Update ArgoLLMProvider to support embeddings endpoint
  - [x] Add `get_embedding()` method (already supported via OpenAI-compatible API)
  - [x] Add batch embedding support (uses existing batch infrastructure)
  - [x] Write tests for embedding generation

### BAML Functions Required
- [x] Implement GenerateClusterSummary BAML function
  - NOTE: This is the ONLY LLM-based function - similarity uses embeddings
  - Token budget: <50 per cluster summary
- [x] Add wrapper method in BAMLWrapper
- [x] Update test mocks in conftest.py
- [x] Write tests for BAML function

### Agent Structure
- [x] Create ProximityAgent class
  - [x] Inject EmbeddingService dependency
  - [x] Inject BAMLWrapper for cluster summaries only
- [x] Write tests for initialization

### Similarity Calculation
- [x] Implement embedding-based similarity (uses EmbeddingService, NOT BAML)
- [x] Write tests for similarity
- [x] Add clustering logic (uses embeddings + GenerateClusterSummary for themes)
- [x] Write tests for clustering

### Phase 14 Integration Tests
- [x] Create tests/integration/test_phase14_embedding.py
- [x] Implement test_embedding_service_initialization
- [x] Implement test_semantic_similarity_calculation
- [x] Implement test_hypothesis_clustering
- [x] Implement test_embedding_caching
- [x] Implement test_batch_embedding_generation
- [x] Implement test_similarity_threshold_behavior
- [x] Implement test_cache_persistence

### Real LLM Tests
- [x] Create tests/integration/test_phase14_proximity_real.py
- [x] Implement test_cluster_theme_generation_quality with @pytest.mark.real_llm
- [x] Implement test_cluster_coherence_with_diverse_hypotheses with @pytest.mark.real_llm
- [x] Implement test_semantic_similarity_understanding with @pytest.mark.real_llm
- [x] Verify behavioral expectations with actual models (cluster theme generation quality)
- [x] Keep token usage minimal (<50 per test - primarily uses embeddings, not LLM)
- [x] Note: Proximity Agent uses embeddings for similarity calculation; LLM only for cluster summaries

## Phase 15: Meta-Review Agent

### BAML Functions Required
- [x] Implement SynthesizeFindings BAML function
- [x] Implement ExtractPatterns BAML function (enhanced version of existing ExtractResearchPatterns)
- [x] Implement GenerateInsights BAML function
- [x] Add wrapper methods in BAMLWrapper
- [x] Update test mocks in conftest.py
- [x] Write tests for BAML functions

### Agent Structure
- [x] Create MetaReviewAgent class
- [x] Write tests for initialization

### Synthesis Functions
- [x] Implement pattern extraction (uses ExtractPatterns)
- [x] Write tests for patterns
- [x] Add feedback generation (uses GenerateInsights)
- [x] Write tests for feedback
- [x] Implement research overview (uses SynthesizeFindings)
- [x] Write tests for overview

### Phase 15 Integration Tests
- [x] Create tests/integration/test_phase15_meta_review_agent.py
- [x] Implement test_meta_review_initialization
- [x] Implement test_pattern_extraction
- [x] Implement test_feedback_generation
- [x] Implement test_research_overview_synthesis
- [x] Implement test_meta_review_safety_audit
- [x] Implement test_cross_agent_pattern_detection
- [x] Implement test_meta_review_quality
- [x] Implement test_synthesis_performance
- [x] Implement test_full_research_cycle
- [x] Implement test_meta_review_synthesis

### Real LLM Tests
- [x] Create tests/integration/test_phase15_meta_review_real.py
- [x] Implement test_synthesis_quality with @pytest.mark.real_llm
- [x] Implement test_pattern_identification with @pytest.mark.real_llm
- [x] Implement test_cross_hypothesis_insights with @pytest.mark.real_llm
- [x] Verify behavioral expectations with actual models (synthesis across multiple reviews)
- [x] Keep token usage minimal (<150 per test - synthesizes multiple inputs)
- [x] Note: Meta-Review has highest resource allocation (40.0 compute, 600s timeout)

## Phase 16: Natural Language Interface (CLI and MCP)

**See**: specs-source/references/CLI-and-MCP/07-phase16-implementation-plan.md for detailed plan
**Specs**: 017-natural-language-interface.md, 017a-cli-interface.md, 017b-mcp-server.md, 017c-integration-architecture.md

### Phase 16a: Business Logic Layer (Shared Managers)

#### ResearchManager
- [x] Create src/managers/ directory
- [x] Create src/managers/research.py with ResearchManager class
- [x] Implement start_research() method (integrates with SupervisorAgent)
- [x] Implement get_research_status() method
- [x] Implement list_research_projects() method
- [x] Implement stop_research() method
- [x] Implement get_research_metrics() method
- [x] Write tests/unit/test_research_manager.py
- [x] Test start_research_creates_project
- [x] Test start_research_validates_goal
- [x] Test start_research_submits_tasks
- [x] Test get_research_status_returns_metrics
- [x] Test list_research_projects_filters_by_status
- [x] Test stop_research_terminates_tasks

#### HypothesisManager
- [x] Create src/managers/hypotheses.py with HypothesisManager class
- [x] Implement generate_hypotheses() method
- [x] Implement get_hypothesis() method
- [x] Implement list_hypotheses() method (with filters and sorting)
- [x] Implement evolve_hypothesis() method
- [x] Implement submit_custom_hypothesis() method
- [x] Write tests/unit/test_hypothesis_manager.py
- [x] Test generate_hypotheses_creates_tasks
- [x] Test get_hypothesis_retrieves_from_memory
- [x] Test list_hypotheses_applies_filters
- [x] Test list_hypotheses_sorts_by_elo
- [x] Test evolve_hypothesis_creates_evolution_task
- [x] Test submit_custom_hypothesis_validates_safety

#### ReviewManager
- [x] Create src/managers/review.py with ReviewManager class
- [x] Implement submit_review() method
- [x] Implement get_reviews() method
- [x] Implement get_review_statistics() method
- [x] Implement update_review() method
- [x] Write tests/unit/test_review_manager.py
- [x] Test submit_review_stores_in_memory
- [x] Test submit_review_updates_elo
- [x] Test get_reviews_retrieves_all_for_hypothesis
- [x] Test get_review_statistics_aggregates_ratings

#### RankingManager
- [x] Create src/managers/ranking.py with RankingManager class
- [x] Implement get_top_hypotheses() method
- [x] Implement run_tournament() method
- [x] Implement get_ranking_explanation() method
- [x] Implement compare_hypotheses() method
- [x] Write tests/unit/test_ranking_manager.py
- [x] Test get_top_hypotheses_sorts_by_elo
- [x] Test run_tournament_creates_matches
- [x] Test get_ranking_explanation_provides_reasoning
- [x] Test compare_hypotheses_shows_differences

### Phase 16b: CLI Interface (Typer)

#### Dependencies and Structure
- [x] Add typer, rich, httpx, pyjwt, pyyaml, jinja2 to pyproject.toml
- [x] Create src/cli/ directory structure
- [x] Create src/cli/commands/ subdirectory
- [x] Create src/cli/formatters/ subdirectory

#### CLI Entry Point
- [x] Create src/cli/main.py with Typer app
- [x] Add global options (--config, --format, --verbose)
- [x] Register subcommands (research, hypotheses, review, results)
- [x] Add CLI entry point to pyproject.toml scripts
- [x] Write tests/unit/test_cli_main.py

#### Research Commands
- [x] Create src/cli/commands/research.py
- [x] Implement research start command
- [x] Implement research status command
- [x] Implement research list command
- [x] Implement research stop command
- [x] Write tests/unit/test_cli_research_commands.py

#### Hypothesis Commands
- [x] Create src/cli/commands/hypotheses.py
- [x] Implement hypotheses generate command
- [x] Implement hypotheses list command
- [x] Implement hypotheses show command
- [x] Implement hypotheses evolve command
- [x] Implement hypotheses submit command (custom hypothesis)
- [x] Write tests/unit/test_cli_hypothesis_commands.py

#### Review Commands
- [x] Create src/cli/commands/review.py
- [x] Implement review submit command
- [x] Implement review list command
- [x] Implement review stats command
- [x] Write tests/unit/test_cli_review_commands.py

#### Results Commands
- [x] Create src/cli/commands/results.py
- [x] Implement results top command
- [x] Implement results export command
- [x] Implement results summary command
- [x] Write tests/unit/test_cli_results_commands.py

#### Output Formatters
- [x] Create src/cli/formatters/text.py with rich tables/panels
- [x] Create src/cli/formatters/json.py
- [x] Create src/cli/formatters/yaml.py
- [x] Create src/cli/formatters/template.py with Jinja2
- [x] Write tests/unit/test_cli_formatters.py
- [x] Test text_formatter_research_project
- [x] Test text_formatter_hypothesis_list
- [x] Test json_formatter_output
- [x] Test yaml_formatter_output
- [x] Test template_formatter_with_jinja2

#### Authentication
- [x] Create src/cli/auth.py with CLIAuthenticator class
- [x] Implement local_login() method
- [x] Implement oauth_login() method with PKCE
- [x] Implement get_current_token() method
- [x] Implement refresh_token() method
- [x] Write tests/unit/test_cli_auth.py
- [x] Test local_login_stores_user_id
- [x] Test oauth_login_pkce_flow
- [x] Test token_refresh

#### Configuration
- [x] Create src/cli/config.py with CLIConfig class
- [x] Implement load() method (from YAML)
- [x] Implement save() method (to YAML)
- [x] Add config validation
- [x] Write tests/unit/test_cli_config.py

### Phase 16c: MCP Server (FastMCP)

#### Dependencies and Structure
- [x] Add fastmcp dependency to pyproject.toml
- [x] Create src/mcp/ directory structure

#### MCP Server (Placeholder for Phase 16c)
- [x] Create src/mcp/server.py with FastMCP app (placeholder)
- [x] Configure OAuth 2.1 with PKCE (placeholder structure)
- [x] Register tools, resources, prompts (placeholder structure)
- [x] Add startup script scripts/start-mcp-server.sh

#### MCP Tools
- [x] Create src/mcp/tools.py
- [x] Implement start_research tool (research:write scope)
- [x] Implement generate_hypotheses tool (hypotheses:generate scope)
- [x] Implement list_hypotheses tool (hypotheses:read scope)
- [x] Implement evolve_hypothesis tool (hypotheses:generate scope)
- [x] Implement review_hypothesis tool (reviews:write scope)
- [x] Implement get_results tool (results:read scope)
- [x] Write tests/unit/test_mcp_tools.py
- [x] Test tools_require_authentication
- [x] Test tools_check_scopes

#### MCP Resources
- [x] Create src/mcp/resources.py
- [x] Implement research://projects/{id} resource
- [x] Implement hypothesis://{id} resource
- [x] Format resources as markdown
- [x] Write tests/unit/test_mcp_resources.py
- [x] Test research_project_resource
- [x] Test hypothesis_resource

#### MCP Prompts
- [x] Create src/mcp/prompts.py
- [x] Implement research_workflow prompt
- [x] Implement hypothesis_analysis prompt
- [x] Write tests/unit/test_mcp_prompts.py

#### MCP Authentication
- [x] Create src/mcp/auth.py with MCPAuthenticator class
- [x] Implement create_authorization_url() with PKCE
- [x] Implement exchange_code_for_token() method
- [x] Implement code verifier/challenge generation
- [x] Write tests/unit/test_mcp_auth.py
- [x] Test pkce_code_verifier_generation
- [x] Test pkce_code_challenge_generation

#### MCP Rate Limiting
- [x] Create src/mcp/rate_limiter.py with TokenBucketRateLimiter
- [x] Implement check_rate_limit() method
- [x] Add token refill logic
- [x] Write tests/unit/test_mcp_rate_limiter.py
- [x] Test rate_limiter_allows_within_limit
- [x] Test rate_limiter_blocks_over_limit

#### MCP Error Handling
- [x] Create src/mcp/errors.py with custom MCPError classes
- [x] Implement ResearchNotFoundError
- [x] Implement HypothesisNotFoundError
- [x] Implement RateLimitError
- [x] Implement InsufficientScopesError
- [x] Implement InvalidInputError
- [x] Write tests/unit/test_mcp_errors.py (23 tests passing)

### Phase 16d: Integration and Testing

#### CLI Integration Tests
- [x] Create tests/integration/test_phase16_cli.py
- [x] Implement test_cli_full_research_workflow
- [x] Implement test_cli_output_formats
- [x] Implement test_cli_authentication_flow
- [x] Implement test_cli_hypothesis_evolution_workflow
- [x] Implement test_cli_results_export
- [x] Implement test_cli_error_handling
- [x] Implement test_cli_verbose_mode
- [x] Note: Integration tests require full system (BAML, managers, agents)

#### MCP Integration Tests
- [x] Create tests/integration/test_phase16_mcp.py
- [x] Implement test_mcp_full_research_workflow
- [x] Implement test_mcp_resources_accessible
- [x] Implement test_mcp_authentication_flow

#### CLI-MCP Consistency Tests (CRITICAL)
- [x] Create tests/integration/test_phase16_integration.py
- [x] Implement test_cli_mcp_produce_identical_results
- [x] Implement test_shared_manager_layer
- [x] Implement test_concurrent_cli_mcp_access

#### Documentation
- [x] Create docs/cli-user-guide.md
- [x] Create docs/mcp-integration-guide.md
- [x] Create docs/api-reference.md
- [x] Add installation instructions
- [x] Add authentication setup guides
- [x] Add example workflows

## Phase 17: Integration and Polish

### System Integration
- [x] Create full system integration tests
- [x] Add end-to-end workflow tests
- [x] Implement monitoring dashboard (may_fail - placeholder for future)
- [x] Add performance benchmarks (may_fail - placeholder for future)

### Output Formatting
- [x] Implement NIH Specific Aims formatter
- [x] Write tests for formatting
- [x] Add export functionality
- [x] Write tests for export

### Documentation
- [x] Create user documentation
- [x] Add API documentation
- [x] Write deployment guide
- [x] Create example workflows

### Phase 17 Integration Tests
- [x] Create tests/integration/test_phase17_system_integration.py
- [x] Implement test_full_system_integration
- [x] Implement test_end_to_end_workflow
- [x] Implement test_output_formatting
- [x] Implement test_cross_component_safety_queue
- [x] Implement test_cross_component_memory_queue
- [x] Implement test_cross_component_llm_safety
- [x] Implement test_nih_specific_aims_formatting
- [x] Implement test_export_functionality
- [x] Implement test_monitoring_dashboard (may_fail - placeholder)
- [x] Implement test_performance_benchmarks (may_fail - placeholder)

## Phase 18: Final Validation ✅ COMPLETED

- [x] Run full system tests
- [x] Created comprehensive test suite validation
- [x] Performance testing infrastructure
- [x] Safety validation tests
- [x] User acceptance testing scenarios

### Phase 18 Integration Tests ✅ COMPLETED
- [x] Create tests/integration/test_phase18_final_validation.py (21 test methods)
- [x] Implement test_full_system_test_suite (3 tests)
- [x] Implement test_code_coverage_validation (2 tests)
- [x] Implement test_performance_validation (3 tests)
- [x] Implement test_safety_validation (3 tests)
- [x] Implement test_user_acceptance_scenarios (3 tests)
- [x] Implement test_deployment_readiness (3 tests)
- [x] Implement test_stress_testing (2 tests, marked may_fail)
- [x] Implement test_production_simulation (2 tests, marked may_fail)

**Validation Results:**
- Test file created with 21 comprehensive test methods
- Deployment readiness tests: PASSED
- Test categories: Full system, Coverage, Performance, Safety, UAT, Deployment
- Added `may_fail` marker to pytest configuration for optional stress tests
- Created validation scripts: scripts/phase18_validation_summary.sh
- System integrity checks: All critical files present
- Test infrastructure: Complete and functional

## Context Optimization (Phase 1)

### Core Configuration System
- [x] Create context optimization configuration system (context_optimization_config.py)
- [x] Implement environment variable loading with file overrides
- [x] Add conservative defaults (optimization disabled by default)
- [x] Write tests for configuration system

### Literature Context Optimization
- [x] Create Literature Context Scorer (research_context.py)
- [x] Implement domain-weighted relevance scoring
- [x] Add paper selection with confidence assessment
- [x] Write tests for literature optimization

### Memory Context Optimization
- [x] Create Memory Context Optimizer (memory_optimization.py)
- [x] Implement agent-specific memory selection strategies
- [x] Add temporal and relevance filtering
- [x] Write tests for memory optimization

### Output Validation System
- [x] Create Agent Output Validator (agent_validation.py)
- [x] Implement confidence assessment for optimized outputs
- [x] Add fallback logic for low-confidence results
- [x] Write tests for output validation

### Runtime Control
- [x] Create context optimization runtime control utilities (context_optimization_runtime.py)
- [x] Implement dynamic enable/disable mechanisms
- [x] Add metrics collection and effectiveness tracking
- [x] Write tests for runtime control

### Generation Agent Integration
- [x] Integrate context optimization into Generation Agent
- [x] Add backward compatibility for existing tests
- [x] Implement fallback to full context when needed
- [x] Run automated verification tests

## Notes

- Each checkbox represents an atomic, testable unit
- Tests must be written BEFORE implementation
- All tests must pass before moving to next item
- Coverage must remain ≥80% throughout
- Follow specs exactly for behavior
- Use BAML for all LLM interactions
- Implement safety checks at every level
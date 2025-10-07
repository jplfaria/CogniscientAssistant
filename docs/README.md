# Documentation Index

**AI Co-Scientist Documentation** - Navigate the complete documentation for the Cogniscient Assistant project.

---

## 🚀 Quick Start

Essential guides to get started with development:

- **[Environment Setup](environment-setup.md)** - Install dependencies and configure your development environment
- **[Argo Gateway Guide](argo-gateway-complete-guide.md)** - Complete setup guide for Argo LLM gateway proxy
- **[Real LLM Tests](real-llm-tests.md)** - How to run tests with actual LLM APIs
- **[Test Coverage Strategy](test-coverage-strategy.md)** - Testing philosophy and coverage requirements

---

## 🧠 Development Methodology

Process and workflow documentation:

- **[AI-Assisted Development Workflow](AI_ASSISTED_DEVELOPMENT_WORKFLOW.md)** - Complete workflow guide for Claude Code development loop
- **[Implementation Loop Improvements](methodology/IMPLEMENTATION_LOOP_IMPROVEMENTS.md)** - Phase 1 improvements to development loop process

---

## 🎯 Context Optimization (ACE-FCA)

Advanced Context Engineering - Focused Context Analytics:

### Core Guide
- **[ACE-FCA Context Optimization](ACE-FCA-CONTEXT-OPTIMIZATION.md)** - Complete user guide with Quick Start, configuration, and best practices

### Strategic Planning
- **[Strategic Decision Summary](ace-fca-plans/STRATEGIC-DECISION-SUMMARY.md)** - High-level ACE-FCA adoption decisions
- **[ACE-FCA Impact Analysis](ace-fca-plans/ACE-FCA-IMPACT-ANALYSIS.md)** - Token savings and performance analysis
- **[ACE-FCA Roadmap](ace-fca-plans/ACE-FCA-ROADMAP.md)** - Implementation phases and milestones
- **[Co-Scientist Context Engineering Plan](ace-fca-plans/co-scientist-context-engineering-plan.md)** - Detailed integration plan

---

## 🔧 BAML & LLM Integration

BAML (Behavioral AI Markup Language) documentation:

- **[BAML Testing Strategy](baml/BAML_TESTING_STRATEGY.md)** - Comprehensive guide to mocking and testing BAML functions
- **[BAML Mocking Guide](baml/BAML_MOCKING_GUIDE.md)** - Patterns for mocking BAML in tests
- **[Model Configuration](baml/MODEL_CONFIGURATION.md)** - LLM model setup and configuration
- **[Parallel Testing Guide](baml/PARALLEL_TESTING_GUIDE.md)** - Running BAML tests in parallel
- **[BAML Hot Reloading](development/baml-hot-reloading.md)** - Development workflow with automatic BAML regeneration

---

## 🏗️ Architecture & Design Decisions

### Technical Decisions
- **[Phase 9: Supervisor Analysis](decisions/phase9-supervisor-analysis.md)** - Supervisor Agent architecture and implementation approach
- **[Phase 14: Embedding Architecture](decisions/phase14-embedding-architecture.md)** - Decision to use embeddings (not LLM) for similarity calculation

### Architecture Decision Records (ADRs)
- **[ADR-001: Lightweight Safety System](architecture/decisions/ADR-001-lightweight-safety-system.md)** - Safety framework design decisions

---

## 📋 Specification Development

Documentation of the spec design process:

- **[Specification Development README](spec-development/README.md)** - Overview of cleanroom specification approach
- **[Cleanroom Experiment Plan](spec-development/CLEANROOM_EXPERIMENT_PLAN.md)** - Methodology for iterative spec development
- **[Specification Completeness Report](spec-development/SPECIFICATION_COMPLETENESS_REPORT.md)** - Analysis of spec coverage and quality
- **[Specs Assessment](spec-development/specs_assessment.md)** - Quality evaluation of specifications
- **[SPECS_CLAUDE.md](spec-development/SPECS_CLAUDE.md)** - Claude instructions for spec generation
- **[SPECS_PLAN.md](spec-development/SPECS_PLAN.md)** - Planning document for specification creation
- **[specs-prompt.md](spec-development/specs-prompt.md)** - Prompt templates for spec generation

---

## ✅ Validation & Test Results

Real LLM validation reports and test analysis:

### Phase Validation Summaries
- **[Phase A Summary](validation/phase-a-summary.md)** - Comprehensive Phase A validation: Schema fixes, BAML prompt enhancements, Phases 7/10/12 results
- **[Phase B Summary](validation/phase-b-summary.md)** - Phase B validation: Test expectations setup for Phases 13-15
- **[Final Real LLM Validation (Oct 4)](validation/real-llm-validation-final-oct4.md)** - Latest validation results: 16/17 tests passing (94%)

### Key Insights
Each validation document includes:
- Test results by phase
- Technical fixes applied
- BAML prompt engineering patterns
- Lessons learned
- Quality metrics

---

## 🔮 Future Plans

Planned enhancements and improvements:

- **[Multi-Provider API Plan](future-plans/MULTI_PROVIDER_API_PLAN.md)** - Design for supporting multiple LLM providers beyond Argo
- **[Workflow Protection Suggestions](future-plans/WORKFLOW_PROTECTION_SUGGESTIONS.md)** - Proposed safeguards for development process

---

## 📦 Archive

Historical documentation preserved for reference:

### ACE-FCA Planning History
- **[Planning History README](archive/ace-fca-planning-history/README.md)** - Overview of ACE-FCA planning evolution
- **2025-09-21 Initial Plans**: Early BAML compression and context relevance plans
- **2025-09-25 Comprehensive Plans**: Full ACE-FCA integration plans (Parts 1-4)

### Historical Technical Docs
- **[Argo Proxy Patch Documentation](archive/ARGO_PROXY_PATCH_DOCUMENTATION.md)**
- **[BAML and Model Integration Learnings](archive/BAML_AND_MODEL_INTEGRATION_LEARNINGS.md)**
- **[BAML Schemas](archive/BAML_SCHEMAS.md)**
- **[Checkpoint README](archive/CHECKPOINT_README.md)**
- **[Comprehensive Model Testing Plan](archive/COMPREHENSIVE_MODEL_TESTING_PLAN.md)**
- **[Context Optimization Toggle Design](archive/CONTEXT_OPTIMIZATION_TOGGLE_DESIGN.md)**
- **[Final Model Testing Summary](archive/FINAL_MODEL_TESTING_SUMMARY.md)**
- **[Implementation Rules](archive/IMPLEMENTATION_RULES.md)**
- **[Lightweight Safety Transition Plan](archive/LIGHTWEIGHT_SAFETY_TRANSITION_PLAN.md)**
- **[Model Requirements and Findings](archive/MODEL_REQUIREMENTS_AND_FINDINGS.md)**
- **[Next Steps Action Plan](archive/NEXT_STEPS_ACTION_PLAN.md)**
- **[Safety Implementation Approach](archive/SAFETY_IMPLEMENTATION_APPROACH.md)**
- **[Where to Look for Triggers](archive/WHERE_TO_LOOK_FOR_TRIGGERS.md)**

---

## 📊 Document Statistics

- **Total Documentation Files**: 50+ markdown files
- **Active Documentation**: ~35 files (excluding archive)
- **Documentation Categories**: 10 major sections
- **Archive Files**: 15+ historical documents preserved

---

## 🗺️ Navigation Tips

### By Role

**New Developer Getting Started:**
1. [Environment Setup](environment-setup.md)
2. [AI-Assisted Development Workflow](AI_ASSISTED_DEVELOPMENT_WORKFLOW.md)
3. [Test Coverage Strategy](test-coverage-strategy.md)

**Working with BAML:**
1. [BAML Testing Strategy](baml/BAML_TESTING_STRATEGY.md)
2. [BAML Hot Reloading](development/baml-hot-reloading.md)
3. [Model Configuration](baml/MODEL_CONFIGURATION.md)

**Implementing New Agents:**
1. [Phase-Specific Decisions](decisions/) - See architecture choices
2. [Implementation Loop Improvements](methodology/IMPLEMENTATION_LOOP_IMPROVEMENTS.md)
3. [Real LLM Tests](real-llm-tests.md)

**Understanding System Performance:**
1. [ACE-FCA Context Optimization](ACE-FCA-CONTEXT-OPTIMIZATION.md)
2. [ACE-FCA Impact Analysis](ace-fca-plans/ACE-FCA-IMPACT-ANALYSIS.md)
3. [Validation Reports](validation/)

### By Task

**Running Tests:**
- [Real LLM Tests](real-llm-tests.md)
- [Test Coverage Strategy](test-coverage-strategy.md)
- [BAML Testing Strategy](baml/BAML_TESTING_STRATEGY.md)

**Optimizing Context:**
- [ACE-FCA Context Optimization](ACE-FCA-CONTEXT-OPTIMIZATION.md) - Start here
- [Strategic Decision Summary](ace-fca-plans/STRATEGIC-DECISION-SUMMARY.md)
- [Context Engineering Plan](ace-fca-plans/co-scientist-context-engineering-plan.md)

**Debugging BAML Issues:**
- [BAML Testing Strategy](baml/BAML_TESTING_STRATEGY.md)
- [BAML Mocking Guide](baml/BAML_MOCKING_GUIDE.md)
- [Validation Reports](validation/) - See common fixes

**Understanding Design Decisions:**
- [Architecture Decisions](decisions/)
- [ADRs](architecture/decisions/)
- [Specification Development](spec-development/)

---

## 🔄 Keeping Documentation Updated

This documentation index is maintained as part of the project structure. When adding new documentation:

1. Place in appropriate subdirectory (`methodology/`, `validation/`, `decisions/`, etc.)
2. Update this README with a link in the relevant section
3. Use clear, descriptive filenames (kebab-case preferred)
4. Include date stamps for time-sensitive documents
5. Archive superseded documents rather than deleting

For questions or suggestions about documentation organization, see `docs/spec-development/` for how specifications are developed and maintained.

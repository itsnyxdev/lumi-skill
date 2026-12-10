# Feature Specification: Interactive Learning Engine (v0.3.0)

**Feature Branch**: `feat/v0.3.0-interactive-learning`  
**Created**: 2026-12-10  
**Status**: Approved  
**Source**: `LUMI.md` §5, §6, §20, §21, §26 (Phase 3)

## User Scenarios & Testing

### User Story 1 — Step-by-Step Interactive Learning (Priority: P1)
A learner invokes `/lumi-learn` with a topic, textbook, or notes.
- **Acceptance**:
  1. `commands/learn.md` and `workflows/interactive-learning.md` support Source-Based, Model-Based, and Hybrid modes without blurring source vs. supplementary knowledge.
  2. Lumi assesses current knowledge, identifies prerequisites, builds a structured learning path, teaches one lesson at a time, asks focused comprehension questions (one at a time, never overwhelming), and adapts based on answers.
  3. Misconception detection diagnoses *why* an answer is wrong rather than just giving the right answer.

### User Story 2 — Adaptive Concept Explanation (Priority: P1)
A learner invokes `/lumi-explain` for a difficult concept.
- **Acceptance**:
  1. `commands/explain.md` supports simpler, more technical, analogy-based (with explicit analogy limits), worked-example, and Feynman/teach-back explanations.
  2. `references/educational-methods.md` documents all 10 methodologies from `LUMI.md` §6.

# Grid07 AI Assignment

## Overview
This project implements a simplified cognitive AI loop including routing, content generation, and conversational defense.

## Phase 1: Persona Routing
- Implemented vector-style matching using keyword-based embeddings
- Used cosine similarity to route posts to relevant bots

## Phase 2: LangGraph Content Engine
- Built a 3-step pipeline:
  - Decide Topic
  - Web Search (mock tool)
  - Generate Post
- Ensured structured JSON output

## Phase 3: RAG + Prompt Injection Defense
- Constructed full conversation context (parent + history + reply)
- Added system-level guardrails to prevent prompt injection
- Bot maintains persona even under adversarial input

## Key Design Decisions
- Used lightweight embedding approach to avoid heavy dependencies
- Simulated LLM responses due to API constraints
- Focused on architecture and reasoning flow

## Prompt Injection Defense
The system explicitly enforces:
- Persona consistency
- Rejection of malicious instructions
- Context-aware argument continuation
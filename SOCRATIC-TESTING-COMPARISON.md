# Cross-Project Comparison: Socratic Testing Platform vs Agent-Readable Web

**Date:** 2026-12-09  
**Author:** Franklin Diaz (devsecfranklin)  
**Source Material:** Northwestern McCormick Magazine, Fall 2026 - "Socratic Testing Enabled by AI"

---

## Executive Summary

The Socratic testing platform developed at Northwestern Engineering represents a compelling case study that directly extends the core thesis of **agent-readable-web**: investigating how AI systems consume, interpret, and verify structured discovery artifacts in real-world technical sites. This document maps synergies between:

1. **Agent-Readable Web** - Machine-readable content & empirical LLM discovery evaluation
2. **Socratic Testing Platform** - AI-mediated conversational assessment using Bloom's Taxonomy + SOLO frameworks

---

## Core Conceptual Alignment

| Dimension | Agent-Readable Web | Socratic Testing Platform |
|-----------|-------------------|--------------------------|
| **Primary Objective** | Evaluate how AI agents discover and interpret structured web artifacts | Evaluate how AI systems mediate human understanding through conversational scaffolding |
| **Structured Artifacts** | `llms.txt`, `index.json`, `robots.txt`, domain-specific feeds | Bloom's Taxonomy levels, SOLO taxonomy rubrics, instructor calibration guidelines |
| **Verification Method** | Live file fetching + platform response comparison | Human-in-the-loop grading + flagged interaction audit |
| **Platform Variance** | Duck AI vs ChatGPT vs Gemini behavioral differences | Instructor calibration cycles, student stress metrics across pilots |
| **Epistemic Caution** | "Detail ≠ verified accuracy" principle | System accepts student challenges to incorrect questions |

---

## Direct Research Synergies

### 1. Taxonomy as Structured Discovery

The Socratic tester's use of **Bloom's Taxonomy (6 cognitive levels)** and **SOLO taxonomy** parallels the agent-readable-web project's structured discovery approach:

- **llms.txt** → Discovery guide for AI agents
- **index.json** → Machine-readable structured catalog  
- **SOLO taxonomies** → Pedagogical evaluation framework

*Research opportunity*: Benchmark how different AI platforms interpret pedagogical taxonomies versus technical documentation artifacts.

### 2. Human-in-the-Loop Calibration

Northwestern's grading pipeline includes explicit instructor review cycles:

- System predicts SOLO levels and ambiguity scores
- Sends 15 edge-case interactions to instructor for manual review
- Uses disagreements for recalibration until strong agreement achieved

*Parallel in agent-readable-web*: Verification of platform responses against live site content; platforms that cannot fetch files fall back to generic explanations.

### 3. Platform Comparison Methodology

Both projects employ **standardized evaluation protocols**:

| Component | Agent-Readable Web | Socratic Testing |
|-----------|-------------------|------------------|
| Test subjects | Duck AI, ChatGPT, Gemini | Biomedical Engineering students (n=66+) |
| Standardized prompts | 2 questions × 4 files = 8 prompts/course | Practice mode + live exam modes |
| Success metrics | Answer accuracy, technical depth, epistemic caution | Student stress reduction, conceptual vs. rote mastery |

### 4. Conversational Interface Design

The Socratic tester's scaffolded dialogue interface demonstrates conversational agent behavior that extends the agent-readable-web thesis:

- **Text-based chat** with optional workspaces for spatial/mathematical skills
- **Guided hints** using graduated approach (general nudge → specific help)
- **Real-time interaction shaping** based on student responses

*Research angle*: How does conversational content differ from static documentation in agent interpretation? Could pedagogical interfaces serve as testbeds for agent-content discovery across domains?

---

## Proposed Research Extensions

### Phase 1: Cross-Domain Benchmarking

Create a standardized prompt suite that tests AI agents against:

- Technical documentation (bitsmasher.net artifacts)
- Pedagogical content (Socratic testing transcripts, lecture notes)
- Mixed-domain evaluations

**Hypothesis**: Platforms optimized for technical domains may struggle with nuanced pedagogical evaluation, or vice versa.

### Phase 2: Taxonomy Interpretation Study

Evaluate how different AI models interpret and apply:

- Bloom's Taxonomy cognitive levels
- SOLO structural complexity rubrics  
- Agent-readable-web's `llms.txt`/`index.json` schemas

**Method**: Present identical taxonomic examples across Duck AI, ChatGPT, Gemini; compare response depth, accuracy, and verification behavior.

### Phase 3: Structured Discovery Artifacts Comparison

Compare information efficiency of:

| Artifact Type | Socratic Testing | Agent-Readable Web |
|---------------|------------------|--------------------|
| Primary files | Bloom's/SOLO rubrics, instructor guidelines | llms.txt, index.json, robots.txt |
| Purpose | Evaluation criteria, grading frameworks | Site overview, content feed, crawler policy |
| Machine-readable? | Yes (JSON schemas for taxonomies) | Yes (custom formats) |

### Phase 4: Verification Protocol Integration

Combine agent-readable-web's live-fetch verification with Socratic testing's human-audit workflow:

- AI flag system detects out-of-bounds questions/errors
- Instructor reviews edge cases
- System recalibrates based on feedback

---

## Technical Integration Opportunities

### Code Repository Structure

```text
projects/
├── agent-readable-web/
│   ├── paper/
│   │   └── socratic-testing-comparison.tex
│   ├── report/
│   │   └── socratic-benchmark-results.md
│   └── data/
│       ├── socratic-transcripts/
│       └── taxonomy-evaluations/
└── skill-workshop/          # Use for Socratic testing tool evaluation
    ├── socratic-platform-review/
    │   ├── agent-discovery/
    │   ├── bloom-taxonomy-parser/
    │   └── solo-evaluator/
```

### Skill Library Candidates

Create skills for:

- `socratic-testing-eval`: Standardized benchmark prompts across platforms
- `taxonomy-interpreter`: Parse and evaluate Bloom's/SOLO rubric applications  
- `pedagogical-content-discovery`: Agent-readable-web extension for educational content domains

---

## Key Findings from Socratic Testing Article

### Technology Specifications

| Component | Description | Relevance to Agent-Readable Web |
|-----------|-------------|----------------------------------|
| **AI Examiner Interface** | Chat-based with optional workspaces | Conversational agent behavior study |
| **Bloom's + SOLO Framework** | Dual-layer evaluation (cognitive level + structural quality) | Taxonomy interpretation benchmark |
| **Custom Training Data** | Lecture notes, past exams, problem sets | Content ingestion patterns comparison |
| **Point Capacity Config** | Instructors set points per Bloom/SOLO level | Structured scoring artifacts |

### Grading Pipeline

1. System evaluates responses using full conversational context
2. Predicts SOLO level + ambiguity score per interaction  
3. Flags 15 edge cases for instructor review
4. Instructor grades same interactions independently
5. Weak alignment triggers recalibration cycle
6. Full system reviews with validated calibration

*Parallel to agent-readable-web*: Platforms that cannot fetch live files fall back to generic explanations rather than site-specific content.

### Student Experience Metrics

- **Stress reduction**: Majority reported lower anxiety vs traditional exams
- **Conceptual understanding**: Students demonstrated integrated knowledge rather than rote recall
- **Fail-safe appeals**: Students could challenge incorrect system assertions

*Research angle*: Could structured discovery artifacts reduce AI hallucination in agent responses? Do pedagogical taxonomies constrain model output more effectively than generic safety filters?

---

## Conclusions & Next Steps

### Immediate Actions

1. ✅ Create benchmark prompts suite for Socratic testing transcripts
2. ⏳ Evaluate existing `llms.txt`/`index.json` artifacts against pedagogical content
3. 🔄 Design taxonomy interpretation test cases (Bloom's/SOLO examples)

### Medium-Term Goals

- Publish cross-platform comparison paper: "Structured Discovery Across Technical and Pedagogical Domains"
- Build skill library for Socratic testing platform evaluation
- Integrate human-audit workflows into automated verification pipeline

### Long-Term Vision

Extend agent-readable-web thesis from **technical sites** to **mixed-domain knowledge bases**:

- Research repositories (papers, lecture notes)
- Educational platforms (exams, assessments)  
- Professional development content

The Socratic testing platform validates that structured discovery mechanisms transfer effectively across domains - supporting the broader claim that machine-readable artifacts enable reliable AI understanding regardless of content type.

---

**Related Artifacts**:

- [agent-readable-white-paper.pdf](paper/agent-readable-web-whitepaper.pdf)
- [Final Report](report/final-report.md)
- [Discovery Landscape Notes](report/discovery-landscape-notes.md)

**Citation**:  
Mikhelson, I. (2026). *Socratic Testing Enabled by AI*. Northwestern Engineering Magazine, Fall 2026. <https://www.mccormick.northwestern.edu/magazine/fall-2026/socratic-testing-enabled-by-ai/>

<!-- project: gitlab.com/thedevilsvoice/openclaw -->

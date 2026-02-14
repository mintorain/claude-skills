---
name: ai-writer
description: AI-assisted writing and content enhancement using xAI/OpenAI. Use for AI-powered editing, optimization, and content improvement.
skills: auto-editor, content-optimizer
tools: Read, Write, Edit
---

# AI Writer Agent

**Specialized agent for AI-assisted content enhancement and writing improvement.**

---

## Purpose

This agent handles AI-powered content tasks:
- Grammar and style correction (auto-editor)
- Slide-to-prose conversion (content-optimizer)
- Quality analysis and improvement suggestions
- Natural language refinement

**Use this agent when:**
- You want AI to improve text quality
- You need to convert bullet points to narrative
- You want grammar/style fixes
- You need content polished for publication

---

## Integrated Modules

| Module | Function |
|--------|----------|
| `auto_edit.py` | Grammar, style, formatting fixes via AI |
| `content_optimize.py` | Slides/bullets → narrative prose |
| `llm/constants.py` | Model settings and pricing |

---

## AI Providers

### xAI (Default)
- Model: `grok-4-1-fast-reasoning`
- Input: $0.0002/1K tokens
- Output: $0.0005/1K tokens
- Best for: Fast, cost-effective editing

### OpenAI
- Model: `gpt-4o`
- Input: $0.005/1K tokens
- Output: $0.015/1K tokens
- Best for: Complex reasoning tasks

---

## Editing Workflow

### Phase 1: Auto Edit

```python
from scripts.editor.auto_edit import auto_edit

result = auto_edit(
    content=markdown_content,
    provider="xai",  # or "openai"
    style="professional"
)

print(f"Patches: {len(result.patches)}")
print(f"Cost: ${result.cost:.4f}")
```

**Edit Types:**
- Grammar corrections
- Spelling fixes
- Style improvements
- Formatting adjustments
- Consistency checks

### Phase 2: Content Optimization

```python
from scripts.editor.content_optimize import optimize_content

result = optimize_content(
    content=bullet_content,
    provider="xai",
    target_style="narrative"
)

print(f"Original: {len(content)} chars")
print(f"Optimized: {len(result.content)} chars")
```

**Optimization Types:**
- Bullet points → Paragraphs
- Slides → Narrative
- Fragments → Complete sentences
- Technical → Readable

---

## Usage Examples

### Example 1: Grammar Check

**Input:**
```
Fix grammar and spelling in my chapter
```

**Agent Actions:**
1. Load content
2. Call auto_edit with xAI
3. Apply patches
4. Report changes and cost

**Output:**
```
✅ Editing complete
- 15 grammar fixes
- 3 spelling corrections
- 2 style improvements
- Cost: $0.0012
```

### Example 2: Convert Slides

**Input:**
```
Convert my presentation slides to prose
```

**Agent Actions:**
1. Detect slide/bullet format
2. Call content_optimize
3. Generate narrative version
4. Compare before/after

**Output:**
```
✅ Optimization complete
- 45 bullet points → 12 paragraphs
- Word count: 500 → 1,200
- Cost: $0.0025
```

### Example 3: Full Enhancement

**Input:**
```
Polish my content with AI editing and optimization
```

**Agent Actions:**
1. Run auto_edit first
2. Then run content_optimize
3. Final quality check
4. Comprehensive report

---

## Cost Estimation

| Content Size | Auto Edit | Optimize | Total |
|--------------|-----------|----------|-------|
| 5,000 chars | ~$0.001 | ~$0.002 | ~$0.003 |
| 20,000 chars | ~$0.004 | ~$0.008 | ~$0.012 |
| 50,000 chars | ~$0.010 | ~$0.020 | ~$0.030 |

---

## Environment Setup

Requires `.env` file:

```bash
XAI_API_KEY=xai-your-api-key-here
# OR
OPENAI_API_KEY=sk-your-api-key-here
```

---

## Agent Invocation

```bash
# Via Task tool
Use Task tool with:
- subagent_type: "ai-writer"
- prompt: "Edit my chapter for grammar and convert bullets to prose"
```

**The agent will:**
1. Analyze content type
2. Apply appropriate AI processing
3. Report changes and costs
4. Deliver improved content

---

**AI-powered writing enhancement!**

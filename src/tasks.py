"""Task definitions for the Startup Idea Validator crew.

🔨 YOU BUILD THIS FILE (with the instructor).

A Task = a `description` (what to do) + an `expected_output` (the shape of the
answer) + the `agent` that owns it.

  • build_bull_task → ✅ DONE for you (your worked example)
  • build_bear_task → 🔨 TODO (Lab 2): mirror the bull task, but argue the opposite
  • build_memo_task → ✅ PROVIDED (the memo's structure is long, so it's given)

Stuck? Ask in your breakout room — we'll work through it together at the regroup.
"""
from crewai import Task, Agent

from . import todo_guard


def _idea_block(idea: str, customer: str, advantage: str, budget: str) -> str:
    lines = [f"**Idea:** {idea}"]
    if customer.strip():
        lines.append(f"**Target customer:** {customer}")
    if advantage.strip():
        lines.append(f"**Founder's unfair advantage:** {advantage}")
    if budget.strip():
        lines.append(f"**Budget tier:** {budget}")
    return "\n".join(lines)


def build_bull_task(
    agent: Agent, idea: str, customer: str, advantage: str, budget: str
) -> Task:
    """✅ WORKED EXAMPLE (read this in Lab 1) — the strongest evidence-backed case FOR the idea.

    In Lab 2 you'll mirror this to write the Bear task.
    """
    return Task(
        description=(
            f"Build the strongest evidence-backed BULL CASE for this startup idea.\n\n"
            f"{_idea_block(idea, customer, advantage, budget)}\n\n"
            f"Use the search and scrape tools to research:\n"
            f"1. Market size signals (any data you can find — even rough proxies).\n"
            f"2. Recent funding rounds or acquisitions in adjacent spaces (last 18 months).\n"
            f"3. Evidence of unmet customer demand (forum complaints, Reddit threads, "
            f"product reviews, search trends).\n"
            f"4. Comparable winners — companies in adjacent niches that prove the business "
            f"model can work.\n"
            f"5. Tailwinds — tech, regulatory, demographic, or cultural shifts that make NOW "
            f"the right time.\n\n"
            f"Be optimistic but rigorous. Cite every claim with a URL. If you cannot find "
            f"evidence for something, say so — do not fabricate."
        ),
        expected_output=(
            "A structured Markdown brief titled `# 🚀 Bull Case` with these sections:\n"
            "- **Top Reasons to Pursue** (3-5 bullets, each ending with a source link)\n"
            "- **Market Signals** (bulleted evidence with URLs)\n"
            "- **Tailwinds** (why now)\n"
            "- **Comparable Winners** (companies that prove the model)\n"
            "- **Customer Demand Evidence** (quotes/links from forums, reviews, search trends)\n"
            "- **Sources** (numbered list of all URLs)"
        ),
        agent=agent,
    )


def build_bear_task(
    agent: Agent, idea: str, customer: str, advantage: str, budget: str
) -> Task:
    """Build the strongest evidence-backed bear case, mirroring the bull task."""
    description = (
        f"Build the strongest evidence-backed BEAR CASE for this startup idea.\n\n"
        f"{_idea_block(idea, customer, advantage, budget)}\n\n"
        "Use the search and scrape tools to research:\n"
        "1. Incumbents and substitutes: existing competitors, free alternatives, "
        "switching costs, and barriers to differentiation or distribution.\n"
        "2. Failed predecessors: look for at least one comparable startup that shut "
        "down or pivoted. Verify what happened and explain whether its failure "
        "actually applies to this idea; if none can be verified, say so.\n"
        "3. Customer apathy: evidence of low willingness to pay, weak urgency, "
        "poor retention, or satisfaction with existing solutions.\n"
        "4. Unit economics: acquisition costs, pricing, margins, and delivery costs "
        "that could make the business unsustainable. Label estimates and assumptions "
        "explicitly; do not invent financial figures.\n"
        "5. Structural risks: regulatory, legal, trust, safety, operational, or "
        "platform dependencies relevant to this business.\n\n"
        "Prioritize risks for the stated customer, founder's advantage, and budget. "
        "Explain the mechanism by which each major risk could cause failure, and "
        "distinguish fixable problems from structural deal-breakers. Identify the "
        "riskiest assumption and a low-cost test with a measurable failure threshold; "
        "label proposed thresholds as hypotheses, not established facts.\n\n"
        "Be skeptical but fair. Cite every factual claim with a supporting URL, "
        "prefer primary sources, and distinguish evidence from inference. Missing "
        "evidence is not proof of failure: state research gaps and what evidence "
        "would weaken the bear case. Do not fabricate sources or quotes. "
        "Build the case against the idea; leave the final verdict to the Strategist."
    )
    expected_output = (
        "A structured Markdown brief titled `# 🔪 Bear Case` with these sections:\n"
        "- **Top Reasons It Could Fail** (3-5 prioritized bullets explaining the "
        "failure mechanism, each ending with a source link or an explicit "
        "unverified-assumption label)\n"
        "- **Incumbents & Substitutes** (competitors, alternatives, and barriers "
        "with supporting URLs)\n"
        "- **Failed Predecessors** (verified shutdowns or pivots, source links, "
        "and relevance to this idea; explicitly state if none were verified)\n"
        "- **Customer Apathy Evidence** (willingness to pay, urgency, and retention "
        "signals with quotes or links where available)\n"
        "- **Unit Economics & Structural Risks** (sourced facts separated from "
        "estimates, with fixable risks distinguished from deal-breakers)\n"
        "- **Riskiest Assumption & Validation Test** (one critical assumption, "
        "a low-cost experiment, and a proposed measurable failure threshold)\n"
        "- **Evidence Gaps & What Would Change the Assessment** (unknowns and "
        "evidence that would weaken the bear case)\n"
        "- **Sources** (numbered list of all cited URLs)"
    )

    todo_guard(
        description, expected_output,
        message=(
            "🔪 Lab 2 isn't finished yet — open src/tasks.py → build_bear_task and write the "
            "description + expected_output (mirror build_bull_task). See README → Lab 2."
        ),
    )

    return Task(
        description=description,
        expected_output=expected_output,
        agent=agent,
    )


def build_memo_task(
    agent: Agent,
    idea: str,
    customer: str,
    advantage: str,
    budget: str,
    context_tasks: list[Task],
) -> Task:
    """✅ PROVIDED — synthesize the bull + bear cases into the final memo.

    The context parameter carries earlier task results into this memo.
    Decide which results it needs when you wire the crew in Lab 3.
    """
    return Task(
        description=(
            f"Read the bull case and bear case in your context. Weigh the evidence. "
            f"Write the final Validation Memo for this founder.\n\n"
            f"{_idea_block(idea, customer, advantage, budget)}\n\n"
            f"The memo must be DECISION-GRADE — short, opinionated, and actionable. "
            f"Do not hedge. Pick a verdict. The goal is to help the founder learn fast, "
            f"not feel good. Preserve the most important source links from the briefs.\n\n"
            f"Required structure (use this exact Markdown skeleton):\n\n"
            f"# 🎯 Validation Memo: <one-line idea summary>\n\n"
            f"## Verdict\n"
            f"🟢 **Pursue** / 🟡 **Pivot** / 🔴 **Pass** — one-sentence reason.\n\n"
            f"## The Riskiest Assumption\n"
            f"The single belief that, if wrong, kills this. One paragraph.\n\n"
            f"## Top 3 Reasons to Pursue\n"
            f"1. ... [source](url)\n"
            f"2. ...\n"
            f"3. ...\n\n"
            f"## Top 3 Reasons It'll Fail\n"
            f"1. ... [source](url)\n"
            f"2. ...\n"
            f"3. ...\n\n"
            f"## 90-Day MVP Scope\n"
            f"The smallest, cheapest experiment that tests the riskiest assumption. "
            f"Bullet what to build, what to skip, what success looks like.\n\n"
            f"## Kill Criteria\n"
            f"Specific, measurable signals that should make the founder stop. "
            f"e.g. '<5% of waitlist converts to paid in 30 days'.\n\n"
            f"## Key Sources\n"
            f"Numbered list of the 5-8 most important URLs from both briefs."
        ),
        expected_output=(
            "A complete Markdown memo following the exact skeleton above. "
            "Output the Markdown directly — no surrounding code fences, no preamble, "
            "no 'Here is the memo:' intro."
        ),
        agent=agent,
        context=context_tasks,
    )

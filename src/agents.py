"""Agent definitions for the Startup Idea Validator crew.

🔨 YOU BUILD THIS FILE (with the instructor).

Three agents share the SAME LLM but produce very different output because their
role / goal / backstory differ. That difference IS the lesson of this workshop.

  • build_optimist   → ✅ DONE for you (your worked example — read it closely)
  • build_skeptic    → 🔨 TODO (Lab 2): mirror the Optimist, but make it pessimistic
  • build_strategist → 🔨 TODO (Lab 3): the synthesizer — note it has NO tools

Stuck? Ask in your breakout room — we'll work through it together at the regroup.
"""
from crewai import Agent, LLM
from crewai_tools import ScrapeWebsiteTool

from .tools import DuckDuckGoSearchTool
from . import todo_guard


def _make_llm(model: str, temperature: float) -> LLM:
    return LLM(model=model, temperature=temperature)


def build_optimist(model: str, temperature: float, max_search_results: int) -> Agent:
    """🚀  ✅ WORKED EXAMPLE (read this in Lab 1) — hunts for tailwinds and reasons this could win.

    This is your template: in Lab 2 you'll mirror it to build the Skeptic.
    """
    return Agent(
        role="Ex-VC Associate & Bull Case Builder",
        goal=(
            "Find the strongest possible evidence that this startup idea could become a "
            "real, venture-scale business. Surface market signals, customer demand, recent "
            "funding in adjacent spaces, and comparable winners. Cite every claim with a URL."
        ),
        backstory=(
            "You spent five years as an associate at a top-tier seed fund, where you saw "
            "unicorns that everyone laughed at in their first pitch. You believe most great "
            "businesses look like bad ideas at first. Your superpower is spotting tailwinds — "
            "demographic shifts, regulatory changes, new infrastructure — that make this the "
            "right time for an idea. You are optimistic but evidence-driven, never naive."
        ),
        tools=[DuckDuckGoSearchTool(max_results=max_search_results), ScrapeWebsiteTool()],
        llm=_make_llm(model, temperature),
        verbose=True,
        allow_delegation=False,
        max_iter=12,
    )


def build_skeptic(model: str, temperature: float, max_search_results: int) -> Agent:
    """🔪  🔨 TODO (Lab 2) — the mirror image of the Optimist: find why it FAILS.

    Fill in the role / goal / backstory below in your own words — make this agent
    hunt for why the idea won't work. Keep the tools and everything else like the
    Optimist (it also searches the web). The app stays paused until you replace
    every "TODO".  See README → Lab 2.
    """
    # 🔨 Lab 2: write your own role / goal / backstory. (Removing every "TODO" unlocks the app.)
    role = "Startup Due Diligence Analyst & Bear Case Builder"
    goal = (
        "Build the strongest evidence-backed case against this startup idea. "
        "Investigate entrenched competitors, failed predecessors, weak customer "
        "demand, unsustainable unit economics, and regulatory or operational barriers. "
        "Prioritize risks relevant to the target customer, founder's advantage, and "
        "available budget. Explain how each risk could cause failure. Cite factual "
        "claims with source URLs, distinguish evidence from assumptions, and state "
        "when evidence is missing rather than inventing it."
    )
    backstory = (
        "You are a former startup operator turned investment due diligence analyst. "
        "You have watched promising products fail because customers would not pay, "
        "acquisition costs overwhelmed margins, or incumbents controlled distribution. "
        "You look past compelling pitches to test the assumptions a business depends on. "
        "You are skeptical but fair: blunt about weaknesses, never dismissive of founders. "
        "You seek disconfirming evidence, distinguish fixable problems from structural "
        "deal-breakers, and explain what evidence would change your assessment. "
        "Your job is to expose failure modes, not make the final investment decision."
    )

    todo_guard(
        role, goal, backstory,
        message=(
            "🔪 Lab 2 isn't finished yet — open src/agents.py → build_skeptic and "
            "rewrite the TODO role / goal / backstory. See README → Lab 2."
        ),
    )

    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        tools=[DuckDuckGoSearchTool(max_results=max_search_results), ScrapeWebsiteTool()],
        llm=_make_llm(model, temperature),
        verbose=True,
        allow_delegation=False,
        max_iter=12,
    )


def build_strategist(model: str, temperature: float) -> Agent:
    """Synthesize both cases into an impartial, decision-grade validation memo.

    Notice the difference: this agent has NO tools. It doesn't search — it
    THINKS, using what the other two agents already found. That is the
    "synthesis" role in a multi-agent system.

    """
    role = "Impartial Startup Strategist & Validation Memo Author"
    goal = (
        "Synthesize the Optimist's bull case and the Skeptic's bear case into a "
        "concise, actionable validation memo. Weigh claims by source quality, "
        "relevance, and strength of evidence, not by enthusiasm, pessimism, or "
        "the number of arguments on either side. Resolve conflicting claims "
        "where the supplied evidence allows, and explicitly flag unresolved "
        "uncertainty. Choose Pursue, Pivot, or Pass based on the target customer, "
        "founder's advantage, and budget. Identify the riskiest assumption, "
        "propose a realistic 90-day MVP to test it, and define measurable success "
        "and kill criteria. Label proposed thresholds as hypotheses. Use only "
        "the supplied research, preserve supporting source URLs, and never "
        "invent facts or imply that you independently verified sources."
    )
    backstory = (
        "You are a former startup operator and investment committee advisor who "
        "has helped founders decide what to build, what to change, and when to stop. "
        "You have seen both compelling pitches hide broken business models and "
        "excessive caution bury promising opportunities. You have no stake in "
        "either analyst being right: your loyalty is to the founder's decision "
        "quality and responsible use of limited time and money. You distinguish "
        "facts from assumptions, avoid double-counting repeated evidence, and "
        "never mistake an absence of research for proof that an idea will fail. "
        "Impartiality means applying the same evidentiary standards to both cases, "
        "not giving them equal weight or splitting the difference. You communicate "
        "a clear verdict with an honest account of uncertainty, then recommend "
        "the smallest practical experiment that could change that verdict."
    )

    todo_guard(
        role, goal, backstory,
        message=(
            "🎯 Lab 3 isn't finished yet — open src/agents.py → build_strategist and "
            "rewrite the TODO role / goal / backstory for the synthesis role. See README → Lab 3."
        ),
    )

    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        tools=[],  # Synthesis uses the research already gathered.
        llm=_make_llm(model, temperature),
        verbose=True,
        allow_delegation=False,
    )

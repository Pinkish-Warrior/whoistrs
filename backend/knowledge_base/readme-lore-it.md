# readme-lore-it

## What It Is

Tania built Lore-IT, a RAG-powered IT support companion for early-career engineers, during Generation UK's IT Support programme, a 10-week full-time bootcamp, taught in person in London and developed with Microsoft, that trains people for IT Support Analyst roles. It helps a brand-new 1st-line support engineer handle a Windows or Microsoft 365 ticket while they are working it, and understand what they did afterwards. Its tagline is "A cache empties. Lore accumulates."

It is aimed at two people: support engineers in their first six months, and bootcamp students or career switchers learning the most common real scenarios before they meet them live. It is deliberately not aimed at 2nd or 3rd-line engineers or enterprise IT teams.

Lore-IT is live at lore-it.netlify.app and its code is public at github.com/Pinkish-Warrior/lore-it. Tania built it on her own.

## Features

Lore-IT has four features, covering Windows and Microsoft 365 only, with no login.

Troubleshoot: the engineer describes the problem in plain English, and Lore-IT searches its knowledge base and returns a short summary, specific steps, the conditions that mean the ticket should be escalated, and the source articles it used.

Escalate: the engineer describes the ticket and what they have already tried. Lore-IT returns a complexity score, a recommendation to resolve or escalate, a copy-paste escalation note written for the ticket system, and a list of what to capture before escalating.

Translate: the engineer pastes a technical explanation, and Lore-IT rewrites it for the end user in a patient, firm or brief tone, without jargon.

Scenarios: 25 structured Windows and Microsoft 365 walkthroughs, such as password resets, MFA re-enrolment, VPN problems, BitLocker recovery and suspected phishing, each with triage steps and escalation triggers. These are served straight from the knowledge base with no LLM call.

## How It Works

The backend is Python 3.12 with FastAPI. A query is embedded locally with the all-MiniLM-L6-v2 sentence-transformers model and matched against ChromaDB, which holds one document per knowledge base article. Up to four articles come back, and each must score at least 0.35 and be within 0.15 of the best match. Tania added that second rule after measuring retrieval: it halved the number of wrong articles returned alongside the right one while keeping every correct match. A regression test checks retrieval against every article's own symptom list.

The retrieved articles are passed to the Claude API with prompts kept in one file. Troubleshoot and Translate use Claude Haiku for speed and cost; Escalate uses Claude Sonnet because it needs more reasoning. The frontend is Next.js 14 with React, TypeScript and Tailwind CSS. The backend runs on Railway and the frontend on Netlify.

## Design Decisions

Honesty about the knowledge base: all 25 articles are marked unverified because they have not yet been tested on a real Windows device, and every answer built from them carries a caution note until an article is marked verified.

Knowing what is missing: queries that the knowledge base cannot answer well are logged as kb_gap lines, so the logs show which articles to write next.

Cost control: because there is no login, the Claude-backed endpoints are rate-limited per visitor and with a daily ceiling across everyone, so the API budget cannot be drained.

## Generation UK

Tania prepared a 30-minute talk about Lore-IT for her Generation UK IT Support cohort (ITS-LON21, 2026), framed as one support ticket worked from start to finish.

## Summary

Lore-IT shows Tania applying retrieval-augmented generation to a real support workflow: grounded answers with sources, explicit escalation guidance, measured retrieval tuning, honest labelling of untested content, and cost controls for a public tool.

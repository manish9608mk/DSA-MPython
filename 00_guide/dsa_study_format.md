# DSA-MPython — agreed study format

Use the Arrays chapter as the standard for future chapters, unless the learner requests a change.

## Concepts
Start with a 00 beginner notebook explaining the data structure, Python-specific differences, syntax, memory, operations and basic drills. Use simple English, short Hinglish where helpful, practical examples, diagrams, executable code, dry runs and complexity reasoning. Organize by pattern; avoid excessive repetition. End with a detailed revision cheat sheet.

## Questions
Use small notebooks (normally 2–5 questions each), grouped by pattern. Each question has:
1. Problem Understanding & Clarifying Questions: task, example, input assumptions, 2–3 interviewer questions.
2. Approach 1: Brute Force (Basic Idea): intuition, time/space complexity, short verbal explanation.
3. Approach 2: Better Approach (If applicable): meaningful improvement and trade-offs, no invented intermediate method.
4. Approach 3: Optimal Approach (Best Solution): pattern, correctness invariant, dry run, exact complexity, alternative trade-offs. All meaningful implementations are numbered and included in one executable Python cell, with shared edge-case assertions. Distinguish fastest asymptotic method from the practical interview choice.
5. Interview Pitch (Ready-to-Speak Script): exactly one natural simple English paragraph explaining baseline, improvement, chosen algorithm and complexity. No nested headings or multiple speaking stages.

## Roadmap and quality
Provide concept study order, must-do questions, strengthening questions, prerequisite-based questions, links and a full practice checklist. Explain why each pattern works; prioritize independently solving unfamiliar questions rather than memorizing all code. Verify notebook structure, links, question coverage and changed files. Run Python tests when possible; never claim runtime success without execution. Preserve unrelated chapters. Commit to GitHub after verification. Local VS Code sync requires a clean working tree and git pull --ff-only origin main.

Examples: [Arrays](../01_foundations/02_arrays/README.md) and [Strings](../01_foundations/03_strings/README.md).

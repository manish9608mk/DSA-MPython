# DSA-MPython — chapter writing and study standard

The [Arrays](../01_foundations/02_arrays/README.md) and [Strings](../01_foundations/03_strings/README.md) chapters are reference layouts. Preserve their useful pedagogy, not accidental mistakes. Python 3.10+ is the baseline; label later-version or third-party APIs and provide a compatible alternative when feasible.

## 1. Concept notebooks

Begin with a numbered beginner notebook (or the chapter's established numbering), followed by focused pattern notebooks and a revision sheet. Introduce prerequisites, vocabulary, data model, Python syntax and operations, diagrams, small examples, dry runs, invariants, complexity and common mistakes. Use simple English and short Hinglish where useful. Keep examples original or appropriately referenced. A learner must be able to execute a notebook from a fresh kernel, with imports and setup clearly supplied.

## 2. Question notebooks

Normally group two to five related exercises. For each:

1. Problem understanding: independently paraphrase the task, link the source, state constraints, input/output, assumptions and edge cases; add two or three relevant clarifying questions.
2. Baseline: explain a correct straightforward algorithm, why it works, complexity, and when it is sufficient.
3. Improvement if meaningful: identify repeated work, show the new invariant and trade-offs. Do not invent an intermediate method merely to fill a template.
4. Chosen approach: give the best justified practical method for the stated constraints. Use “optimal” only with a justified lower bound or optimality proof; distinguish expected, worst-case and amortized bounds. Include proof, dry run, implementation and complexity.
5. Executable code: provide clearly named implementations in one self-contained cell when practical; use separate cells if that improves readability. Preserve equivalent input contracts, avoid unintended mutation, and test every implementation.
6. Interview pitch: one natural concise paragraph explaining baseline, improvement, invariant and complexity. Do not force memorized wording.

## 3. Complexity and correctness

State variables and units; include preprocessing, sorting, copying, repeated queries, output size, recursion stack and auxiliary memory. Use [Python complexity reference](Python_Complexity_Reference.md) and [pattern cheat sheet](pattern_cheatsheet_guide.md). Explain why greedy discards are safe, why DP state is sufficient and why graph visitation matches the cost model. Complexity arithmetic is not a correctness proof.

## 4. Testing and review

Follow [DSA testing standard](DSA_Testing_Standard.md). Use deterministic cases, boundary/negative/duplicate tests when permitted, regression tests and small seeded differential tests against a trusted baseline. Check mutation contracts. For alternative valid outputs, test validity rather than arbitrary exact ordering. Report runtime results only after executing the relevant code with the recorded interpreter, environment and commit; a passing sample does not prove general correctness.

## 5. Roadmap and navigation

Provide prerequisite order, must-do and strengthening questions, actual chapter links and a checklist. Prefer independent mixed practice over memorizing solutions. Record attempts in the [practice tracker](PRACTICE_TRACKER.md). Link to the [interview handbook](Interview_Guide_Corrected.md) for non-DSA preparation.

## 6. Publication checklist

- [ ] All constraints, assumptions, references and examples are correct.
- [ ] Every meaningful method has a correctness argument, complexity and compatible executable code.
- [ ] Tests cover legal boundaries and regressions; any unexecuted checks are labeled.
- [ ] Markdown tables, relative links, notebook ordering and imports are consistent.
- [ ] No secrets, private data, fabricated results or irrelevant files are included.
- [ ] Review the diff; preserve unrelated chapters and existing local work.
- [ ] Commit only the intended files after verification. To sync a clean local main branch, run git pull --ff-only origin main; if local changes or diverging history exist, inspect before merging.

See the [guide index](README.md) for the maintained documentation hierarchy.

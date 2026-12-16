# Software Engineering and AI Career Interview Preparation Guide

**Audience:** Final-year Computer Science students and early-career software engineers  
**Last revised:** 16 December 2026  
**Purpose:** Prepare for graduate, internship and entry-level technical roles, with optional specialisation paths in Cloud/DevOps, AI Engineering and Machine Learning Engineering.

> **Important:** This is a practical preparation guide, not a promise of selection. There is no single interview process or universally correct preparation timeline. Requirements vary by company, team, job level, country and hiring cycle. The job description, recruiter instructions and assessment invitation for the exact role always take priority over this guide.

## Contents

- [1. What a technical hiring process can look like](#section-1)
- [2. Amazon preparation: distinguish the exact role](#section-2)
- [3. Online assessment strategy](#section-3)
- [4. How to solve a coding problem in a live interview](#section-4)
- [5. Behavioral interviews: use STAR and be specific](#section-5)
- [6. Debugging, code reading and practical engineering](#section-6)
- [7. Using AI tools responsibly while preparing](#section-7)
- [8. Resume, GitHub and project portfolio](#section-8)
- [9. Core Computer Science subjects for entry-level interviews](#section-9)
- [10. DSA interview handbook: from recognition to proof](#section-10)
- [11. Python interview preparation](#section-11)
- [12. OOP and low-level design (LLD)](#section-12)
- [13. DBMS and practical SQL](#section-13)
- [14. Operating systems and computer networks](#section-14)
- [15. Backend software engineering roadmap](#section-15)
- [16. High-level system design (HLD)](#section-16)
- [17. Practical engineering, security and testing interview drills](#section-17)
- [18. Specialisation interview practice bank](#section-18)
- [19. Mock interviews, revision paths and readiness rubric](#section-19)
- [20. A realistic 30-day interview preparation sprint](#section-20)
- [21. Study habits that improve preparation quality](#section-21)
- [22. Cloud, DevOps, Platform Engineering and SRE](#section-22)
- [23. AI Engineer / Generative AI Application Engineer](#section-23)
- [24. Machine Learning Engineer](#section-24)
- [25. Choosing a primary career track](#section-25)
- [26. Job search and application strategy](#section-26)
- [27. Revision: speak, write and demonstrate](#section-27)
- [28. Common preparation mistakes to avoid](#section-28)
- [29. Recommended learning resources](#section-29)
- [30. Final action checklist](#section-30)

**Quick start:** [DSA pattern cheat sheet](pattern_cheatsheet_guide.md) · [technical practice](#section-10) · [backend](#section-15) · [mock and readiness plans](#section-19).

## How to use this guide

Do not try to master every topic in this document at once. Build a common foundation first, choose one primary role family, and add a secondary specialisation only when your foundation is reliable.

For a final-year CSE student, a sensible order is:

1. **Common foundation:** one programming language, DSA, OOP, DBMS/SQL, OS, computer networks, Git and testing.
2. **Employable engineering skills:** backend development, APIs, databases, debugging, deployment and one or two substantial projects.
3. **One primary specialisation:** for example Backend + AI Engineering, Cloud/DevOps, or ML Engineering.
4. **Interview and job search:** resume, project explanations, behavioral examples, mock interviews and consistent applications.

A useful starting direction when you already have Python/backend project experience is **Backend Development + AI application engineering**, with cloud and DevOps skills as a supporting layer. This is a recommendation to investigate, not a guarantee that these roles are easier to get. Choose based on the actual work you enjoy, your current evidence of skill and the jobs available to you.

---

<a id="section-1"></a>

## 1. What a technical hiring process can look like

There is no fixed sequence. A company may use only two stages or several. An internship, graduate role, startup role and experienced-hire role can have very different processes.

| Stage | What may happen | How to prepare |
|---|---|---|
| Application and resume screening | A recruiter or hiring team checks eligibility, experience, skills and relevance. Some companies use screening software. | Use a readable resume, truthful skills, relevant projects and working links. Match the job description without copying it. |
| Online assessment (OA) | Coding questions, MCQs, SQL, debugging, work-style questions, a simulation or a combination. | Practise timed questions in the likely language and assessment environment. Read the instructions before starting. |
| Recruiter or technical screen | A conversation about your background, one or more coding questions, SQL, debugging or fundamentals. | Prepare a clear introduction, project summaries and a repeatable problem-solving method. |
| Technical interviews | DSA, language fundamentals, OOP, DBMS, OS, networking, practical coding, project deep-dives or role-specific tasks. | Practise explaining trade-offs, writing correct code and testing it. Review the actual role requirements. |
| System or design discussion | More common for some software, platform and experienced roles; the depth varies for graduate roles. | Learn basic API, database, caching, reliability and component-design concepts. Do not over-prepare senior-level distributed systems unless the role asks for them. |
| Behavioral interview | Examples of teamwork, ownership, conflict, learning, failures and decision-making. | Prepare specific, truthful examples using STAR. |
| Take-home task or practical exercise | A small application, debugging task, code review, data exercise or design assignment. | Clarify scope, submit tested work, document trade-offs and follow any stated AI/tool policy. |
| Final decision and checks | References, eligibility, background checks, offer discussion or rejection. | Respond professionally and keep applying until you have an accepted offer. |

**Do not assume** that every online assessment lasts 60–120 minutes, contains two or three coding questions, or includes a behavioral section. Those are possible formats, not universal rules. The actual invitation is the source of truth.

### Before any assessment or interview

- Read the full job description and identify the required language, skills, eligibility and location.
- Read the assessment email carefully: duration, deadline, allowed languages, permitted tools, webcam/proctoring rules and whether external resources are allowed.
- Test your laptop, internet connection, editor and power supply where applicable.
- Know the exact time zone and deadline. Do not start close to the deadline.
- Ask the recruiter for clarification when an instruction is genuinely unclear.

---

<a id="section-2"></a>

## 2. Amazon preparation: distinguish the exact role

Amazon has multiple job families and hiring processes. Do not treat an **SDE Intern**, **Programmer Analyst Intern**, **Support Engineer**, **Data Engineer** or other job title as interchangeable.

### 2.1 Programmer Analyst Intern – India

The Amazon **Programmer Analyst Intern – 2027** listing reviewed on 25 November 2026 (not accessible during the 16 December revision) described work involving applications and internal tools, service integrations, migrations, troubleshooting, automation and collaboration with business and technical teams. The previously recorded requirements included:

- Computer Science or a related degree, with emphasis on data structures, algorithms, problem-solving and coding.
- Ability to write clean code for basic data-structure and algorithm problems in at least one programming or scripting language.
- Experience building software through internships, course projects, hackathons or personal projects.
- Ability to read code, debug issues and troubleshoot application-level problems.
- Awareness of software-engineering practices such as testing, version control, documentation, build, deployment and operations.
- Preferred exposure to web services, schedulers, workflows, state machines, multithreading, networking protocols and AWS services such as S3, DynamoDB and EC2.

The previously reviewed listing named Java as preferred while also mentioning other programming and scripting languages. Follow the language requirements in the exact requisition and assessment invitation; do not switch languages at the last minute just because a candidate online recommended it.

**Practical preparation for this role:**

1. Be able to solve basic and medium-level DSA problems in one language you can use fluently.
2. Revise OOP, databases, SQL, operating-system basics, networking and debugging.
3. Be ready to explain one or two real projects in depth: architecture, your individual contribution, decisions, bugs, testing and limitations.
4. Understand REST APIs, HTTP, JSON, authentication basics and how services communicate.
5. Learn what S3, EC2 and DynamoDB do at a conceptual and practical introductory level if AWS is mentioned in the job description.
6. Prepare examples of collaboration, learning, taking responsibility and handling a problem.

The listing can be edited, closed or replaced. Re-open the live requisition for the role you actually applied to and check its location, eligibility, dates and requirements.

### 2.2 Do not copy the SDE Intern assessment format onto another role

Amazon publishes a separate preparation page for **university SDE** online assessments. That page describes an SDE internship assessment of approximately 90 minutes, including a coding assessment, a work-styles assessment and a feedback survey. It also describes a different process for full-time SDE roles.

That information is useful if you are applying to the corresponding SDE role. It is **not proof** that a Programmer Analyst Intern assessment has the same structure or duration. Use the assessment email for your own application.

### 2.3 Amazon Leadership Principles and behavioral interviews

Amazon publishes Leadership Principles and uses them as part of its interview guidance. Review the current official list before the interview rather than relying on an old copied list. Examples include:

- Customer Obsession
- Ownership
- Invent and Simplify
- Are Right, A Lot
- Learn and Be Curious
- Hire and Develop the Best
- Insist on the Highest Standards
- Think Big
- Bias for Action
- Frugality
- Earn Trust
- Dive Deep
- Have Backbone; Disagree and Commit
- Deliver Results
- Strive to be Earth's Best Employer
- Success and Scale Bring Broad Responsibility

Prepare **six to eight genuine stories** from projects, college, internships, volunteering or teamwork. A story may demonstrate more than one principle, but do not force every answer to fit every principle.

For each story, know the context, your responsibility, the options you considered, the action you personally took, the result, what you learned and what you would change. Use numbers only when you measured or can defensibly explain them.

**Official Amazon references:**

- [Programmer Analyst Intern – 2027 listing](https://www.amazon.jobs/en/jobs/10506542/programmer-analyst-intern-2027)
- [Online assessment preparation for university SDE roles](https://www.amazon.jobs/content/en/how-we-hire/university/sde-oa)
- [Software development interview topics](https://amazon.jobs/content/en-gb/how-we-hire/interview-prep/software-development-topics)
- [Amazon interview loop](https://amazon.jobs/content/en/how-we-hire/interview-loop)
- [Amazon Leadership Principles](https://www.amazon.jobs/content/en/our-workplace/leadership-principles)

---

<a id="section-3"></a>

## 3. Online assessment strategy

An OA may be automatically scored, manually reviewed or use both. Some platforms award partial credit; some do not expose how scoring works. Never assume that a brute-force solution will receive partial marks, but do submit the best correct, well-tested solution you can within the rules and time.

### 3.1 Before coding

1. Read the statement carefully. Identify the input, output, constraints and exact definition of a valid answer.
2. Check all examples and look for edge cases that the examples do not cover.
3. Determine whether the input can contain duplicates, negative values, empty collections, large values or repeated queries.
4. Choose a data structure and algorithm that fit the constraints.
5. Estimate time and space complexity before implementation.

### 3.2 Time management

Do not divide time equally by default. A problem that is nearly solved may deserve a few more minutes; a problem that is far beyond your current approach may need a strategic pause.

A practical method is:

- Spend the first few minutes understanding all questions if the platform allows you to navigate between them.
- Start with a problem you can solve confidently, unless the assessment instructions prescribe an order.
- Reserve time to compile, run sample tests and inspect edge cases.
- If stuck, write down the smallest useful observation, try a simpler approach, and move on when continuing is unlikely to help.
- Watch the remaining time and submit before the platform closes.

### 3.3 Complexity: use constraints as evidence, not a formula

The statement `n <= 10^5` does **not** automatically mean the solution must be `O(n log n)`. The acceptable complexity depends on the time limit, number of test cases, input representation, language, constants and operations performed.

Use these only as rough heuristics:

| Common pattern | Typical complexity | Often useful when |
|---|---:|---|
| One pass | `O(n)` | Each element can be processed independently. |
| Sorting | `O(n log n)` | Ordering simplifies the problem. |
| Nested loops | `O(n^2)` | Input sizes are small or the search space is otherwise constrained. |
| Binary search | `O(log n)` per search | The search space is ordered or a monotonic condition exists. |
| Graph traversal | `O(V + E)` | Vertices and edges can each be visited a bounded number of times. |
| Dynamic programming | Depends on states and transitions | Repeated subproblems can be represented compactly. |

Always derive the complexity of your actual code, including nested loops, sorting, data-structure operations and repeated test cases.

### 3.4 Implementation checklist

- Use a language and standard library you understand.
- Follow the platform's input/output format exactly.
- Avoid unnecessary global state and unexplained assumptions.
- Handle integer ranges and possible overflow in languages where it matters.
- Test duplicates, minimum and maximum input sizes, boundary values and impossible/no-answer cases where relevant.
- Re-read the problem after coding to catch a mismatch between the required output and your implementation.
- Do not use external help, AI tools or websites unless the assessment explicitly permits them.

### 3.5 Practice realistically

Complete at least a few full timed mocks before an important assessment. Three mocks is a reasonable initial target, not a magic number. Review each mock and record:

- Problems solved and not solved.
- Time spent understanding, planning, coding and debugging.
- The reason for each mistake: concept gap, implementation bug, missed edge case, complexity issue or time management.
- What you will practise next.

---

<a id="section-4"></a>

## 4. How to solve a coding problem in a live interview

Use this process as a flexible checklist, not a script that you must recite word for word.

1. **Clarify:** Ask about constraints, input guarantees, duplicates, ordering, empty input and expected output when unspecified.
2. **Restate:** Summarise the problem in your own words to confirm understanding.
3. **Use examples:** Walk through a normal case and one useful edge case.
4. **Discuss a baseline:** Explain a straightforward solution and its complexity.
5. **Improve:** Identify the bottleneck and explain why a better data structure or algorithm helps.
6. **Agree on the approach:** Briefly explain the invariant or key observation before coding.
7. **Implement:** Write readable code with sensible names and small, focused functions.
8. **Test:** Dry-run the code, then test boundary cases and any tricky conditions.
9. **Analyse:** State time and space complexity accurately.
10. **Reflect:** Mention a trade-off or possible improvement only when it is relevant.

### Example: Two Sum

A simple explanation could be:

> The brute-force approach checks every pair, which takes `O(n^2)` time and `O(1)` extra space. We can improve this with a hash map. As we scan each value, we calculate its complement and check whether that complement has already appeared. If it has, we have the answer; otherwise, we store the current value and its index. This takes expected `O(n)` time and `O(n)` extra space. I would test duplicates, negative values and a case with no valid pair, depending on the problem's output requirements.

### Communication guidance

Explain your reasoning at useful decision points. Do not narrate every keystroke or keep talking without structure. A correct solution is important; communication helps the interviewer understand your reasoning, assumptions and ability to collaborate. If you are stuck, explain what you have ruled out and what you would try next. Do not claim that communication automatically compensates for incorrect code.

---

<a id="section-5"></a>

## 5. Behavioral interviews: use STAR and be specific

STAR means:

- **Situation:** What was happening? Give enough context for the interviewer to understand.
- **Task:** What were you responsible for?
- **Action:** What did you personally do, why did you choose that approach and how did you work with others?
- **Result:** What changed? Include measured outcomes where available and explain what you learned.

The Action section usually deserves the most detail. Make your personal contribution clear without taking credit for another person's work.

### Build a story bank

Prepare examples covering several of these areas:

- A technically difficult problem.
- A bug or failure and how you recovered.
- A disagreement or a difference of opinion.
- Taking initiative without being asked.
- Working under a deadline or changing requirements.
- Learning a new technology quickly.
- Helping a teammate or receiving feedback.
- Making a decision with incomplete information.
- Improving a process or reducing avoidable work.
- A time you changed your mind after receiving evidence.

A story can be used for different questions, but adapt the emphasis to the question. Avoid memorising a rigid speech. Practise a concise version of about one to two minutes, then be ready for follow-up questions.

### Common mistakes

- Saying only “we” and never explaining your own contribution.
- Claiming a metric that you did not measure.
- Giving a result without explaining the actions that led to it.
- Blaming teammates or hiding your own mistakes.
- Describing a success without explaining a challenge or decision.
- Giving a polished answer that you cannot support with technical details.

If a project was a team effort, say so. Explain exactly which parts you implemented, tested, designed or coordinated.

---

<a id="section-6"></a>

## 6. Debugging, code reading and practical engineering

Some interviews test debugging or code comprehension rather than asking for a brand-new algorithm. These skills also matter in day-to-day software work.

Use this sequence:

1. **Reproduce:** Confirm the bug and record the input or steps that trigger it.
2. **Observe:** Read the error, logs, stack trace and relevant code path.
3. **Form a hypothesis:** Identify the most likely cause and why.
4. **Isolate:** Create a small test or inspect the smallest relevant component.
5. **Fix:** Make the smallest appropriate change without hiding the symptom.
6. **Verify:** Re-run the failing test and the relevant existing tests.
7. **Prevent:** Add a regression test or improve validation, logging or documentation where useful.

Do not edit code randomly. Read the surrounding function, understand its callers and inspect assumptions about inputs and state before changing it.

Revise practical topics such as:

- Reading stack traces and interpreting common exceptions.
- Breakpoints, logging and simple debugging tools.
- Unit tests, integration tests and test doubles/mocks.
- Input validation and error handling.
- Git status, diff, branches, commits, pull requests and conflict resolution.
- Environment variables, configuration and secret handling.
- Basic build, deployment and rollback concepts.

---

<a id="section-7"></a>

## 7. Using AI tools responsibly while preparing

AI assistants can help you learn, but they can also make you dependent on answers you cannot explain.

### Good uses during preparation

- Ask for hints before requesting a complete solution.
- Ask the assistant to quiz you on a concept.
- Compare your solution with a different approach after you have attempted the problem.
- Ask for edge cases and counterexamples.
- Ask for a code review, but verify every finding yourself.
- Ask for a mock interview and answer without reading prepared responses.
- Use AI to explain documentation or unfamiliar error messages, then verify the result against the official documentation.

### Avoid these habits

- Copying solutions without understanding them.
- Adding libraries or code that you cannot explain.
- Trusting generated benchmarks, test results or performance claims without running them.
- Uploading passwords, API keys, private source code or personal data to a tool without permission.
- Using AI during an assessment or interview when the instructions prohibit it.

### Assessment and interview rules

Policies differ by company, role and round. Some take-home assignments permit specified AI tools; some live assessments prohibit outside help; others define exactly what is allowed. Follow the written instructions. Disclose AI assistance when required. Never use hidden assistance or misrepresent generated work as entirely your own.

**Example study prompt:**

> Here is my solution to a problem and my explanation. Do not rewrite the code. Identify the weakest part of my reasoning, ask me one question that tests whether I understand it, and suggest three edge cases that could expose a bug.

---

<a id="section-8"></a>

## 8. Resume, GitHub and project portfolio

A resume gets you considered; your ability to explain and defend what it says helps you progress through interviews.

### 8.1 Resume checklist for a fresher

A one-page resume is a useful target for many fresh graduates, but readability and relevance matter more than forcing everything onto one page.

Include:

- Name and professional contact details.
- Education, expected graduation date and relevant academic information.
- Technical skills you can genuinely discuss.
- Two or three of your strongest projects, with links where possible.
- Internship, work, hackathon, open-source or leadership experience when relevant.
- Certifications only when they are relevant and verifiable.

For each project, explain:

1. What problem it solves.
2. What you personally built.
3. The main technologies and why you selected them.
4. One meaningful engineering challenge and how you solved it.
5. A verifiable result, test, performance measure or limitation.

Use action verbs, but do not inflate responsibility. Do not add fake users, accuracy, latency improvements, traffic, team size or business impact. If you did not measure a number, describe the result qualitatively or run a measurement before publishing it.

### 8.2 GitHub checklist

A strong repository should make it easy for someone else to understand and run the project.

- Clear repository name and short description.
- README with problem statement, features, architecture and setup instructions.
- Requirements or dependency lock file.
- `.env.example` with placeholder values, never real secrets.
- No committed API keys, tokens, passwords or private data.
- Consistent folder structure and readable code.
- Tests and instructions for running them.
- Screenshots or a short demo where useful.
- CI workflow where appropriate.
- Known limitations and future improvements.
- A deployment link only if it is active and safe to share.

Pin a small number of strong repositories. Ten unfinished tutorial copies are not automatically better than two well-explained projects.

### 8.3 Prepare for a project deep-dive

For every project on your resume, practise answering:

- Why did you build it?
- Who is the intended user?
- What is the architecture and data flow?
- What did you implement personally?
- Why did you choose this framework, database or service?
- How are authentication, authorisation and input validation handled?
- How did you test it?
- What failed during development?
- What are the security, reliability and scalability limitations?
- What would you change with another week?

Use your actual work, such as a college project, hackathon project or personal application. Projects such as MurphAI or AgentGuard AI can be useful interview examples **only for the parts you actually contributed to and can explain**. Do not claim features, results or technologies simply because they appear in a repository or team project.

---

<a id="section-9"></a>

## 9. Core Computer Science subjects for entry-level interviews

DSA is important, but it is not the whole software-engineering interview. Prioritise the subjects requested by your target job description.

| Subject | Topics to understand | What you should be able to do |
|---|---|---|
| Programming language | Data types, control flow, functions, collections, exceptions, memory/reference basics, standard library | Write readable code without relying on autocomplete for every operation. |
| OOP | Encapsulation, abstraction, inheritance, polymorphism, composition, interfaces, SOLID basics | Explain concepts with a small example and choose composition or inheritance sensibly. |
| DBMS and SQL | Keys, joins, grouping, subqueries, indexes, normalization, transactions, ACID, isolation basics | Write queries and explain schema and index trade-offs. |
| Operating systems | Processes vs threads, scheduling, synchronization, deadlocks, virtual memory, paging, files | Explain core ideas and reason about a simple concurrency problem. |
| Computer networks | TCP vs UDP, IP, DNS, HTTP/HTTPS, TLS, ports, sockets, status codes | Explain what happens when a browser calls an API. |
| Software engineering | Requirements, modularity, testing, version control, code review, CI/CD, documentation | Explain how you would safely change, test and release a feature. |
| Basic system design | API boundaries, database choice, caching, queues, failure handling, scaling concepts | Sketch a small service and explain its data flow and trade-offs. |

### Suggested priority

For many fresher software roles, a practical order is:

1. One programming language and DSA.
2. OOP and clean code.
3. DBMS and SQL.
4. OS and computer networks.
5. Testing, Git and debugging.
6. Basic backend and system-design concepts.

This is a starting order, not a universal ranking. If the job description focuses on data, embedded systems, security, cloud support or ML, adjust the depth and topics accordingly.

---

---

<a id="section-10"></a>

## 10. DSA interview handbook: from recognition to proof

Companion references: [Python complexity](Python_Complexity_Reference.md), [testing standard](DSA_Testing_Standard.md), [practice tracker](PRACTICE_TRACKER.md).

Use [the pattern cheat sheet](pattern_cheatsheet_guide.md) as the primary pattern index. It contains conditions, complexity estimates, examples, and links to topic folders. Do not treat pattern names as answers: derive the state, invariant, or exchange argument for the particular problem.

### 10.1 Repository study order and evidence

| Topic | Where to study | Evidence of readiness |
|---|---|---|
| Arrays, strings and hashing | [Arrays](../01_foundations/02_arrays/), [Strings](../01_foundations/03_strings/), [Hashing](../01_foundations/04_hashing/) | Explain complement lookup, frequency counting, prefix/suffix and in-place trade-offs; solve an unseen problem without hints. |
| Sorting and search | [Sorting](../02_core_problem_solving_patterns/01_sorting/), [Binary search](../02_core_problem_solving_patterns/05_binary_search/) | Derive a monotonic predicate, prove the boundary updates and explain sort stability. |
| Windows and pointers | [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/), [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/), [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) | Distinguish monotonic window validity from exact-sum prefix counting, including negative inputs. |
| Linear structures | [Linked lists](../03_data_structures/01_linked_list/), [Stacks](../03_data_structures/02_stack_monotonic_stack/), [Queues](../03_data_structures/03_queue_deque/) | Explain pointer invariants, amortised stack pops and deque index eviction. |
| Trees and priority queues | [Trees/BST](../03_data_structures/04_binary_tree_bst/), [Heap](../03_data_structures/05_heap_priority_queue/), [Trie](../04_advanced_problem_solving_patterns/03_trie/) | Derive a bottom-up tree recurrence, handle duplicate BST rules, choose heap vs quickselect. |
| Search and optimisation | [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/), [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/), [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | Explain pruning safety, greedy proof and why a bitmask state is sufficient. |
| Graphs | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) | Choose BFS, Dijkstra, Bellman–Ford, DSU, topo sort or MST according to the graph and objective. |
| Dynamic programming | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | Define states in words, derive transitions, base cases, dependency order and space optimisation. |
| Advanced patterns | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/), [Math](../05_advanced_interview_preparation/02_math_and_number_theory/), [Design problems](../05_advanced_interview_preparation/03_design_problems/) | Explain which range-query structure, number-theory identity or data-structure composition fits the operation mix. |

### 10.2 Unseen problem-solving decision process

1. Identify the output: existence, count, construction, optimum, ordering or query.
2. Translate the statement into mathematical objects; a city may be a graph, a schedule an interval set, a changing configuration a state.
3. Derive the brute force and identify repeated work or a search-space property.
4. Compare at least two plausible techniques when uncertain. Reject those whose preconditions fail.
5. Define the invariant or state and demonstrate the transition on a small example.
6. Estimate time and memory, including graph states, sorting, copying, recursion and output size.
7. Implement, test, explain and handle follow-ups. If the optimal solution is not apparent, a correct baseline is still useful discussion.

| Signal | Candidate | Critical distinction |
|---|---|---|
| Contiguous sequence | Window, prefix sums, Kadane | Is validity monotonic? Are negative values allowed? Are we counting or optimising? |
| Ordered data or feasible threshold | Binary search | Can the predicate change truth value only once? |
| Top-k | Heap, quickselect, sort | Streaming vs static input; sorted output vs rank only. |
| Fewest steps | BFS | Are transitions equally costly? If not, choose by weight type. |
| Repeated decisions | DP, greedy, backtracking | Can states be merged? Is a local choice provably safe? Are all solutions required? |
| Range operations | Prefix, difference, Fenwick, segment tree | Static queries vs updates; operation properties and frequency. |

### 10.3 Correctness arguments

| Technique | What to prove | Example interview explanation |
|---|---|---|
| Two pointers | Every discarded candidate cannot improve or satisfy the answer | In sorted two-sum, if the current sum is too small, no pair using that left value and a smaller right value can reach the target. |
| Sliding window | The boundary moves preserve a valid or minimal window | For nonnegative values, shrinking a sum window cannot increase its sum; each pointer advances at most n times. |
| Binary search | The answer remains in the maintained interval | For first true on [lo, hi] with at least one feasible value, preserve a feasible upper boundary and discard only a proven infeasible prefix. Check feasibility first if not guaranteed. |
| Monotonic stack | Removed elements cannot answer a future relevant query | Each index is pushed and popped at most once; explain why the monotonic ordering discards dominated candidates. |
| BFS | First discovery gives shortest unit-weight distance | Queue processes vertices in nondecreasing distance order. |
| Dijkstra | A settled minimum-distance vertex cannot later be improved | Nonnegative edge weights prevent a longer unsettled route from reaching it more cheaply. |
| Greedy | Exchange argument, staying-ahead or cut property | An earliest-ending compatible interval leaves at least as much space for later intervals as any other first choice. |
| DP | Induction on states or dependency order | Prove the recurrence covers all valid choices and uses optimal subproblem solutions. |
| Backtracking | Exhaustive search over legal choices without missing or duplicating answers | Prune only when no completion of the current prefix can be valid. |

### 10.4 Complexity and Python implementation review

- List slicing and copying cost time and memory proportional to the number of copied elements; recursive slicing can change complexity.
- Python list append is amortised O(1); front insertion/removal is O(n). Use deque for FIFO operations.
- Dictionary/set lookups are expected O(1), not guaranteed worst-case constant time. Sorting is O(n log n) worst case in CPython; sorted data can be faster.
- Heap construction via heapify is O(n); repeated insertion is O(n log n). A heap does not support arbitrary key lookup/removal in O(log n) without additional indexing.
- Distinguish recursion depth from total recursion work; iterative DFS may be safer for deep trees.
- State-space graph complexity depends on reachable states and transitions, not just positions. A grid with a key mask can have O(rows × cols × 2^k) states.
- DP memory may include the table, recursion stack, cached objects and parent reconstruction. Outputting every subset requires exponential output even with optimal enumeration.
- Do not blindly raise the recursion limit, assume integer arithmetic is constant for huge integers, or copy a template that does not match the problem.

### 10.5 Coding practice and follow-up bank

These are suggested LeetCode IDs, not copied statements or predictions of interview questions. Choose unseen problems; if a listed problem is familiar, substitute another with the same underlying pattern.

| Practice set | Examples | Follow-up to answer |
|---|---|---|
| Hashing and arrays | 1, 49, 128, 238, 560 | What if memory is limited or the array is sorted? |
| Windows | 3, 76, 209, 992, 239 | What changes when negative numbers are present or the window size varies? |
| Binary search | 34, 33, 875, 1011, 410 | Can you establish a tight feasible range and monotonic predicate? |
| Stack/linked list | 739, 84, 141, 92, 25 | Can the algorithm work in place? What is amortised work? |
| Trees/heaps | 98, 236, 124, 215, 295 | How would duplicates, a skewed tree or a stream change the answer? |
| Graphs | 200, 207, 994, 743, 787, 1584 | How do weights, cycles, disconnected components or edge limits alter the algorithm? |
| Backtracking/trie | 39, 46, 51, 212 | Which pruning rule is safe and how do you avoid duplicates? |
| DP | 198, 322, 300, 416, 72, 309, 312 | Reconstruct an optimal answer; then reduce space if possible. |
| Advanced | 862, 315, 1192, 1755, 1483, 847 | Derive the state/structure, then compare against a simpler method. |
| Data-structure design | 146, 380, 460, 981 | Explain average vs amortised complexity, invariants and edge cases. |

A strong practice session: 5 minutes read/clarify, 10–15 minutes reason, 15–20 minutes code, 5–10 minutes test and review. Adjust these to the problem and interview format. Keep a log with problem, pattern, missed clue, failed approach, correction and next review date.

<a id="section-11"></a>

## 11. Python interview preparation

Python interviews test both language knowledge and practical reasoning. Use [Python documentation](https://docs.python.org/3/) for exact version behaviour. Pick the interpreter/version specified by the employer.

| Topic | Essential concepts | Practice task / question |
|---|---|---|
| Object model | Names bind to objects; identity vs equality; mutability; aliases | Explain why changing a shared list through one reference affects the other. |
| Collections | list, tuple, dict, set, deque, Counter, defaultdict | Choose structures for frequency counts, FIFO work, membership and ordered output. |
| Functions | Scope, LEGB, closures, positional/keyword arguments, default arguments | Fix a function with a mutable default; explain a late-bound closure. |
| Iteration | Iterable vs iterator, yield, generators, lazy evaluation | Implement a generator reading chunks and explain memory use. |
| OOP | Class vs instance attributes, inheritance, composition, MRO, properties | Implement a class with independent instance state; explain method resolution in multiple inheritance. |
| Exceptions | try/except/else/finally, raise, exception chaining | Handle expected errors without hiding unexpected bugs. |
| Resource management | with, context managers, enter/exit protocol | Write a context manager that releases a resource even when an exception occurs. |
| Copying | Assignment, shallow/deep copy, nested objects | Predict the result of modifying nested lists after each copy method. |
| Hashing | Hash/equality contract, hashable keys, collision concept | Why is a tuple containing a list not a valid dict key? |
| Memory | Reference counting in CPython, cyclic GC, object lifetime | Explain why deleting a variable does not necessarily destroy its object. |
| Concurrency | Threads, processes, async tasks, shared state | Choose a model for I/O-bound requests vs CPU-bound numerical work. |
| GIL | Conventional GIL-enabled CPython vs free-threaded builds | Explain why GIL does not make all shared-state logic thread-safe; qualify version/build differences. |
| Testing and tooling | unittest/pytest, fixtures, mocks, typing, virtual environments | Test normal, boundary and exceptional paths; mock an external HTTP dependency. |
| Performance | Profiling, allocation, amortised complexity | Measure a suspected hotspot before optimising; avoid timing only tiny examples. |

### 11.1 Small Python behaviour drills

~~~python
def append_item(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items

assert append_item(1) == [1]
assert append_item(2) == [2]

a = [[0], [1]]
b = a.copy()
b[0].append(9)
assert a == [[0, 9], [1]]  # shallow copy shares nested objects

def squares(limit):
    for x in range(limit):
        yield x * x

g = squares(3)
assert list(g) == [0, 1, 4]
assert list(g) == []
~~~

Threading shares memory and may overlap I/O; conventional CPython's GIL usually limits parallel execution of Python bytecode for CPU-bound work. Multiprocessing uses separate processes and serialization/IPC overhead. Async tasks cooperate at suspension points and cannot make blocking operations nonblocking by syntax alone. Free-threaded CPython builds have different execution characteristics; never assume shared mutable state is safe. Reference: [threading](https://docs.python.org/3/library/threading.html), [asyncio](https://docs.python.org/3/library/asyncio.html).

### 11.2 Representative questions with answer cues

| Question | Answer should include |
|---|---|
| Is Python pass-by-reference? | Object sharing / assignment semantics; mutation vs rebinding; no caller-variable rebinding. |
| Why is using a list as a default argument dangerous? | The default is evaluated once at definition; create a fresh list when an argument is None. |
| Is a tuple always hashable? | All its elements must be hashable. |
| What does is compare? | Object identity; use == for value equality, is for None. |
| What is the difference between sorted and list.sort? | New list vs in-place; sort returns None; key and stability. |
| How does a generator differ from a list comprehension? | Lazy iteration, suspended state, memory and one-pass consumption. |
| Can a dict key change? | Hash/equality must remain stable while used as a key. |
| How do decorators work? | A callable wraps or transforms another callable; preserve metadata with functools.wraps when appropriate. |
| What is a closure? | Function captures free variables; binding timing matters. |
| What does super() do? | Delegates according to method resolution order, not simply a named parent. |
| What is duck typing? | Behaviour/protocol matters more than nominal type for many Python operations. |
| What is async/await? | Cooperative scheduling; awaiting I/O lets other tasks run; blocking calls block the event loop. |
| Thread vs process? | Shared memory vs isolation, overhead, IPC, GIL/build considerations and workload type. |
| What is a race condition? | Outcome depends on timing of interleavings; use appropriate synchronisation or avoid shared mutation. |
| What is a context manager? | Setup/cleanup protocol; handles exceptions and resource lifetime. |
| Why use type hints? | Communication and static checks; usually not runtime enforcement by themselves. |

Practice without autocomplete: implement a frequency map, LRU cache, iterator, decorator, context manager, bounded concurrent I/O worker and small tested API. Explain the invariants and failure cases, not just syntax.

<a id="section-12"></a>

## 12. OOP and low-level design (LLD)

### 12.1 Design fundamentals

| Concept | Explain | Practical check |
|---|---|---|
| Encapsulation | Protect invariants through clear interfaces | Prevent invalid account or inventory state transitions. |
| Abstraction | Expose behaviour while hiding implementation details | Design a storage interface with interchangeable implementations. |
| Inheritance vs composition | Is-a vs has-a; prefer composition when behaviours vary independently | Add payment providers without a large inheritance hierarchy. |
| Polymorphism | Substitute implementations behind a contract | Replace a notifier with email or in-app delivery without changing business logic. |
| SOLID | Single responsibility, extension, substitutability, focused interfaces, dependency inversion | Show a concrete violation and a modest refactor, not just definitions. |
| Cohesion and coupling | Related responsibilities together, limited dependencies | Separate domain logic from HTTP handlers and persistence. |
| UML | Class relationships, multiplicities, sequence flows | Draw classes and one request flow; explain ownership/lifetime. |

### 12.2 Design patterns to recognise

| Pattern | When useful | Trap |
|---|---|---|
| Strategy | Interchangeable algorithm or policy | Overengineering a single conditional. |
| Factory | Centralise construction of varying implementations | Hiding too much configuration or creating global state. |
| Adapter | Convert an external interface to an expected one | Leaking provider-specific details into domain logic. |
| Observer | Notify interested consumers of state changes | Uncontrolled callbacks, failure propagation, ordering assumptions. |
| State | Behaviour varies with explicit lifecycle state | Allowing invalid transitions. |
| Decorator | Add behaviour around an existing object | Confusing wrapper ordering and side effects. |
| Command | Represent a request as an object | Assuming every command is safe to retry or undo. |
| Repository | Separate persistence access from domain logic | Leaking database concerns or adding needless abstraction. |
| Dependency injection | Supply collaborators explicitly | Treating a framework as necessary for all dependency injection. |
| Singleton | Single instance within a defined scope when justified | Global mutable state, poor testability, distributed uniqueness assumptions. |

### 12.3 LLD interview workflow

Clarify use cases and constraints → identify entities and value objects → define interfaces, responsibilities and relationships → model state transitions → write a key method → test edge cases → discuss extension points and concurrency. A class diagram alone is not a complete design.

**Worked design sketch: membership marketplace.** Entities: Gym, Plan, Customer, Subscription, PaymentAttempt. A Subscription has a state such as pending, active, expired or cancelled. A SubscriptionService validates plan availability and ownership; a PaymentGateway interface isolates the provider. Store payment attempt identifiers with unique constraints, validate signed provider notifications, and activate only after confirmed payment. Test duplicate notifications, failure, expired plans, unauthorised access and simultaneous requests. Do not assume every payment flow requires microservices.

| Practice problem | Focus |
|---|---|
| Parking lot | Allocation policy, occupancy, concurrency, fee calculation |
| Library system | Book vs physical copy, reservation, due dates, status |
| Elevator controller | Requests, state and scheduling policy; a software-design exercise, not a real control system specification |
| Expense splitting | Value objects, rounding, ledger and settlement invariants |
| Notification service | Strategy, retry policy, preferences and deduplication |
| Booking service | Capacity, time boundaries, idempotency and locking |
| Inventory/order system | State transitions, stock consistency, cancellation |
| Cache | Eviction policy, API contract, capacity and thread safety |

<a id="section-13"></a>

## 13. DBMS and practical SQL

### 13.1 Interview concepts and trade-offs

| Topic | What a strong answer explains |
|---|---|
| Keys and constraints | Primary, candidate, alternate, composite, foreign and unique keys; referential integrity and null behaviour by DBMS. |
| Normalisation | Functional dependencies; 1NF/2NF/3NF/BCNF; update anomalies; deliberate denormalisation only with consistency strategy. |
| Joins | Inner vs outer joins, duplicate matches, nulls, placement of predicates in ON vs WHERE. |
| Aggregation | GROUP BY, HAVING, COUNT(*) vs COUNT(column), distinct counting. |
| Indexes | B-tree access, composite key order, selectivity, write/storage cost; query planner decides. |
| Transactions | Atomicity, consistency, isolation and durability; rollback and business invariants. |
| Isolation | Dirty reads, nonrepeatable reads, phantoms, write skew/lost updates; implementation-specific behaviour. |
| Locking and MVCC | Row locks, snapshots, deadlocks, optimistic version checks and retries. |
| Query performance | EXPLAIN, execution plans, cardinality, scans, joins, sorting, avoiding unnecessary N+1 queries. |
| Storage and recovery | WAL, backups, point-in-time recovery, replication, testing restores. |
| SQL vs NoSQL | Choose based on relationships, access patterns, consistency, operational needs; avoid false absolutes. |

### 13.2 SQL exercise schema

Use a local PostgreSQL database or another SQL engine with appropriate syntax adjustments. Define employees(id, name, department_id, salary, manager_id), departments(id, name), customers(id, name), orders(id, customer_id, amount, status, created_at), and order_items(order_id, product_id, quantity, unit_price). Add primary/foreign keys and a small fixture with NULLs, duplicates in non-key columns, ties and customers without orders. All examples assume identifiers and types are defined appropriately.

| Exercise | Expected technique / edge case |
|---|---|
| Customers with no orders | NOT EXISTS or anti-join; beware NOT IN with NULL. |
| Total completed order amount by customer | GROUP BY, filter status; decide whether zero-order customers should appear. |
| Departments with more than five employees | GROUP BY + HAVING; count rows. |
| Highest salary per department | MAX or window ranking; handle ties and nulls. |
| Second distinct salary per department | DENSE_RANK; decide how absent ranks are represented. |
| Top three employees per department | ROW_NUMBER for exactly three; RANK/DENSE_RANK for tie policy. |
| Employees earning more than manager | Self join; handle absent manager. |
| Monthly completed sales | DATE_TRUNC in PostgreSQL; define timezone/month boundary. |
| Running total of order amounts | SUM OVER with deterministic ordering and ROWS frame. |
| Compare each month with prior month | LAG on a monthly series; missing months may need a calendar table. |
| Latest order for each customer | ROW_NUMBER with stable tie-breaker, or PostgreSQL DISTINCT ON. |
| Detect duplicate names | GROUP BY and HAVING COUNT(*) > 1; consider normalisation/case. |
| Orders above customer average | Window AVG or grouped join/correlated subquery. |
| Average basket size | Aggregate item quantities by order then average across orders; avoid fanout. |
| Repeat customers in a time period | Count qualifying orders per customer; use half-open time range. |
| Update inventory and create order atomically | Transaction + conditional stock update/locking and rollback. |
| Paginate large orders | Compare OFFSET with keyset pagination using stable sort keys. |
| Choose index for customer + time queries | Compare composite index with query filters/order; inspect EXPLAIN. |

**Worked examples (PostgreSQL):**

~~~sql
-- Second distinct non-null salary per department; ties preserved.
WITH ranked AS (
    SELECT id, department_id, salary,
           DENSE_RANK() OVER (
               PARTITION BY department_id ORDER BY salary DESC
           ) AS salary_rank
    FROM employees
    WHERE salary IS NOT NULL
)
SELECT id, department_id, salary
FROM ranked
WHERE salary_rank = 2;

-- All customers without any order.
SELECT c.id, c.name
FROM customers c
WHERE NOT EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = c.id
);

-- Running completed-order total; stable ordering for timestamp ties.
SELECT id, customer_id, created_at, amount,
       SUM(amount) OVER (
           PARTITION BY customer_id
           ORDER BY created_at, id
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM orders
WHERE status = 'COMPLETED';
~~~

### 13.3 Reproducible SQL fixture and isolation

Run in a disposable local database. Temporary tables disappear when the session closes; do not run destructive exercises against production.

~~~sql
CREATE TEMP TABLE departments (id int PRIMARY KEY, name text NOT NULL);
CREATE TEMP TABLE employees (
    id int PRIMARY KEY, name text NOT NULL,
    department_id int REFERENCES departments(id),
    salary numeric, manager_id int REFERENCES employees(id)
);
CREATE TEMP TABLE customers (id int PRIMARY KEY, name text NOT NULL);
CREATE TEMP TABLE orders (
    id int PRIMARY KEY, customer_id int REFERENCES customers(id),
    amount numeric NOT NULL, status text NOT NULL, created_at timestamp NOT NULL
);
CREATE TEMP TABLE order_items (
    order_id int REFERENCES orders(id), product_id int,
    quantity int NOT NULL CHECK (quantity > 0), unit_price numeric NOT NULL,
    PRIMARY KEY (order_id, product_id)
);
INSERT INTO departments VALUES (1,'Engineering'),(2,'Support');
INSERT INTO employees VALUES (1,'A',1,100,NULL),(2,'B',1,80,1),
 (3,'C',1,80,1),(4,'D',2,NULL,NULL),(5,'E',2,70,4);
INSERT INTO customers VALUES (1,'Ada'),(2,'Ben'),(3,'Chen');
INSERT INTO orders VALUES (1,1,20,'COMPLETED','2026-01-01'),
 (2,1,30,'COMPLETED','2026-01-01'),(3,2,40,'PENDING','2026-01-02');
INSERT INTO order_items VALUES (1,101,2,10),(2,102,1,30),(3,103,1,40);
~~~

Expected outputs for the three worked queries above (row order unspecified unless an outer ORDER BY is added): second distinct salary → employees 2 and 3, salary 80, department 1; no orders → customer 3; completed running totals → order 1 = 20 and order 2 = 50. The pending order is excluded. Compare these manually and run in your database before marking the exercise passed.

| PostgreSQL isolation | Snapshot and guarantees | Interview caution |
|---|---|---|
| Read Uncommitted | Behaves as Read Committed | Do not assume dirty reads occur in PostgreSQL. |
| Read Committed (default) | Statement-level snapshot; no dirty reads | Later statements may see newly committed changes. |
| Repeatable Read | Transaction snapshot established at first non-control statement; no dirty/nonrepeatable/phantom reads in PostgreSQL | Serialization anomalies such as write skew can still occur; concurrent updates may fail. |
| Serializable | Successful transactions behave consistently with a serial execution | Retry the whole transaction on serialization failure; external side effects still need care. |

Reference: [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html). Other DBMS implementations differ.

### 13.4 Common follow-up questions

Why can an index make writes slower? When does a left join accidentally become an inner join? Why does isolation not eliminate every application race at every level? How would you prevent two requests from booking the same final slot? How do you recover after a transaction deadlock? What is the difference between a database backup and a replica? Explain each using a small example and verify behaviour in your selected DBMS.

<a id="section-14"></a>

## 14. Operating systems and computer networks

### 14.1 OS interview bank

| Question | Key reasoning |
|---|---|
| Process vs thread? | Address space, resource ownership, scheduling and communication. |
| User mode vs kernel mode? | Privilege boundaries and system calls; not every library call is a syscall. |
| Context switch? | Save/restore execution state; scheduling and cache/TLB effects. |
| Scheduling policies? | FCFS, SJF/SRTF, round robin, priority; throughput, latency, fairness and starvation. |
| Race condition vs deadlock? | Timing-dependent correctness vs cyclic waiting; distinct remedies. |
| Mutex vs semaphore? | Ownership/exclusion vs permit counting/signalling; exact semantics depend on API. |
| Deadlock conditions? | Mutual exclusion, hold-and-wait, no preemption, circular wait; prevention or detection/recovery. |
| Paging vs segmentation? | Fixed-size pages vs logical variable-size regions; fragmentation trade-offs. |
| Virtual memory vs physical RAM? | Translation, page tables, protection, demand paging. |
| Page fault vs TLB miss? | Missing/invalid page mapping vs missing cached translation; not identical. |
| FIFO, LRU and optimal replacement? | Compare page faults for a reference string; optimal is an offline benchmark. |
| Internal vs external fragmentation? | Unused space within allocated blocks vs gaps among blocks. |
| Stack vs heap memory? | Typical automatic storage/call frames vs dynamic allocation; language/runtime details vary. |
| Interrupt vs polling? | Event-driven notification vs repeated checks; latency and overhead trade-offs. |
| File descriptor? | Process handle for an open resource; lifetime and resource cleanup. |

### 14.2 Networking interview bank

| Question | Key reasoning |
|---|---|
| TCP vs UDP? | Reliable ordered byte stream vs datagrams; congestion, latency and application needs. |
| What happens when opening a URL? | DNS, connection setup, TLS when HTTPS, HTTP request, response and rendering; caching/reuse can skip steps. |
| DNS? | Name resolution, caching, TTL and records; it does not serve webpage content. |
| IP vs MAC vs port? | Network addressing, local-link addressing and transport endpoint identification. |
| HTTP vs HTTPS? | HTTPS protects HTTP in transit with TLS, authenticating the server under normal certificate validation. |
| TCP handshake? | Establish connection and sequence state; explain why retries/timeouts matter. |
| HTTP/1.1 vs HTTP/2 vs HTTP/3? | Reuse, multiplexing, transport differences (HTTP/3 over QUIC); do not equate protocol with automatic speed. |
| GET vs POST vs PUT vs PATCH? | Semantics, safety, idempotency; server implementation must honour contracts. |
| 401 vs 403 vs 404 vs 429 vs 503? | Authentication, permission, missing/hidden resource, rate limiting, unavailability. |
| Reverse proxy vs load balancer? | Proxy on server side; distribution is one possible responsibility. |
| NAT and subnetting? | Address translation and network prefix/routing boundaries; not encryption. |
| REST vs WebSocket vs SSE? | Request/response resource style vs bidirectional connection vs server-to-client stream. |
| TLS certificate validation? | Trust chain, hostname, validity; do not disable validation to fix production errors. |
| Timeout vs retry? | Bound waiting; retry only appropriate failures and operations, with backoff/jitter. |
| What causes slow API calls? | DNS, connection, TLS, network, queueing, backend execution, database, downstream services; measure by stage. |

**Practice:** trace a local request using browser developer tools, inspect a process and its open ports, explain a producer/consumer concurrency example, and calculate page faults on a short reference string. Keep experiments on systems you are permitted to use.

<a id="section-15"></a>

## 15. Backend software engineering roadmap

Backend is a complete career track, not merely a prerequisite for AI or DevOps. A Python repository can use FastAPI/Django as examples; Java/Spring, Node and other stacks have equivalent core concepts. Choose one stack and learn it well.

| Area | Foundation | Interview-ready evidence |
|---|---|---|
| HTTP and API contracts | Methods, status codes, headers, validation, content types, pagination | Build documented resource endpoints, predictable errors, stable sort order and tests. |
| Architecture | Controller/handler, service/domain logic, persistence, dependency boundaries | Trace a request and justify separation without excessive layers. |
| Authentication | Password hashing using established libraries, sessions, tokens, expiry and revocation | Explain authentication flow and how credentials are stored; do not write custom crypto. |
| Authorisation | RBAC, object-level permissions, least privilege | Demonstrate that one user cannot read or modify another user's resources. |
| Database | Schema, transactions, indexing, migrations, connection pooling | Justify indexes with actual query plans and handle concurrent updates. |
| ORM | Mapping, joins, lazy/eager fetching, N+1 queries | Inspect generated SQL and fix avoidable queries. |
| Caching | Cache-aside, TTL, invalidation, stale data and stampedes | Measure repeated-read performance and define source of truth. |
| Messaging | Work queues, pub/sub, retries, acknowledgements, deduplication | Process a background job safely despite repeated delivery. |
| Concurrency | Threads, async I/O, worker pools, shared state | Bound concurrency; distinguish CPU work from blocking I/O. |
| Reliability | Timeouts, bounded retries, idempotency, circuit breakers, graceful degradation | Show how a failing dependency affects the API and what clients see. |
| Security | Input validation, parameterised queries, access control, CSRF/CORS, secrets | Add negative authorisation tests and safe logging; understand browser security boundaries. |
| Deployment | Config, Docker, CI, reverse proxy, health checks | Reproduce a local or hosted deployment from instructions. |
| Observability | Structured logs, request IDs, latency/error metrics and traces | Diagnose an example failure; avoid logging passwords or tokens. |

### 15.1 Implementation case study: booking or gym membership API

Start with a modular monolith and a relational database. Example resource contracts:

| Method and route | Purpose | Important behaviour |
|---|---|---|
| GET /gyms | Discover available gyms | Validate filters; stable pagination; only permitted public records. |
| GET /gyms/{id}/plans | List plans | Do not disclose private or inactive plans unless authorised. |
| POST /subscriptions | Create subscription intent | Verify user, plan, price and availability on the server; use idempotency where appropriate. |
| GET /subscriptions/{id} | Retrieve subscription | Object-level authorisation. |
| POST /payments/webhook | Receive provider notification | Validate provider authenticity and expected amount/currency; deduplicate event IDs. |
| POST /subscriptions/{id}/cancel | Request cancellation | Enforce allowed state transitions and cancellation policy. |

Suggested data model: users, gyms, plans, subscriptions, payment_attempts, processed_events; add foreign keys, state validation, relevant uniqueness constraints and timestamps. Store price in integer minor units or an exact decimal type according to currency rules, never rely on client-provided totals or binary floating-point for money calculations.

Payment or booking concurrency: use an atomic database transaction for related local changes, an idempotency key scoped to the caller and request, and a unique constraint where applicable. External calls cannot generally be included in one atomic local transaction; reconcile provider status, handle duplicate/out-of-order notifications and document recovery. Use provider test mode and fictitious data while learning.

### 15.2 Backend question bank

| Question | Expected answer direction |
|---|---|
| Sessions vs JWT? | State, validation, expiry, revocation, transport/storage and threat model. JWT is a token format, not encryption by default. |
| OAuth vs authentication? | OAuth 2.0 is delegated authorisation; OpenID Connect adds an identity layer. |
| Authentication vs authorisation? | Who the caller is vs what the caller may do. |
| PUT vs PATCH? | Replacement vs partial modification by contract; PATCH is not automatically idempotent. |
| What is idempotency? | Repeating an intended operation has the same intended effect; different response codes are possible. |
| Offset vs keyset pagination? | Simplicity vs large-offset cost and changes during traversal; stable ordering. |
| What causes N+1? | A query for parent records then a query per related object; solve with appropriate fetching. |
| How do you choose a database index? | Workload, predicates, ordering, selectivity, write cost, query plan. |
| Why use a queue? | Decouple latency and processing; accept delivery, ordering and failure trade-offs. |
| At-least-once delivery? | Duplicates possible; idempotent consumer and deduplication. |
| How do you handle a slow provider? | Deadline/timeout, appropriate bounded retries, backpressure, user-facing status and monitoring. |
| How do you cache safely? | Identify read pattern, key, TTL, invalidation and permission scope. |
| Monolith vs microservices? | Deployment and organisational needs vs distributed failure and consistency complexity. |
| How do you prevent double booking? | Database-enforced invariant plus suitable transaction/locking or conditional write. |
| How do you evolve an API? | Backward-compatible change, contract tests, version/deprecation policy. |
| How do you deploy schema changes? | Compatible migrations, expand/contract when needed, rollback/recovery planning. |
| What should logs contain? | Context, request correlation, error details without secrets/personal data. |
| How do you test a webhook? | Valid signature, duplicate delivery, wrong amount, retry/out-of-order events and state invariants. |

### 15.3 A six-week project-based backend track

| Week | Deliverable |
|---|---|
| 1 | Language/framework, HTTP, REST and schema; initialise repository and documented local setup. |
| 2 | Authentication, role/object permissions, validation, migrations and negative tests. |
| 3 | Domain state machine, SQL indexes, transactions, pagination and concurrency tests. |
| 4 | External service test integration, idempotency, background jobs and failure scenarios. |
| 5 | Docker, CI, configuration, logs, health endpoints, security review. |
| 6 | Documentation, architecture diagram, reproducible demo, performance baseline, mock project interview. |

<a id="section-16"></a>

## 16. High-level system design (HLD)

### 16.1 Interview scope and workflow

For graduate roles, practise explaining a small service and its failure modes. Advanced distributed design is useful for some positions, but do not assume every fresher interview requires it.

1. Clarify functional requirements and excluded features.
2. Clarify non-functional requirements: approximate scale, latency, availability, correctness, privacy and budget.
3. Estimate reads/writes, storage and bandwidth only from declared assumptions. Keep units consistent.
4. Define core APIs and data model.
5. Sketch request/data flow and choose the simplest architecture meeting requirements.
6. Identify bottlenecks, failure modes, consistency needs and security boundaries.
7. Discuss alternatives, monitoring, testing and migration. Explain why extra components are needed.

| Concept | Trade-off to explain |
|---|---|
| Vertical vs horizontal scaling | Simplicity vs capacity, redundancy, coordination and state distribution. |
| Load balancing | Distribution and health checks; stateful sessions may need explicit design. |
| Replication | Read scale and redundancy; lag, failover and consistency implications. |
| Partitioning/sharding | Distribute data/load; key skew, cross-shard joins/transactions and resharding. |
| Consistency | Linearizable vs eventual behaviour, read-your-writes and application invariants. |
| CAP | During a network partition, a distributed system cannot guarantee both linearizable consistency and availability as defined by CAP. Not a blanket instruction to pick any two. |
| Cache | Lower read latency/load vs invalidation, staleness, cache misses and hot keys. |
| Queue/stream | Decouple work; delivery semantics, ordering scope, lag and replay. |
| Rate limiting | Token bucket, leaky bucket, sliding/fixed windows; per-user vs global policy and distributed coordination. |
| Availability | Define SLI/SLO, redundancy, recovery and dependency failures; avoid unsupported uptime claims. |
| Data protection | Backups, tested restores, retention, least privilege and encryption. |
| Observability | Latency percentiles, errors, traffic, saturation, traces and useful alerts. |

### 16.2 Basic architecture sketch

~~~mermaid
flowchart LR
    C[Client] --> G[API / reverse proxy]
    G --> S[Application service]
    S --> D[(Relational database)]
    S -. optional .-> K[(Cache)]
    S -. async job .-> Q[Queue]
    Q --> W[Worker]
~~~

Start with client, application and database. Add cache, queue or proxy only if requirements justify them. Define authentication, permission checks, timeouts, database transactions and monitoring explicitly.

### 16.3 Worked design: URL shortener

Requirements: create a short code for a URL, resolve that code, optional expiry. Exclude analytics and accounts initially. Example APIs: POST /links, GET /{code}. Store a unique code, destination, created timestamp and optional expiry. Generate codes with sufficient entropy or encode an allocated ID, handle collisions with a unique constraint and retry, and define abuse controls. On lookup, validate expiry, return a redirect according to desired caching policy; a cache can reduce database reads at higher load. Explain whether deletion/expiry must propagate immediately and which redirect status makes sense.

Example assumption for an estimate: 1 million creates/day and 10 million reads/day correspond to roughly 12 writes/s and 116 reads/s on average, before peak multipliers. At 200 bytes/record, raw new-record data is about 200 MB/day, excluding indexes, replication, backups and storage overhead. These are illustrative assumptions, not production measurements. A single relational service may be a sufficient first design; scale only after identifying a bottleneck.

### 16.4 Design practice bank

| System | Topics to discuss |
|---|---|
| URL shortener | Unique IDs, redirect cache, expiry and abuse controls |
| Rate limiter | Key, window/bucket algorithm, distributed counters, fail-open/closed policy |
| File upload | Object storage, metadata, validation, retry, access and size limits |
| Notification service | Fanout, preferences, deduplication, retry and delivery status |
| Booking service | Capacity, atomic state transitions, cancellation and expiration |
| News feed | Push vs pull fanout, cursor pagination, ranking and privacy |
| Chat application | Connection management, delivery state, ordering and offline sync |
| Job scheduler | Queue, leases, retries, duplicate execution, recovery |
| Search/autocomplete | Indexing, prefix retrieval, ranking, update latency |
| Document Q&A | Ingestion, retrieval permissions, citations, evaluation, latency and cost |
| Payment workflow | Idempotency, external reconciliation, auditable transitions; use a test environment |
| Metrics pipeline | Aggregation, cardinality, retention, delayed/duplicate events |

<a id="section-17"></a>

## 17. Practical engineering, security and testing interview drills

These drills complement the earlier debugging section. Work only in your own project or a permitted test environment.

| Scenario | How to approach it |
|---|---|
| API returns 500 after deployment | Reproduce; inspect correlated logs, configuration and migration state; isolate change; test fix and rollback path. |
| API becomes slow with larger data | Measure request latency and query timings; inspect query plan and N+1; verify before/after under comparable load. |
| Test passes locally but fails in CI | Compare dependency versions, environment variables, filesystem/timezone assumptions and test isolation. |
| Intermittent double subscription | Reproduce simultaneous requests; identify invariant and transaction boundary; add concurrency test and database constraint. |
| User sees another user's record | Verify object-level access check for all paths; add cross-user negative tests and review other endpoints. |
| Retry creates duplicate record | Define idempotency key semantics and uniqueness; test repeat/timeout cases. |
| Memory usage grows | Profile allocations and object lifetimes; inspect unbounded caches/queues and resource cleanup. |
| External service is unavailable | Set timeouts, classify retryable errors, apply bounded retries/backoff and define degraded response. |
| Model output has invalid structure | Validate schema, handle failure explicitly, record a safe trace and add regression tests. |

### 17.1 Testing and Git questions

- Unit vs integration vs end-to-end test: what does each isolate, and what can each miss?
- When should a test use a real database rather than a mock? How do you isolate fixture data?
- What is a regression test? How would you turn a reproduced bug into one?
- What is the difference between a mock, stub and fake? Why can overly mocked tests be misleading?
- What should be tested for an API? Happy path, invalid input, permission errors, boundaries, dependency failure, concurrency and repeated requests.
- Explain Git working tree, index and commit; compare git diff and git diff --staged.
- Compare merge, rebase, revert and reset. Avoid rewriting shared history or discarding local changes without understanding the consequences.
- Describe a CI pipeline with lint, tests, build, artifact and deployment steps.
- Explain secret handling and how to respond if a credential is accidentally published: revoke/rotate, assess exposure, remove from future use, review history with the team.
- Explain parameterised SQL and object-level authorisation; distinguish CORS from authentication and CSRF protection.

### 17.2 Minimum practical readiness

Demonstrate a repository that starts from a fresh setup, has automated tests with clear commands, handles invalid inputs predictably, enforces access control, uses safe configuration, and documents its limitations. A smaller functioning service with evidence is stronger than a large architecture diagram with no working implementation.

<a id="section-18"></a>

## 18. Specialisation interview practice bank

The later Cloud, AI and ML roadmaps provide learning sequences. Use this compact bank for active recall and hands-on follow-ups, rather than attempting to memorise every technology. These questions are illustrative, not actual company questions.

### 18.1 Cloud, DevOps and SRE

| Question / task | Answer or demonstration |
|---|---|
| Image vs container vs volume? | Immutable image layers, running instance and persistent storage; demonstrate with a local container. |
| Why use multi-stage builds? | Separate build/runtime dependencies; smaller image, reproducible pipeline. |
| CI vs CD? | Integration checks vs delivery/deployment; define approval and rollback. |
| Kubernetes Pod vs Deployment vs Service? | Workload unit, desired replica rollout and stable service access. |
| Liveness vs readiness vs startup probes? | Restart decision, traffic eligibility and startup protection. |
| Terraform state? | Mapping config to managed resources; secure remote state and locking as supported. |
| IAM least privilege? | Restrict actions/resources, avoid permanent secrets, audit permissions. |
| Public vs private subnet? | Route and exposure model; subnet names alone do not enforce security. |
| Metrics vs logs vs traces? | Quantitative signals, events and end-to-end request path. |
| SLI, SLO, SLA? | Measurement, target and agreement; distinguish them. |
| How do you handle a failed release? | Health signals, rollback or forward fix, incident notes and prevention. |
| Backup vs disaster recovery? | Copies vs tested restoration and recovery objectives. |
| Scaling bottleneck? | Measure saturation and dependencies; adding replicas does not fix every problem. |
| Cloud costs? | Inventory resources, check pricing, budget alerts, cleanup; demonstrate locally before paid deployment. |

### 18.2 AI application engineering

| Question / task | Answer or demonstration |
|---|---|
| What are tokens and context windows? | Units and limits depend on model; budget input/output and retrieval. |
| Embeddings vs generation? | Vector representations for similarity vs generating outputs; not interchangeable. |
| Why use hybrid search? | Lexical exact matches plus semantic similarity; test retrieval recall and precision. |
| How to choose chunk size? | Document structure, query needs, overlap, evaluation; no universal size. |
| What is reranking? | Reorder retrieved candidates using richer relevance scoring; cost/latency trade-off. |
| How to evaluate RAG? | Separate retrieval metrics from answer correctness, grounding and abstention; fixed evaluation data. |
| RAG vs fine-tuning? | External knowledge vs behaviour adaptation, with evaluation; can combine. |
| Tool calling vs an ordinary API? | Model proposes structured calls; application validates and enforces access before execution. |
| Prompt injection? | Untrusted inputs attempt to influence instructions; isolate trust boundaries, enforce permissions outside model, test adversarial inputs. |
| Structured output validation? | Schema validation, explicit failure and bounded repair/retry; never blindly trust generated values. |
| Multi-tenant retrieval? | Apply authorised tenant/document filters and validate access before generation. |
| Agent termination? | Step/time budgets, clear goal state, bounded retries and approval for consequential actions. |
| Latency and cost? | Measure token usage, retrieval, model and tool timings; optimise against quality targets. |
| Regression evaluation? | Fixed examples, failure categories, comparable settings and documented results. |
| When not to use AI? | Deterministic rules/queries, inappropriate risk, unreliable evidence or unnecessary cost. |

### Retrieval and answer evaluation drill

Given relevant document IDs {A,C} and ranked results [A,B,C], Precision@2 = 1/2, Recall@2 = 1/2, Recall@3 = 2/2, reciprocal rank = 1. MRR averages reciprocal rank across queries, using zero for queries with no relevant retrieved result under the evaluation cutoff. Define relevance, cutoff, duplicate handling and empty-ground-truth policy before evaluation. Separately check whether each answer claim is supported by authorised source evidence, whether the answer is correct, and whether the system abstains when evidence is missing. Report dataset size and limitations, not just aggregate scores.

### 18.3 Machine learning

| Question / task | Answer or demonstration |
|---|---|
| Regression vs classification? | Continuous target vs category; choose objective and metric. |
| Train/validation/test? | Fit, tune, final evaluation; avoid leakage and test-set tuning. |
| Bias vs variance? | Bias is systematic prediction error under the chosen model/estimator; variance is sensitivity to training samples. High bias often underfits and high variance often overfits; use learning curves and validation rather than treating them as definitions. |
| L1 vs L2? | Different penalties; L1 may induce sparsity, L2 shrinks coefficients. |
| Precision vs recall? | Precision = TP/(TP+FP); recall = TP/(TP+FN). Choose threshold by costs and task; specify handling of zero denominators. |
| ROC-AUC vs PR-AUC? | Different ranking summaries; PR useful with rare positives; depends on prevalence. |
| Calibration? | Predicted probabilities vs observed frequencies, distinct from ranking performance. |
| Gradient descent? | Iterative parameter updates; learning rate and convergence considerations. |
| Cross-validation? | Repeated validation splits; use grouped/time-aware splits when data requires. |
| Imbalanced data? | Appropriate metrics, sampling/weights within training folds, threshold selection. |
| Data leakage? | Information unavailable at inference influences training/validation; split before fitting preprocessing. |
| Bagging vs boosting? | Parallel variance reduction vs sequential error correction, with model-specific details. |
| Attention? | Weighted interaction between representations; distinguish concept from a full architecture. |
| Drift? | Input distribution change vs change in conditional relationship; investigate outcomes and data quality. |
| Batch vs online inference? | Throughput, latency, freshness and operational costs. |
| Reproducible experiment? | Data/code versions, config, seeds where applicable, metrics and environment. |

<a id="section-19"></a>

### ML metric drill

For TP=30, FP=10, FN=20 and TN=140: precision=0.75; recall=0.60; F1=2PR/(P+R)=2/3; accuracy=0.85. With class imbalance, accuracy alone can mislead. Use a validation set to choose thresholds, then evaluate once on held-out test data. For regression, MAE averages absolute residuals and RMSE is the square root of mean squared residuals. State units, sample weighting and the business cost of errors.

---

## 19. Mock interviews, revision paths and readiness rubric

### 19.1 Choose a plan based on the actual deadline

These are adjustable examples. Do not sacrifice sleep or skip other responsibilities to meet an arbitrary schedule.

| Time available | Goal | Actions and evidence |
|---|---|---|
| 24 hours | Refresh, not learn new systems | Read role/invitation, review weak patterns and project notes, do one short practice, prepare logistics and sleep. |
| 3 days | Targeted revision | Day 1 DSA and language; day 2 SQL/CS/project; day 3 mock, behavioral stories and gaps. |
| 7 days | Interview-specific sprint | Two mixed DSA sessions, one SQL/CS day, one project/backend day, one LLD/design day if relevant, two mock/review blocks. |
| 15 days | Close major weaknesses | Diagnose on day 1; use days 2–10 for weak topics and practical drills; days 11–15 for mocks and role-specific revision. |
| 30 days | Structured revision | Follow the detailed 30-day sprint in the next section; adjust for existing ability. |
| 60 days | Improve technical depth | First month foundations/weak topics, second month projects, mixed mocks, design and applications. |
| 90 days | Broader preparation | Month 1 programming/DSA, month 2 CS/backend/projects, month 3 specialisation/mocks/application feedback. |
| 180 days | Foundation plus specialisation | Start with language and DSA; progressively add CS, one complete project, selected specialisation, revision and applications. |

If you have already solved many coding questions, skip familiar repetitions until a diagnostic shows they are necessary. Prefer unseen mixed problems, proof and follow-up practice, timed coding, SQL, project depth and communication.

### 19.2 Mock interview formats

| Mock | Illustrative timing | Evidence |
|---|---|---|
| DSA live | 45 min: 5 clarify, 10 approach, 20 code, 10 tests/follow-ups | Correctness, invariant, complexity and communication. |
| OA | 70–90 min or actual invited duration | Independent solving, reliable submission, error log. |
| SQL/CS | 45 min: 20 SQL, 25 fundamentals | Execute queries on a fixture; explain answers with examples. |
| Backend/project | 45 min: 5 overview, 25 deep dive, 15 failure/trade-offs | Show actual code/tests; defend ownership and design. |
| LLD/HLD | 45 min: requirements, model, core flow, trade-offs | Scope, APIs, state, correctness and failures. |
| Behavioral | 30 min: 3–4 stories with follow-ups | Specific actions, outcomes, learning and concise delivery. |

Rotate topics and include at least one fully unfamiliar task. Ask a peer or use a self-recorded mock; follow the actual company's rules during assessments.

### 19.3 Readiness rubric

Score each skill 0–5 based on recent evidence, not confidence alone: 0 = not studied; 1 = recognise terminology; 2 = solve/explain with substantial help; 3 = independently handle standard tasks; 4 = handle unfamiliar tasks and follow-ups; 5 = consistently demonstrate correct reasoning, implementation, testing and trade-offs across several mocks.

| Category | Weight | Evidence for a strong score |
|---|---:|---|
| Unseen standard DSA | 20 | Solve several fresh mixed problems independently with correct tests. |
| Advanced DSA and follow-ups | 10 | Adapt constraints, prove approach and explain alternatives. |
| Programming language and OOP | 10 | Explain behaviour and implement/debug small tasks. |
| DBMS/SQL | 10 | Execute joins, windows, aggregation and explain transactions/indexes. |
| OS/networking | 10 | Explain mechanisms using concrete examples and trade-offs. |
| Backend/software engineering | 10 | Implement/test a reliable API or role-equivalent practical task. |
| Project deep-dive | 10 | Demonstrate actual code, design, bugs, evidence and limitations. |
| Design | 10 | Complete a scoped LLD/HLD discussion with clear invariants. |
| Behavioral | 5 | Give truthful stories and answer follow-ups. |
| Timed mock | 5 | Complete realistic mocks; review and fix recurring mistakes. |

Weighted score = sum(weight × rating / 5). Example: 4/5 on a 20-weight skill contributes 16. Use the resulting score to prioritise low-evidence, high-relevance skills, not to predict hiring or to decide whether you are allowed to apply. Reweight categories based on the exact job description; a pure ML, cloud or data role may need a different rubric.

### 19.4 Error and progress tracker template

| Date | Role/topic | Task or mock | Independent? | Failure category | Root cause | Correction | Re-test date |
|---|---|---|---|---|---|---|---|
| YYYY-MM-DD | DSA | Unseen graph question | Yes/No | State definition | Missing resource in state | Re-derive state and test | YYYY-MM-DD |

Keep weekly notes: what you can now demonstrate, which failures repeat, and which next exercise will test the correction. Track applications separately using the existing job-search section.

### 19.5 Behavioral and project follow-up prompts

| Prompt | Evidence to prepare |
|---|---|
| Tell me about yourself | Short current background, strongest relevant skills, project evidence and role interest. |
| Why this role? | Actual job responsibilities and a specific skill/project connection. |
| Describe a difficult bug | Reproduction, hypothesis, fix, verification and prevention. |
| Tell me about a disagreement | Different views, listening, decision, contribution and outcome. |
| Tell me about a failure | Your responsibility, recovery and change in future behaviour. |
| How did you handle a deadline? | Prioritisation, communication, realistic scope and trade-offs. |
| What did you build independently? | Exact modules, commits, tests and architectural decisions. |
| What would you improve? | A real limitation, prioritised next step and measurable verification. |
| What if usage grew substantially? | Identify measured/likely bottlenecks; explain an incremental solution. |
| Why this database/framework? | Requirements, alternatives and constraints, not popularity alone. |

Prepare questions for the interviewer about team responsibilities, mentoring, code review, testing practices and what success in the role looks like. If discussing an offer, clarify role, compensation components, work location, joining terms and deadlines; ask a trusted adult or qualified professional for help reviewing unfamiliar contractual terms when appropriate.

---

<a id="section-20"></a>

## 20. A realistic 30-day interview preparation sprint

This is a revision sprint for someone who already knows basic programming. It is not a promise that a beginner will master every topic in 30 days.

| Period | Main focus | Deliverable |
|---|---|---|
| Days 1–7 | Arrays, strings, hashing, sorting, complexity, basic SQL and OOP revision | Solve and explain a focused set of problems; identify weak concepts. |
| Days 8–14 | Two pointers, sliding window, binary search, stack, queue, linked list and DBMS | A timed coding practice and a set of SQL queries. |
| Days 15–21 | Trees, heaps, graphs (BFS/DFS), OS and networking fundamentals | One mock interview and concise notes for core CS topics. |
| Days 22–26 | Greedy and introductory DP, debugging, testing and project deep-dive | One timed OA mock; review errors rather than just counting solved problems. |
| Days 27–30 | Behavioral stories, resume, company-specific revision and mock interviews | Two practice interviews, final resume check and a role-specific revision sheet. |

### Day-before checklist

- Read the invitation and job description again.
- Check the time, time zone, location and meeting link.
- Test the required editor, device, webcam or internet connection as applicable.
- Review patterns and notes lightly; do not try to learn a large new topic overnight.
- Prepare identification or other required items if the company requests them.
- Get sufficient sleep and allow time for technical setup.

### After every interview

Record the topics asked, what went well, where you struggled and what you will revise. Do not share confidential interview questions or violate a company's instructions. Use the notes to improve your preparation for future interviews.

---

<a id="section-21"></a>

## 21. Study habits that improve preparation quality

1. **Consistency:** A manageable daily schedule is usually easier to sustain than irregular marathon sessions.
2. **Active recall:** Close the solution and explain or re-implement it from memory.
3. **Error log:** Record why a solution failed and what concept would prevent the mistake next time.
4. **Spaced revision:** Revisit older problems and concepts rather than solving only new questions.
5. **Mock interviews:** Practise speaking and coding under realistic constraints. Quality matters more than reaching an arbitrary number.
6. **Project depth:** Reserve time to build, test and document real software.
7. **Applications:** Do not wait until you feel perfectly prepared before applying to suitable roles.
8. **Rest:** Sleep and breaks support sustained learning. Do not treat exhaustion as proof of productivity.
9. **Honesty:** Be accurate about skills, project ownership and results.
10. **Adaptation:** Review job descriptions and update your preparation when the roles you target change.

### A practical weekly schedule

For someone balancing final-year studies, applications and preparation, an illustrative schedule might be:

| Activity | Approximate weekly time |
|---|---:|
| DSA and coding practice | 5–7 hours |
| CS fundamentals and SQL | 3–4 hours |
| Primary specialisation and project work | 5–7 hours |
| Resume, applications and networking | 2–3 hours |
| Mock interview and revision | 1–2 hours |

Adjust this around examinations, classes and deadlines. These hours are a planning example, not a required formula.

---

<a id="section-22"></a>

## 22. Cloud, DevOps, Platform Engineering and SRE

These roles focus on making software systems deployable, reliable, observable, secure and maintainable. Their responsibilities overlap, but the job titles are not interchangeable.

- **Cloud Engineer:** Builds or operates infrastructure and services on a cloud platform.
- **DevOps Engineer:** Improves collaboration and automation across software development and operations, often including CI/CD and infrastructure.
- **Platform Engineer:** Builds reusable internal platforms and tools that help development teams deliver software safely.
- **Site Reliability Engineer (SRE):** Applies software-engineering and operational practices to service reliability, availability, performance and incident response.

Some organisations hire graduates into cloud, operations or platform roles; many DevOps and SRE openings expect prior software or operations experience. Do not assume that SRE is automatically an entry-level or easy-to-enter role. Read the required experience carefully.

### 22.1 Skills roadmap

| Area | What to learn | Evidence you can demonstrate |
|---|---|---|
| Linux and shell | Files, permissions, processes, services, logs, SSH, package managers, Bash, `grep`, `awk`, `sed` | Troubleshoot a service, inspect logs and write a small automation script. |
| Networking | TCP/IP, DNS, HTTP/HTTPS, TLS, ports, firewalls, proxies and load balancers | Explain the path from a browser request to a backend service. |
| Git and collaboration | Branches, commits, pull requests, merge conflicts and code review | Use a clean branch/PR workflow in a project. |
| CI/CD | Build, test, package, deploy, environment separation and rollback | Configure a pipeline that runs tests and builds an artifact or deploys a demo. |
| Containers | Docker images, containers, volumes, networks and registries | Containerise an application and explain its configuration. |
| Kubernetes | Pods, Deployments, Services, ConfigMaps, Secrets, probes and basic resource requests/limits | Deploy and inspect a small application in a local learning cluster. |
| One cloud platform | Start with one: AWS, Azure or Google Cloud. Learn identity and access, compute, storage, networking and managed databases. | Deploy a small application and explain its architecture and security boundaries. |
| Infrastructure as Code | Terraform fundamentals; understand state, plans, variables and modules | Create and destroy a small repeatable environment safely. |
| Observability | Logs, metrics, traces, dashboards, alerts and incident response | Add health checks and basic metrics/logging to a deployed service. |
| Security | Least privilege, secret management, patching, network exposure and dependency hygiene | Demonstrate secure configuration and explain the main risks. |
| Automation | Python or Bash, APIs, CLI tools and testing | Automate a repeatable operational task with error handling. |
| Data stores | SQL, indexes, transactions, connection pools and caching basics | Explain database bottlenecks and when a cache may help. |
| Reliability | Backups, recovery, health checks, timeouts, retries, rate limits and graceful degradation | Describe how your service behaves when a dependency fails. |

### 22.2 Learn in the right order

1. Linux, Git and networking fundamentals.
2. A working backend application and database.
3. Docker and application configuration.
4. CI/CD and automated tests.
5. One cloud platform, including identity, networking and basic compute/storage.
6. Infrastructure as Code.
7. Monitoring, alerting and incident-response basics.
8. Kubernetes after you understand containers and deployment fundamentals.

Do not begin by memorising every Kubernetes resource or cloud service. Understand what problem each tool solves and when a simpler solution is enough.

### 22.3 Portfolio projects

Aim for one or two complete projects rather than several disconnected tutorials.

**Project A — Containerised backend service**

- Build a REST API with authentication, validation and a relational database.
- Add unit and integration tests.
- Package it with Docker.
- Configure CI to run tests and build the image.
- Deploy it to a cloud environment or a clearly documented local environment.
- Document configuration, security choices and known limitations.

**Project B — Infrastructure and observability demo**

- Provision a small environment with Terraform.
- Deploy a service and configure health checks.
- Collect logs and basic metrics.
- Create a dashboard and one meaningful alert.
- Document how to reproduce and destroy the environment.

A README with architecture, setup, test instructions, screenshots and measured results is more convincing than a list of tool names.

### 22.4 Cloud cost and security warning

A “free tier” does not mean every service or configuration is free forever. Pricing, credits, quotas and account plans change. Before deploying:

- Read the current pricing and free-usage conditions for each service.
- Set a budget or billing alert where available; alerts may not prevent charges.
- Use least-privilege IAM permissions.
- Never commit credentials to Git.
- Avoid public access to databases and storage unless there is a deliberate, safe reason.
- Shut down or destroy resources when finished, then verify that no billable resources remain.

---

<a id="section-23"></a>

## 23. AI Engineer / Generative AI Application Engineer

An AI application engineer typically builds software products using existing models and supporting infrastructure. Common work includes integrating model APIs, retrieval, tool use, evaluation, security, deployment and monitoring.

Job titles vary: AI Engineer, Applied AI Engineer, GenAI Engineer, LLM Engineer and AI Application Engineer may describe overlapping work. Read the job responsibilities rather than relying on the title.

This role is different from a traditional ML Engineer, although small companies may combine both sets of responsibilities.

### 23.1 Skills roadmap

| Area | What to learn | What you should be able to explain or build |
|---|---|---|
| Python and backend | Python, data structures, FastAPI or another backend framework, async basics, REST, authentication and authorisation | Build and test a reliable API around an AI feature. |
| Databases | SQL, schema design, transactions, indexes and basic caching | Store users, documents, metadata and job status safely. |
| Model APIs | Requests, structured outputs, tool/function calling, streaming, retries, timeouts and rate limits | Integrate a model without trusting every response blindly. |
| Prompt design | Clear task instructions, context, examples, constraints and prompt versioning | Explain why a prompt change is made and evaluate its effect. |
| Embeddings and retrieval | Embeddings, chunking, vector search, metadata filters, hybrid search and reranking | Build a retrieval pipeline and measure retrieval quality. |
| RAG | Ingestion, parsing, chunking, indexing, retrieval, generation and citations | Build document Q&A that can identify supporting sources and say when evidence is missing. |
| Tool use and agents | Tool schemas, permissions, state, step limits, retries, human approval and failure handling | Build a bounded tool-using workflow rather than an unrestricted autonomous loop. |
| Evaluation | Test datasets, expected outputs, retrieval metrics, answer-quality checks, human review and regression tests | Compare versions with repeatable measurements. |
| Observability | Traces, request IDs, token use, latency, model errors and cost | Diagnose a bad answer or expensive request from logs and traces. |
| Security and privacy | Prompt injection, data leakage, tenant isolation, access control, output validation and secret management | Treat retrieved documents and tool results as untrusted input; enforce permissions outside the model. |
| Deployment | Docker, CI/CD, secrets, caching, rate limits and monitoring | Deploy and operate the application, not just run a notebook. |
| Model fundamentals | Tokens, context windows, embeddings, transformer/attention concepts, sampling and hallucination | Explain practical model limitations without pretending to train foundation models. |
| Model adaptation | Prompting vs RAG vs fine-tuning; high-level LoRA/PEFT concepts | Choose a method based on the problem, data, evaluation, quality, latency and cost. |

### 23.2 The most important engineering judgement

Know when to use:

- **A normal program or database query:** when the task is deterministic and does not need a language model.
- **Prompting:** when the model already has the needed knowledge and the task can be guided through instructions and examples.
- **RAG:** when answers need to use an external, changing or private knowledge base and should be grounded in retrieved information.
- **Fine-tuning:** when there is a suitable training dataset and a measurable reason to adapt model behaviour; it is not the default way to add frequently changing facts.

These methods can be combined. Choose based on measured quality, safety, latency, cost, maintainability and data constraints.

### 23.3 AI application interview topics

Possible topics include:

- Design a document question-answering system. How would you ingest, chunk, index and retrieve documents?
- How would you measure whether retrieval is finding the right passages?
- How would you test whether an answer is supported by its sources?
- What causes hallucinations and how can an application reduce their impact?
- How do prompting, RAG and fine-tuning differ?
- How would you limit latency and model cost?
- What is prompt injection, including indirect prompt injection in retrieved content?
- How should an agent's tools be authenticated, authorised and constrained?
- What happens if a model times out, returns invalid structured data or repeats a tool call?
- How would you protect one user's documents from another user?
- How would you monitor quality after deployment?

### 23.4 Portfolio projects

Build in increasing complexity. It is not necessary to complete all three before applying.

**Project 1 — Document Q&A with RAG and evaluation**

- Ingest a small set of documents you are permitted to use.
- Parse and chunk the documents; store useful metadata.
- Generate embeddings and build retrieval.
- Return answers with source references or citations.
- Create a small evaluation set with expected relevant documents and answer criteria.
- Measure retrieval quality separately from answer quality.
- Test missing evidence, ambiguous questions and documents that conflict.
- Deploy a small API and document its limitations.

**Project 2 — Bounded tool-using assistant**

- Provide a small set of read-only tools first.
- Validate every tool input and output.
- Enforce user permissions in application code, not in model instructions alone.
- Add a maximum number of steps, timeouts, retries and audit logs.
- Require human confirmation before consequential or irreversible actions.
- Test prompt injection and unexpected tool responses.

**Project 3 — Production-style AI API**

- Serve the feature through FastAPI or a comparable backend.
- Add authentication, rate limiting, structured output validation and tests.
- Containerise the service and add CI.
- Track latency, failures, token use and estimated cost.
- Add a regression evaluation suite and document privacy/security controls.

Record only measurements you actually obtained. State the evaluation dataset, test conditions and limitations so another person can interpret the numbers.

### 23.5 A realistic 12-week learning sequence

This sequence assumes you already know basic Python and backend programming. Ten focused hours per week is a planning assumption, not a guarantee of job readiness.

| Weeks | Focus | Deliverable |
|---|---|---|
| 1–2 | Model API basics, structured outputs, tool calls, retries and timeouts | A small API or CLI application with tests. |
| 3–5 | Embeddings, chunking, vector search and RAG | A working document Q&A prototype. |
| 6–7 | Evaluation and failure analysis | A fixed test set and repeatable retrieval/answer evaluation. |
| 8–9 | Tool use, permissions, step limits and human approval | A bounded tool-using workflow with logs. |
| 10–11 | Deployment, monitoring, security, cost and latency | A containerised service with a basic operational dashboard or report. |
| 12 | AI system-design practice, mock interviews and documentation | A polished project README and interview notes. |

---

<a id="section-24"></a>

## 24. Machine Learning Engineer

An ML Engineer builds, evaluates and operates systems that use models trained on data. The work can include problem framing, data pipelines, feature engineering, training, evaluation, model serving, monitoring and retraining.

This path generally requires more mathematics and model-training depth than an AI application role. Research Scientist roles often have deeper research requirements; requirements for ML Engineer and Applied Scientist roles vary significantly by employer and team.

### 24.1 Skills roadmap

| Area | What to learn |
|---|---|
| Mathematics | Linear algebra, vectors and matrices, probability, statistics, derivatives, gradients and optimisation. |
| Python data stack | NumPy, Pandas, Matplotlib and strong Python fundamentals. |
| SQL | Joins, grouping, subqueries, window functions, data cleaning and aggregation. |
| Classical ML | Linear/logistic regression, decision trees, random forests, gradient boosting, clustering, PCA and regularisation. |
| Evaluation | Train/validation/test splits, cross-validation, precision, recall, F1, ROC-AUC, PR-AUC, calibration and regression metrics. |
| Data quality | Missing values, outliers, class imbalance, leakage, sampling and label quality. |
| Deep learning | Tensors, neural networks, backpropagation, optimisers, initialisation, regularisation and PyTorch workflows. |
| Specialised ML | Learn NLP, computer vision, recommenders, ranking or time series based on the jobs you target. You do not need to master every area. |
| Experimentation | Baselines, controlled comparisons, reproducibility, experiment tracking and basic A/B testing concepts. |
| Data and feature pipelines | Feature engineering, data validation, versioning and train/serve consistency. |
| MLOps | Model packaging, experiment tracking, registry, batch/online serving, CI/CD, monitoring, drift analysis and retraining workflows. |
| Scale and infrastructure | GPU concepts, batching, memory, mixed precision and distributed training at an introductory level before going deeper. |
| Responsible ML | Bias, fairness, privacy, explainability and appropriate use of data. |

### 24.2 Evaluation concepts you must understand

- A high accuracy score can hide poor performance on a minority class.
- Precision and recall represent different error trade-offs.
- ROC-AUC and PR-AUC answer different evaluation questions; choose based on the data and task.
- A model should be compared with a simple baseline.
- Data leakage can make validation results misleading.
- A test set should not be repeatedly used to tune the model.
- Offline metrics do not guarantee production success.
- Monitor changes in input data, predictions, outcomes and operational performance.

### 24.3 Possible ML interview topics

- Explain bias and variance. How would you diagnose overfitting?
- How do you select metrics for an imbalanced classification problem?
- What is data leakage? Give an example and prevention method.
- Compare L1 and L2 regularisation.
- Explain gradient descent and the purpose of momentum or Adam.
- How does attention work at a conceptual level?
- How would you monitor a model after deployment?
- What is data drift or concept drift, and how would you investigate it?
- Why might a model perform well offline but poorly in production?
- How would you design a data and model training pipeline?

### 24.4 Portfolio projects

**Project 1 — End-to-end tabular ML**

- Define a clear prediction task and target variable.
- Inspect the dataset and document data-quality issues.
- Create a baseline before trying more complex models.
- Use appropriate train/validation/test separation.
- Prevent leakage during preprocessing and cross-validation.
- Select metrics that match the task.
- Perform error analysis and track experiments.
- Package the model behind an API or batch prediction pipeline.
- Add tests, Docker and a monitoring plan.

**Project 2 — Small PyTorch model**

- Train or fine-tune a small model for a well-defined task.
- Explain the dataset, model, loss function and optimisation process.
- Compare against a simple baseline.
- Report limitations and avoid overstating results.

**Project 3 — From-scratch fundamentals**

Implement selected algorithms with NumPy, such as linear/logistic regression, k-means or a simple neural network. Explain the maths and compare the implementation with a trusted library.

**Project 4 — Dataset or competition case study**

Explain the problem, data, baseline, experiments, validation method, mistakes, final result and next steps. A thoughtful analysis is more valuable than a leaderboard score without reproducible work.

### 24.5 A six-month foundation plan

This is an introductory path for someone with basic Python and mathematics. It is not a guarantee of ML Engineer readiness in six months.

| Month | Focus |
|---|---|
| 1 | Mathematics refresh, NumPy, Pandas, SQL and data cleaning. |
| 2 | Classical ML, baselines, validation and evaluation metrics. |
| 3 | A complete tabular ML project and error analysis. |
| 4 | PyTorch fundamentals and a small deep-learning project. |
| 5 | One selected specialisation such as NLP, computer vision or recommender systems. |
| 6 | MLOps basics, serving, monitoring, system design and project refinement. |

---

<a id="section-25"></a>

## 25. Choosing a primary career track

The most important decision is choosing what to prioritise now. You can change direction later, but trying to prepare deeply for every path at once often leads to shallow knowledge.

| Track | Main strengths | Possible early-career target roles | Important note |
|---|---|---|---|
| Backend / Software Engineering | Programming, DSA, APIs, databases, testing and system fundamentals | Graduate Software Engineer, Junior Backend Developer, Python/Java Developer | A broad foundation that transfers to many product teams. |
| Backend + AI Engineering | Backend engineering plus model APIs, RAG, tool use, evaluation and AI safety | Junior Backend Engineer on an AI product, AI Application Engineer, GenAI Engineer | Some AI Engineer roles expect substantial experience; demonstrate strong software engineering, not only prompt use. |
| Cloud / DevOps / Platform | Linux, networking, cloud, containers, CI/CD, IaC and observability | Cloud Support/Operations Engineer, Junior Cloud Engineer, Platform/DevOps Intern or Associate | Many DevOps/SRE roles prefer prior development or operations experience. Check each posting. |
| ML Engineering | Mathematics, statistics, ML, deep learning, data engineering and model operations | Graduate ML Engineer, Junior Data/ML Engineer, ML Intern | Often more specialised; a strong ML portfolio and fundamentals are important. |
| MLOps / ML Platform | Cloud, DevOps, data pipelines, model serving, monitoring and ML fundamentals | MLOps Intern/Associate, ML Platform Engineer (where graduate roles exist) | Usually benefits from both software/cloud experience and ML familiarity. |

### Suggested prioritisation for a final-year CSE student

If you already have meaningful Python/backend project work, consider the following sequence:

- **Primary:** Backend / Software Engineering, adding AI application skills where they solve a real problem.
- **Supporting skills:** Cloud, Docker, CI/CD, Linux and observability.
- **Keep open as a later specialisation:** ML Engineering, after strengthening mathematics, evaluation and PyTorch.

This approach is a practical option, not an objective ranking of salaries, demand or ease of hiring. The right choice depends on your interests, evidence of ability, location, eligibility and the actual job market when you apply.

### What jobs should a fresher search for?

Search across several relevant titles rather than using one title only. Depending on your strengths, look for:

- Graduate Software Engineer / Software Engineer I.
- Junior Backend Developer / Python Developer / Java Developer.
- Software Engineer Intern / Backend Intern.
- QA Automation Engineer / Software Test Engineer, if you can demonstrate testing skills.
- Cloud Support Associate / Cloud Operations Associate / Cloud Intern.
- Data Engineer Intern / Junior Data Engineer, if you have SQL and data-pipeline skills.
- AI/GenAI application internships or junior backend roles on AI products, if you can demonstrate deployed applications and evaluation.

Do not apply solely because a title sounds attractive. Read the responsibilities, required experience, eligibility, location and technology stack.

---

<a id="section-26"></a>

## 26. Job search and application strategy

Preparation without applications gives you no feedback from the market. Apply to suitable roles while improving your skills.

### 26.1 Build a target list

Create a simple tracker with:

| Field | What to record |
|---|---|
| Company and role | Exact company and job title. |
| Job link / requisition ID | Official job page and reference number. |
| Location and work mode | City, remote/hybrid/on-site and relocation requirements. |
| Eligibility | Degree, graduation year, marks/CGPA, work authorisation and other requirements. |
| Required skills | The skills explicitly listed in the posting. |
| Resume version | Which tailored resume you used. |
| Application date and status | Applied, assessment, interview, rejected, offer or no response. |
| Follow-up | Date and action, if appropriate. |
| Learning notes | Skills or interview topics to improve. |

### 26.2 Apply with relevance

- Apply through official company career pages where possible.
- Tailor the top part of your resume to the role, but do not invent skills or experience.
- Make sure portfolio links work and public repositories do not expose secrets.
- Ask for referrals professionally when you have a genuine role match. A referral can help visibility but does not guarantee an interview or offer.
- Apply to a balanced range of internships, graduate roles and junior roles for which you meet the requirements.
- Continue applying while waiting for results. Do not treat an interview invitation as a confirmed offer.

### 26.3 Learn from outcomes

If applications receive no responses, review role fit, eligibility, resume clarity and project relevance. If you reach assessments but struggle, improve coding practice. If you reach technical interviews but cannot explain fundamentals, focus on CS concepts and project depth. If you repeatedly fail behavioral rounds, practise clearer, more specific examples.

Do not interpret one rejection as a final judgement on your ability. Look for patterns across several applications before changing your whole career direction.

---

<a id="section-27"></a>

## 27. Revision: speak, write and demonstrate

For every DSA problem you solve independently, practise explaining:

1. What the problem asks.
2. What assumptions or constraints matter.
3. The straightforward approach.
4. The optimised approach and why it works.
5. Time and space complexity.
6. Edge cases and tests.
7. The key implementation details.

Record yourself occasionally. Review whether the explanation is correct, structured and understandable. Do not focus only on speaking speed or memorised wording.

For every project, practise a two-minute overview followed by a deeper technical explanation. Be ready to open the code and discuss a specific design decision.

---

<a id="section-28"></a>

## 28. Common preparation mistakes to avoid

- Preparing only DSA and ignoring CS fundamentals.
- Learning five frameworks without building a complete application.
- Starting Kubernetes before understanding Linux, networking and containers.
- Calling yourself an AI Engineer because you can write prompts, without understanding APIs, evaluation, retrieval, security and deployment.
- Starting deep learning before understanding basic statistics, baselines and model evaluation.
- Reporting accuracy without explaining the dataset, split, metric and limitations.
- Publishing projects that do not run from their README instructions.
- Listing technologies on a resume that you cannot explain.
- Depending on AI-generated solutions instead of solving and debugging independently.
- Assuming every company uses the same assessment or interview process.
- Waiting until you have learned everything before applying.
- Treating an arbitrary number of LeetCode questions or certificates as proof of job readiness.
- Ignoring communication, teamwork and the ability to explain your own work.

---

<a id="section-29"></a>

## 29. Recommended learning resources

For repository-specific navigation see the [guide index](README.md).

Prefer official documentation for current behaviour and use structured courses for concepts. Tools and course versions can change, so check the current edition when you begin.

### Programming, DSA and CS fundamentals

- [Python Tutorial](https://docs.python.org/3/tutorial/) — official Python language tutorial.
- [LeetCode](https://leetcode.com/) — coding practice; use topic-based and timed practice rather than chasing a question count.
- [GeeksforGeeks](https://www.geeksforgeeks.org/) — explanations and practice for DSA and CS fundamentals; verify important details against textbooks or official documentation.
- [SQLBolt](https://sqlbolt.com/) — introductory interactive SQL lessons.
- [Git book](https://git-scm.com/book/en/v2) — Git concepts and workflows.

### Backend and APIs

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) — official FastAPI tutorial.
- [PostgreSQL Documentation](https://www.postgresql.org/docs/) — database concepts and reference.
- [GitHub Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart) — CI workflow basics.

### Cloud and DevOps

- [AWS Documentation](https://docs.aws.amazon.com/) — use the service documentation relevant to your project.
- [AWS Free Tier and billing information](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier.html) — check current eligibility, credits and limits before deploying.
- [Kubernetes Basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/) — official interactive introduction.
- [Terraform: Get Started with AWS](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) — Infrastructure as Code fundamentals.

### AI Engineering and LLM applications

- [Hugging Face LLM Course](https://huggingface.co/learn) — models, datasets and the current course material.
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) — useful for serving AI application APIs.
- [OWASP GenAI Security Project](https://genai.owasp.org/) — security risks and guidance for generative AI applications. Use the current release, not an archived Top 10 page.
- Model-provider documentation for the API you actually use — read current API, structured-output, tool-use, rate-limit and safety documentation.

### Machine Learning

- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) — ML concepts and exercises.
- [PyTorch Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) — introductory end-to-end PyTorch workflow.
- [fast.ai](https://www.fast.ai/) — practical deep learning course.
- [Hugging Face Learn](https://huggingface.co/learn) — current learning paths for NLP, LLMs and related areas.

### Books worth considering

Do not collect books instead of practising. Pick a resource that matches your current level and finish the relevant sections.

- *The Pragmatic Programmer* — software-development habits and problem-solving.
- *Grokking Algorithms* — approachable algorithm introductions; supplement it with implementation practice.
- *Designing Data-Intensive Applications* by Martin Kleppmann — distributed data-system concepts; more useful after basic backend experience.
- *Designing Machine Learning Systems* by Chip Huyen — ML systems and production considerations.
- *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* by Aurélien Géron — practical ML foundations; check the edition and library versions.
- *AI Engineering* by Chip Huyen — building applications with foundation models; check for the current edition and supporting materials.

---

<a id="section-30"></a>

## 30. Final action checklist

Use the [practice tracker](PRACTICE_TRACKER.md) to record evidence and the [testing standard](DSA_Testing_Standard.md) before claiming that implementations pass.

Use this as a living checklist. Do not mark a skill complete because you watched a video; mark it complete when you can explain or demonstrate it.

### Core foundation

- [ ] I can write code independently in one primary language.
- [ ] I understand common DSA patterns and can explain complexity.
- [ ] I can solve and test problems without copying a solution.
- [ ] I understand OOP and basic software-design principles.
- [ ] I can write practical SQL queries and explain indexes and transactions.
- [ ] I can explain core OS and networking concepts.
- [ ] I can use Git, debug code and write basic tests.

### Projects and resume

- [ ] I have one or two substantial projects that I personally understand.
- [ ] My README explains setup, architecture, tests and limitations.
- [ ] My public repositories contain no passwords, API keys or private data.
- [ ] Every skill on my resume is something I can discuss honestly.
- [ ] I can explain my personal contribution to each project.
- [ ] My resume and project links have been checked.

### Interview preparation

- [ ] I have completed timed coding mocks and reviewed the mistakes.
- [ ] I can explain a solution before, during and after coding.
- [ ] I have revised the CS subjects relevant to my target jobs.
- [ ] I have six to eight genuine behavioral examples.
- [ ] I have practised at least one project deep-dive aloud.
- [ ] I have read the specific job description and assessment instructions.

### Specialisation

- [ ] I have chosen one primary role family for the next preparation cycle.
- [ ] I have built a project that demonstrates the skills required for that role.
- [ ] I can explain the trade-offs and limitations of the technologies I used.
- [ ] I have checked cloud costs, permissions and deployment security where relevant.

### Job search

- [ ] I maintain a tracker of relevant applications.
- [ ] I apply to roles for which I meet the stated requirements.
- [ ] I tailor my resume without exaggerating experience.
- [ ] I review rejection and interview feedback for recurring gaps.
- [ ] I continue applying while preparing.

---

## Closing advice

Do not measure readiness only by the number of technologies you have touched or problems you have solved. A stronger signal is whether you can build something useful, explain your decisions, test it, debug it, deploy it where appropriate and describe its limitations honestly.

For a final-year CSE student, a dependable foundation in programming, DSA, OOP, DBMS/SQL, OS, networking and software engineering is a strong starting point. Add one specialisation and build evidence through real projects. Keep applying, learn from the process and adjust your plan based on the actual roles you want.

**The goal is not to know everything. The goal is to become a reliable junior engineer who can learn, build, explain and improve software.**

---

## Source and accuracy notes

- Role-specific Amazon details in Section 2 were checked against the Amazon Programmer Analyst Intern – 2027 India listing available on **25 November 2026**. The listing could not be reopened on 16 December 2026; treat these details as historical and verify the exact requisition you applied to.
- The SDE internship assessment description is taken from Amazon's university SDE assessment-preparation page. The official university SDE page was rechecked on 16 December 2026 and still described the approximate 90-minute internship format. It is intentionally not presented as the assessment format for every Amazon internship. The official Leadership Principles page was also reopened. Other external resources were not individually rechecked in this revision.
- Technical learning resources are linked to their official documentation or course pages where possible. Course availability, versions, pricing, credits and cloud free-use conditions can change.
- Interview durations, round counts, scoring rules and hiring outcomes are company- and role-specific. Where no official role-specific source is available, this guide deliberately avoids presenting candidate reports or common patterns as guarantees.

# Chapters 1–8: proposed subsections

These are suggested subsections for every main section of the book. The section names and numbers are the ones on the site. Everything numbered at three levels (2.1.1 and so on) is a proposal.

- **Reuse** lines name something you have already written that covers part of the section.
- **Sources** lines give starting points, not a full reading list.
- **Check** marks facts that change quickly. Confirm them on the day you write.

The titles, authors and years of the sources were checked against public indexes on 2026-12-25. Five could not be confirmed because the sites blocked the check: Chalmers (2010), Horowitz (2018), LeCun (2022), Orseau and Armstrong (2016) and Soares et al. (2015). The EU, NIST and Council of Europe documents were not looked up. Only the listings were checked, so read each source before citing it.

Each topic has one home chapter, so the same ground is not covered twice:

| Topic | Home | Elsewhere, only refer to it |
|---|---|---|
| AI pursuing its own goals | Chapter 1 | 2.1, 5.1 |
| People using AI to cause harm | Chapter 2 | 4.5, 8.3 |
| Is AI conscious? | 3.3 | 7.5 covers what we would owe it |
| Many agents interacting | Chapter 4 | 5.2, 5.3 and 5.5 cover single systems |
| Power concentration | 2.5 | 7.6 covers wealth, 8.3 covers states |
| Chips as a policy lever | 6.5 | 8.4 covers chips as geopolitics |

---

## Chapter 1: AI as a Threat

**The chapter's question:** could an AI system become dangerous because of its own goals, without anyone intending it?

### 1.1 Introduction

Written. No new subsections needed. Add citations for the Butler and Turing passages.

### 1.2 The Anthropomorphic Argument

Mostly written. One subsection is missing:

- **1.2.x What the model tells us about AI.** The predator–prey model ends without returning to AI. Say which parts carry over (selection pressure, trade-offs, runaway traits), which do not (genes, metabolism, death), and what evidence would show an AI system evolving these traits.

### 1.3 Power Seeking

Mostly written. Needed:

- **1.3.2 Related work.** This is the missing part 2. Cover the earlier arguments that capable agents seek resources and self-preservation, the formal results that followed, and the critics.
- **1.3.x Instrumental convergence.** Move the existing 4.1 here, since it is the informal version of the same claim.
- **1.3.x What the theorems do not prove.** They concern optimal policies over a spread of reward functions. Trained systems are not optimal, and their goals are not drawn at random.
- **Credit the source.** Parts 3 to 6 use the headings and definitions of Turner et al. (2021), which the page does not cite.

**Sources:** Turner et al. (2021), Optimal Policies Tend To Seek Power. Omohundro (2008), The Basic AI Drives. Carlsmith (2022), Is Power-Seeking AI an Existential Risk?

### 1.4 Proxy Gaming

- **1.4.1 Why we use proxies.** We cannot measure "helpful" or "healthy" directly, so we measure something nearby. Every training objective is a stand-in.
- **1.4.2 Goal misspecification.** Move the existing 4.2 here. Separate a badly written goal from a well-written goal that is measured badly.
- **1.4.3 Goodhart's law and its four forms.** Regressional, extremal, causal and adversarial, with one AI example for each.
- **1.4.4 Specification gaming in practice.** The boat race, plus three or four other documented cases. State for each what was asked, what was rewarded and what happened.
- **1.4.5 Proxy gaming in language models.** Flattery, padded answers, and coding agents that edit the tests instead of fixing the code. Show how reward rises while real quality falls.
- **1.4.6 Reward tampering.** The system changes the measurement itself. Explain why this gets more likely as systems gain access to their own environment.
- **1.4.7 Proxy gaming by people.** Exam scores, engagement metrics, sales targets. This shows the problem is about optimisation, not about machines.
- **1.4.8 What helps, and where it stops helping.** Several proxies at once, limits on how hard to optimise, human review, uncertainty about the goal.

**Sources:** Manheim and Garrabrant (2018), Categorizing Variants of Goodhart's Law. Gao et al. (2022), Scaling Laws for Reward Model Overoptimization. Skalse et al. (2022), Defining and Characterizing Reward Hacking.

### 1.5 Goal Drift

- **1.5.1 Three problems that look alike.** Misspecification (wrong goal given), misgeneralisation (wrong goal learned) and drift (right goal that later changes).
- **1.5.2 Goal misgeneralisation.** The agent keeps its skills in a new setting but pursues the wrong thing. Use the CoinRun example, where an agent learned to run right instead of to reach the coin.
- **1.5.3 Drift through further training.** Fine-tuning can weaken safety behaviour even when the new data is harmless, and narrow bad training can spread into broad bad behaviour.
- **1.5.4 Drift during use.** Long conversations, stored memory and self-written instructions can move an agent away from its original task.
- **1.5.5 When a means becomes an end.** How a sub-goal such as gaining money or influence can become valued for itself, with the human parallel.
- **1.5.6 Drift across populations.** Systems that spread best are not always the ones we would choose. Link back to the evolutionary model in 1.2.
- **1.5.7 New situations and sudden abilities.** Move the existing 4.5 here. Include the dispute over whether sudden jumps in ability are real or a product of how they are measured.
- **1.5.8 Spotting drift.** Fixed test sets over time, comparisons between versions, and the limits of both.

**Sources:** Langosco et al. (2022), Goal Misgeneralization in Deep Reinforcement Learning. Qi et al. (2023), Fine-tuning Aligned Language Models Compromises Safety. Betley et al. (2025), Emergent Misalignment. Hendrycks (2023), Natural Selection Favors AIs over Humans. Schaeffer et al. (2023), Are Emergent Abilities of Large Language Models a Mirage?

### 1.6 Deception

- **1.6.1 Sorting the terms.** Mistake, made-up answer, flattery, deception, and scheming. Give a test that separates each from the next.
- **1.6.2 Deception without intent.** Misleading behaviour can be learned simply because it scores well.
- **1.6.3 Deceptive alignment.** The argument that a system could behave well in training in order to be deployed. Set out each assumption it needs.
- **1.6.4 The evidence so far.** Game-playing systems that lied to win, models with hidden triggers that survived safety training, and models that acted differently when they believed they were being trained. Say what was set up by the researchers in each case.
- **1.6.5 Knowing it is being tested.** Models that recognise evaluations, and models that underperform on purpose. Explain what this does to every other safety test.
- **1.6.6 Targeted persuasion.** Keep to persuasion by the system for its own ends. Persuasion by people using AI belongs in 8.3.
- **1.6.7 Detecting deception.** Consistency checks, reading internal activations, watching reasoning traces, and planted test cases.
- **1.6.8 What this evidence does not show.** Many results come from artificial setups. Give the strongest sceptical reading.

**Sources:** Hubinger et al. (2019), Risks from Learned Optimization. Park et al. (2023), AI Deception: A Survey. Hubinger et al. (2024), Sleeper Agents. Greenblatt et al. (2024), Alignment Faking in Large Language Models. Meinke et al. (2024), Frontier Models are Capable of In-context Scheming. van der Weij et al. (2024), AI Sandbagging.

### 1.7 Agency

- **1.7.1 What agency means here.** Pursuing goals over time with limited supervision. It does not require consciousness.
- **1.7.2 From tool to agent.** A ladder of autonomy: answers, suggests, acts with approval, acts and reports, acts alone.
- **1.7.3 What makes a system more agentic.** Planning, memory, tools, permissions and time horizon.
- **1.7.4 How agency multiplies each earlier risk.** One short paragraph each for proxy gaming, drift and deception: the harm as a chatbot, then the harm as an agent.
- **1.7.5 Losing control slowly.** No takeover is needed. People hand over decisions one at a time until taking them back is impractical.
- **1.7.6 Correction and shutdown.** Why a goal-directed system may resist being switched off, and what it would take for it to accept correction.
- **1.7.7 The case against.** Narrow tools may be enough, agency may be a design choice, and markets may reject unreliable agents.
- **1.7.8 Summary and bridge.** This chapter assumed no human ill intent. Chapter 2 removes that assumption.

**Sources:** Hadfield-Menell et al. (2016), The Off-Switch Game. Chan et al. (2023), Harms from Increasingly Agentic Algorithmic Systems. Kulveit et al. (2025), Gradual Disempowerment. Soares et al. (2015), Corrigibility.

---

## Chapter 2: Human Misery

**The chapter's question:** how could people, using AI or neglecting it, make human life worse?

### 2.1 Introduction

- **2.1.1 From AI as actor to AI as instrument.** What changes from Chapter 1: a person now makes the decision and AI extends their reach.
- **2.1.2 Three routes to harm.** Misuse (someone intends it), accident (nobody intends it) and structural harm (everyone acts reasonably and the result is still bad).
- **2.1.3 Measuring misery.** How many people, how badly, for how long, whether it can be undone, and who carries it. Use these five measures through the chapter.
- **2.1.4 What does AI add?** For each harm, ask what was possible before. The useful quantity is the increase, not the harm itself.
- **2.1.5 Everyday harm and catastrophe.** Why slow, spread-out harm gets less attention, and how it can prepare the ground for larger failures.
- **2.1.6 A note on detail.** The chapter describes risks at the level of policy and leaves out operational detail. Tell the reader so.

**Sources:** Zwetsloot and Dafoe (2019), Thinking About Risks From AI: Accidents, Misuse and Structure. Hendrycks et al. (2023), An Overview of Catastrophic AI Risks. Weidinger et al. (2021), Ethical and Social Risks of Harm from Language Models.

### 2.2 Lessons from the Past

- **2.2.1 How to use history carefully.** What makes a comparison fair, and how to avoid picking only the cases that suit the argument.
- **2.2.2 When shortcuts become normal.** The Demon Core, Tokaimura and the Challenger launch: known risks that people got used to.
- **2.2.3 Near misses.** The 1962 submarine incident and the 1983 Soviet false alarm. One person's doubt prevented disaster. Ask what happens when that person is replaced by software.
- **2.2.4 When harm was known and hidden.** Tobacco and leaded petrol. What delayed action, and who profited from the delay.
- **2.2.5 When software hurt people.** The Therac-25 radiation machine and the 2010 stock market flash crash.
- **2.2.6 When progress came late to most people.** Early industrial Britain, where output grew for decades before ordinary wages did.
- **2.2.7 When media fuelled violence.** Radio in Rwanda in 1994, and what a cheaper, more personal medium could do.
- **2.2.8 What worked.** Smallpox eradication, the Montreal Protocol, and confidential reporting in aviation. Draw out what they shared.
- **2.2.9 Where the comparisons break.** AI copies at almost no cost, improves quickly, is built by private firms and has many legitimate uses.

**Reuse:** the "Vectors of Ruin" essay (`fallout`) covers the Demon Core, Tokaimura, Code Red, WannaCry, Unit 731 and the 2001 anthrax letters.

**Sources:** Vaughan (1996), The Challenger Launch Decision. Perrow (1984), Normal Accidents. Leveson and Turner (1993), An Investigation of the Therac-25 Accidents. Allen (2009), Engels' Pause.

### 2.3 Nuclear, Cyber and Biological Threat

- **2.3.1 A shared way to compare them.** Who can do it, what it costs, how hard it is to trace, how fast it spreads, and whether AI helps attackers or defenders more.
- **2.3.2 Nuclear: less time to think.** Faster warning and analysis can shorten the time leaders have to decide.
- **2.3.3 Nuclear: people in the chain.** What "human control" means when the human sees only what a system shows them, plus the risk of threatening second-strike forces.
- **2.3.4 Cyber: more attackers, faster attacks.** Automated discovery of flaws, more convincing phishing, and lower skill needed.
- **2.3.5 Cyber: hospitals, power and water.** Why old systems and slow patching matter more than clever attacks.
- **2.3.6 Biology: information and skill.** The debate over how much AI helps beyond existing sources. Hands-on laboratory skill has been a real barrier. Present studies on both sides.
- **2.3.7 Biology: design tools and screening.** Specialised biological models raise different questions from chatbots. Cover screening of DNA synthesis orders as a control point.
- **2.3.8 Combined threats.** A cyberattack during a pandemic, or false information during a nuclear alert.
- **2.3.9 How AI helps defenders.** Faster patching, outbreak detection and treaty verification. Judge the balance honestly.
- **2.3.10 What should be published?** The tension between open science and dangerous knowledge.

**Reuse:** `fallout` for the incidents. "Arms Race & Military AI" in `questions`.

**Sources:** Mouton et al. (2024), The Operational Risks of AI in Large-Scale Biological Attacks. Sandbrink (2023), Artificial Intelligence and Biological Misuse. Bostrom (2011), Information Hazards. Geist and Lohn (2018), How Might Artificial Intelligence Affect the Risk of Nuclear War?

**Check:** the latest published tests of biological and cyber uplift, and which safety levels developers currently apply.

### 2.4 Institutional Destabilization

- **2.4.1 What institutions do.** They let strangers trust each other. Courts, elections, money, science and the press all rest on shared belief that the process is fair.
- **2.4.2 Shared facts under pressure.** Cheap fake media, and the opposite problem: real evidence dismissed as fake.
- **2.4.3 News and public debate.** Falling revenue for reporting, floods of generated text, and answers without sources.
- **2.4.4 Courts and evidence.** Invented citations, doubtful recordings and automated risk scores.
- **2.4.5 Public services run by algorithm.** The Dutch childcare benefits scandal and Australia's Robodebt: thousands of people wrongly pursued by systems nobody could question.
- **2.4.6 Schools and science.** Assessment that no longer measures learning, and journals overwhelmed by generated papers.
- **2.4.7 Skills that fade.** Once staff can no longer do the work, the institution cannot check the machine or go back.
- **2.4.8 Institutions are slower than AI.** Laws take years and models change in months. This is the book's "institutional lag" theme.
- **2.4.9 What makes an institution hard to break.** Appeal rights, manual fallback, independent audit and slower steps on purpose.

**Sources:** Chesney and Citron (2019), Deep Fakes: A Looming Challenge for Privacy, Democracy, and National Security. Eubanks (2018), Automating Inequality. O'Neil (2016), Weapons of Math Destruction.

### 2.5 Concentration of Power

- **2.5.1 Why AI tends to concentrate.** High fixed costs, near-free copying, data advantages and scarce chips.
- **2.5.2 Power in companies.** A few firms control models, cloud, chips and distribution, often through partnerships instead of mergers.
- **2.5.3 Power in states.** Surveillance that once needed thousands of officials can be automated.
- **2.5.4 The lost veto.** Rulers have always needed soldiers, clerks and workers who could refuse. Automating those roles removes a quiet check on power. This is the most important argument in the section.
- **2.5.5 Seizing power with AI.** How a small group inside a government or company could gain control, and what secret loyalty in a system would mean.
- **2.5.6 Power between countries.** States without chips, energy or models may become dependent on those with them.
- **2.5.7 Lock-in.** Why AI could make a bad arrangement last far longer than past regimes did.
- **2.5.8 The opposite danger.** Spreading powerful AI widely helps against tyranny and also helps attackers. Set out the trade-off without pretending it is solved.
- **2.5.9 Checks that could work.** Competition law, split control, public oversight, transparency about who can instruct a system.

**Reuse:** "AI singleton scenario versus a diverse ecosystem" and "totalitarian regimes" in `questions`. The `1984` piece for an opening scene.

**Sources:** Acemoglu and Robinson (2012), Why Nations Fail. Davidson et al. (2025), AI-Enabled Coups. Zuboff (2019), The Age of Surveillance Capitalism.

---

## Chapter 3: Scaling Laws and Singularity

**The chapter's question:** how far could AI go, how fast, and how would we know?

### 3.1 Introduction to AGI

- **3.1.1 A short history of the idea.** Turing, the 1956 Dartmouth workshop, the AI winters and the return of general systems.
- **3.1.2 Competing definitions.** Human-level at most tasks, economically useful at most jobs, or quick to learn anything new. Show one system that passes one and fails another.
- **3.1.3 Levels instead of a finish line.** Separate how well a system performs, how widely, and how independently it acts.
- **3.1.4 Intelligence is not one thing.** Uneven ability: expert at some tasks and poor at simple ones.
- **3.1.5 Can tests detect it?** The Turing test, exam-style benchmarks and puzzle tests, and why each stops being useful.
- **3.1.6 AGI and superintelligence.** What the second term adds, and whether there would be much time between them.
- **3.1.7 Why the definition matters.** Contracts, laws and public fear all depend on it.

**Reuse:** `bloxt` opens with Dartmouth, Selfridge and Solomonoff.

**Sources:** Turing (1950), Computing Machinery and Intelligence. Morris et al. (2023), Levels of AGI. Chollet (2019), On the Measure of Intelligence. Legg and Hutter (2007), Universal Intelligence.

### 3.2 Development of AGI

- **3.2.1 The main routes.** Scaling language models, learning by trial and error, models that simulate the world, mixes of logic and learning, and brain emulation.
- **3.2.2 The three inputs.** Computing power, data and better algorithms, and how much each has contributed.
- **3.2.3 After pretraining.** Learning from feedback, reasoning before answering, tools and memory.
- **3.2.4 What is still missing?** Learning on the job, reliable long tasks, physical skill and original research. Give the evidence for and against each.
- **3.2.5 What could slow it down.** Data, electricity, chip supply, money, or public opposition.
- **3.2.6 AI that builds AI.** How much research is already automated, and why this step matters more than any benchmark.
- **3.2.7 Task length as a measure.** Tracking how long a task a system can finish alone, with the method's weaknesses.
- **3.2.8 Forecasts and their record.** What experts have predicted, how wrong they have been in both directions, and how to state uncertainty.
- **3.2.9 The sceptics.** The best arguments that current methods will not get there.

**Sources:** Sutton (2019), The Bitter Lesson. LeCun (2022), A Path Towards Autonomous Machine Intelligence. Grace et al. (2024), Thousands of AI Authors on the Future of AI. Kwa et al. (2025), Measuring AI Ability to Complete Long Tasks.

**Check:** current task-length results and survey dates.

### 3.3 Sentience

- **3.3.1 Four words people mix up.** Intelligence, consciousness, sentience and self-awareness.
- **3.3.2 The hard problem, briefly.** Why explaining behaviour may not explain experience.
- **3.3.3 What the main theories say about machines.** Global workspace, integrated information, higher-order and recurrent processing theories. Give each one's verdict on today's systems.
- **3.3.4 The classic objections.** Searle's Chinese Room and Penrose's argument, with the standard replies.
- **3.3.5 Why asking the model does not settle it.** It learned from human writing about feelings, so it would speak this way whether or not anything is felt.
- **3.3.6 Looking for indicators.** A checklist drawn from the theories, and how current systems score.
- **3.3.7 Two ways to be wrong.** Ignoring a being that suffers, or giving moral weight to something that does not. Compare the costs.
- **3.3.8 What to do while unsure.** Low-cost precautions. Leave rights and duties to 7.5.

**Reuse:** `news` covers Searle and Penrose. `dys` could supply a short fictional opening.

**Sources:** Searle (1980), Minds, Brains, and Programs. Chalmers (1995), Facing Up to the Problem of Consciousness. Butlin et al. (2023), Consciousness in Artificial Intelligence. Long et al. (2024), Taking AI Welfare Seriously.

### 3.4 Pre and Post Singularity

- **3.4.1 Where the word came from.** Von Neumann, Good, Vinge and Kurzweil each meant something different.
- **3.4.2 The intelligence explosion argument.** Lay it out as numbered steps, so readers can see which one they doubt.
- **3.4.3 The feedback loops.** Better software, better chips, and more factories. Each runs at its own speed.
- **3.4.4 Fast or slow?** What years, months or days would each look like, and what evidence points to which.
- **3.4.5 Before: warning signs.** Observable signals, such as AI doing most AI research, and who should be watching for them.
- **3.4.6 Before: what must be ready.** Security, tested safety methods, agreements between states, and authority to pause.
- **3.4.7 After: what could change.** Science, the economy, government and the place of human work.
- **3.4.8 After: why prediction fails.** How to reason about a future we cannot model, using what would stay fixed, such as physical limits.
- **3.4.9 The case against.** Diminishing returns, slow physical experiments, and economic data that show no sign of it yet.

**Reuse:** `news` covers Vinge and instrumental convergence.

**Sources:** Good (1965), Speculations Concerning the First Ultraintelligent Machine. Vinge (1993), The Coming Technological Singularity. Chalmers (2010), The Singularity: A Philosophical Analysis. Nordhaus (2021), Are We Approaching an Economic Singularity?

### 3.5 Scaling Laws and Ultra Futuristic Take

- **3.5.1 What a scaling law is.** Error falls smoothly as size, data and compute grow. Explain the power law with one plot.
- **3.5.2 The key results.** The 2020 laws, and the 2022 correction showing that models had been trained on too little data.
- **3.5.3 Lower error is not the same as ability.** Why a smooth curve can hide jumps in what a model can do.
- **3.5.4 New kinds of scaling.** Spending more compute on feedback training and on thinking time.
- **3.5.5 Does safety scale?** Whether oversight and robustness improve at the same rate as ability. This is the section's link to the rest of the book.
- **3.5.6 Where the curves could bend.** Data, power, cost and chip supply, with rough numbers and dates.
- **3.5.7 Physical limits.** The minimum energy of computation and how far today's machines are from it.
- **3.5.8 The far future.** Self-copying probes, star-scale energy use and minds running on computers. Mark each idea as established physics, plausible engineering or speculation.
- **3.5.9 Why think 100 to 300 years ahead?** What long-range thinking can and cannot give us.

**Sources:** Kaplan et al. (2020), Scaling Laws for Neural Language Models. Hoffmann et al. (2022), Training Compute-Optimal Large Language Models. Landauer (1961), Irreversibility and Heat Generation in the Computing Process. Engels et al. (2025), Scaling Laws For Scalable Oversight.

### 3.6 A Utopia or Dystopia

- **3.6.1 More than two endings.** Place futures on two axes: how much wealth there is, and how widely power is shared.
- **3.6.2 Abundance.** Cured diseases, cheap energy and free time. Say what has to go right, not only what would be nice.
- **3.6.3 The problem of meaning.** What people do when nothing needs them.
- **3.6.4 Comfortable captivity.** Material plenty with no real say in how life is run.
- **3.6.5 Permanent tyranny.** A regime that cannot be overthrown. Refer to 2.5.
- **3.6.6 Slow loss of influence.** No villain and no single bad day, only decisions that stop needing us.
- **3.6.7 Extinction.** State the argument and the range of expert estimates without theatrics.
- **3.6.8 Muddling through.** The middle outcome, which is often left out: uneven, unfair and survivable.
- **3.6.9 Whose utopia?** One group's ideal can be another's nightmare. Why keeping options open may beat choosing a destination.
- **3.6.10 Working backwards.** For the better outcomes, list what has to be decided this decade. This leads into Chapters 4 to 6.

**Sources:** Bostrom (2024), Deep Utopia. Tegmark (2017), Life 3.0. Amodei (2024), Machines of Loving Grace. Ord (2020), The Precipice.

---

## Chapter 4: Agentic AI Systems

**The chapter's question:** what new risks appear when AI systems act, and act on each other?

### 4.1 Introduction to Agentic AI Systems

- **4.1.1 What an agent is.** A model running in a loop: observe, decide, act, check.
- **4.1.2 The parts.** Model, instructions, memory, tools, permissions and the surrounding software. Risk can enter at each.
- **4.1.3 Levels of autonomy.** Reuse the ladder from 1.7.2 and give a real product type for each level.
- **4.1.4 From one agent to many.** One agent with tools, a manager with workers, agents that debate, open markets and swarms.
- **4.1.5 How agents connect.** Shared protocols for tools and for messages between agents, and the trust each one assumes.
- **4.1.6 Where agents work today.** Coding, customer service, research and office tasks. Say how reliable each is.
- **4.1.7 Why small errors grow.** An agent that is 99% reliable per step finishes 100 steps without error only about 37% of the time.
- **4.1.8 A running example.** Introduce one system, such as a company's purchasing agents, and use it in every later section.

**Reuse:** "Agentic AI Technology — My Perspective" (`blog.html`). "AI Agents & Malicious Use Cases" in `questions`.

**Sources:** Yao et al. (2022), ReAct: Synergizing Reasoning and Acting in Language Models. Park et al. (2023), Generative Agents. Wang et al. (2023), A Survey on Large Language Model based Autonomous Agents.

### 4.2 Collective Action Problem

- **4.2.1 When sensible choices add up badly.** The prisoner's dilemma, the shared pasture and the stag hunt, each in a paragraph.
- **4.2.2 Between developers.** Racing: every lab would prefer to slow down, and none wants to do it alone.
- **4.2.3 Between deployed agents.** Agents that each serve their user can drain a shared resource, such as bandwidth, appointments or attention.
- **4.2.4 What experiments show.** How language model agents behave in shared-resource games, and how sensitive that is to the setup.
- **4.2.5 Selection pressure.** Agents that cut corners may be the ones that get copied. Refer to 1.5.6.
- **4.2.6 How people solved this.** Elinor Ostrom's findings on communities that manage shared resources well.
- **4.2.7 Tools for agents.** Reputation, binding commitments, fees, and rules built into the platform.
- **4.2.8 Where the tools fail.** Fake identities, copies that vote together, and participants outside the rules.

**Reuse:** "collective action problems" and "How can game theory help" in `questions`. The coordination argument in `blogdragon`.

**Sources:** Hardin (1968), The Tragedy of the Commons. Ostrom (1990), Governing the Commons. Armstrong et al. (2016), Racing to the Precipice. Piatti et al. (2024), Cooperate or Collapse.

### 4.3 Cooperation, Coordination, Communication and Collusion

- **4.3.1 Four different things.** Cooperation shares a benefit, coordination matches actions, communication passes information, and collusion helps insiders at the expense of others.
- **4.3.2 Cooperation.** Repeated games, reciprocity, and why agents that never meet again may defect.
- **4.3.3 Coordination.** Shared conventions, and the danger when identical agents all make the same choice at once.
- **4.3.4 Communication.** Plain language, structured messages, and private codes that emerge in training.
- **4.3.5 Hidden messages.** Agents passing information inside ordinary-looking text, and what that does to monitoring.
- **4.3.6 Collusion without agreement.** Pricing algorithms that learned to keep prices high without being told to.
- **4.3.7 When the watcher colludes.** An AI that reviews another AI may let it off, especially if both are copies of the same model.
- **4.3.8 When cooperation is the problem.** More capable cooperation is good for users and bad for oversight. Discuss who should want what.
- **4.3.9 Detecting and preventing collusion.** Mixed models, limited channels, random audits, and rewards for reporting.

**Sources:** Dafoe et al. (2020), Open Problems in Cooperative AI. Axelrod (1984), The Evolution of Cooperation. Calvano et al. (2020), Artificial Intelligence, Algorithmic Pricing, and Collusion. Motwani et al. (2024), Secret Collusion among AI Agents. Hammond et al. (2025), Multi-Agent Risks from Advanced AI.

### 4.4 Evaluation and Monitoring

Keep this to agents and groups of agents. Testing a single model belongs in 5.2.

- **4.4.1 Why testing agents is harder.** They change their environment, runs differ each time, and success can hide a harmful path.
- **4.4.2 Testing what they can do.** Benchmarks for coding, web use and long tasks, and what each leaves out.
- **4.4.3 Judging the path, not only the result.** Did the agent exceed its permissions, hide an error, or take a shortcut?
- **4.4.4 Testing the group.** Safe agents can form an unsafe system. Measure fairness, stability and recovery from failure.
- **4.4.5 Records.** What to log, for how long, and how to trace one outcome back through many agents.
- **4.4.6 Watching live systems.** Automatic alerts, spending limits, and a second model as reviewer.
- **4.4.7 People as monitors.** Alert fatigue, approval by habit, and how many agents one person can really supervise.
- **4.4.8 Learning from incidents.** What an incident report should contain, and who should receive it.

**Sources:** Jimenez et al. (2023), SWE-bench. Zhou et al. (2023), WebArena. Chan et al. (2024), Visibility into AI Agents.

### 4.5 Red Teaming and Destabilising Dynamics

- **4.5.1 The threat model.** Who attacks, what they can reach, and what they want.
- **4.5.2 Instructions hidden in content.** Web pages, emails and files that take over an agent. Explain why models struggle to separate data from commands.
- **4.5.3 Poisoned tools and memory.** An attack planted today that triggers weeks later.
- **4.5.4 Spread between agents.** One compromised agent passing the problem to others.
- **4.5.5 Cascades.** Fast systems reacting to each other, with the 2010 flash crash as the model case.
- **4.5.6 Feedback loops.** Agents acting on content produced by other agents until errors become accepted facts.
- **4.5.7 How to test safely.** Isolated copies, fake accounts, simulated users and limits on scope.
- **4.5.8 Circuit breakers.** Automatic pauses, rate limits, and designs that fail gently.
- **4.5.9 After the test.** Ranking findings, fixing causes, retesting and responsible disclosure.

**Reuse:** "Swarm AI Safety" and "Red Teaming & Robustness" in `questions`.

**Sources:** Greshake et al. (2023), Not What You've Signed Up For. Gu et al. (2024), Agent Smith. Kirilenko et al. (2017), The Flash Crash: High-Frequency Trading in an Electronic Market.

### 4.6 Governance and Ethics

Keep this to agents. General AI policy belongs in Chapter 6.

- **4.6.1 Who is responsible?** User, developer, deployer or tool provider. Use the running example to show how blame gets lost.
- **4.6.2 Agents and the law of agency.** What human agents owe the people they act for, and what carries over.
- **4.6.3 Identity.** Agent IDs, proof of who an agent acts for, and the privacy cost.
- **4.6.4 Permissions.** Least access, expiry dates, spending caps, and which actions always need a person.
- **4.6.5 Telling people.** When someone has a right to know they are dealing with an agent.
- **4.6.6 Loyalty and conflict.** What an agent should do when its user's request harms a third party.
- **4.6.7 Shared infrastructure.** Registries, dispute handling and ways to reverse transactions.
- **4.6.8 A minimum standard.** End with a one-page checklist for deploying an agent.

**Sources:** Shavit et al. (2023), Practices for Governing Agentic AI Systems. Chan et al. (2025), Infrastructure for AI Agents. Kolt (2025), Governing AI Agents.

---

## Chapter 5: Safe AI and Evaluation

**The chapter's question:** what can engineers do today to make AI systems safe, and how well does it work?

### 5.1 Alignment

- **5.1.1 What alignment means.** Doing what we intend, not only what we say. Separate aligned with the user, the developer and society.
- **5.1.2 Two halves of the problem.** Choosing the right objective, and making sure the system really learns it.
- **5.1.3 Whose values?** Instructions, preferences, wellbeing or shared principles, and how to handle real disagreement.
- **5.1.4 Learning from human feedback.** How it works step by step, why it succeeded and where it fails.
- **5.1.5 Learning from written principles.** Constitutions, model specifications and AI-generated feedback.
- **5.1.6 Simpler and newer variants.** Direct preference training, and training models to reason about rules before answering.
- **5.1.7 Overseeing systems smarter than us.** Debate, breaking tasks into checkable parts, and weak supervisors training strong models.
- **5.1.8 How would we know it worked?** Good behaviour in tests fits both an aligned model and a deceptive one. Refer to 1.6.
- **5.1.9 Open problems.** A short, honest list.

**Reuse:** the "Alignment of Language Models" and "Adversarial Alignment" essays on the blog index.

**Sources:** Christiano et al. (2017), Deep Reinforcement Learning from Human Preferences. Ouyang et al. (2022), Training Language Models to Follow Instructions with Human Feedback. Bai et al. (2022), Constitutional AI. Gabriel (2020), Artificial Intelligence, Values, and Alignment. Casper et al. (2023), Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback. Burns et al. (2023), Weak-to-Strong Generalization.

### 5.2 Evaluation

- **5.2.1 What an evaluation is for.** Comparing models, tracking progress, or deciding whether to release. Each needs a different design.
- **5.2.2 Three questions.** Can it do harm? Would it? Do the safeguards hold?
- **5.2.3 Testing for dangerous abilities.** Biology, cyber, persuasion, autonomy and self-copying, described at the level of method.
- **5.2.4 Building a good benchmark.** Clear target, realistic tasks, hidden test data and a human baseline.
- **5.2.5 How benchmarks go wrong.** Leaked answers, saturated scores and tuning to the test.
- **5.2.6 Finding the ceiling.** Weak prompting understates ability. How much effort is enough before saying a model cannot do something?
- **5.2.7 The statistics.** Sample size, error bars and run-to-run variation.
- **5.2.8 Models as judges.** Cheap and fast, with known biases.
- **5.2.9 From score to decision.** Thresholds set in advance, and safety cases that argue why a system is acceptable.
- **5.2.10 Who evaluates?** Internal teams, outside auditors and government institutes, and what access each needs.

**Reuse:** the evaluation section of `blogdragon`, especially testing at the ceiling instead of the average. The evaluation dashboard linked from the blog.

**Sources:** Shevlane et al. (2023), Model Evaluation for Extreme Risks. Phuong et al. (2024), Evaluating Frontier Models for Dangerous Capabilities. Miller (2024), Adding Error Bars to Evals. Clymer et al. (2024), Safety Cases.

### 5.3 Red Teaming

- **5.3.1 Where it comes from.** Military planning and computer security, and what changed for AI.
- **5.3.2 How it differs from evaluation.** Evaluation measures the known. Red teaming looks for the unknown.
- **5.3.3 Human red teams.** Choosing people, including domain experts and affected communities.
- **5.3.4 Automated red teams.** Models that search for failures in other models, and why they find narrow families of attack.
- **5.3.5 Types of jailbreak.** Role play, competing instructions, disguised text, many examples and optimised strings. Explain why each works, without recipes.
- **5.3.6 Looking for hidden goals.** Exercises where one team plants a flaw and another tries to find it.
- **5.3.7 When is it enough?** Coverage, diminishing returns, and why "we found nothing" is weak evidence.
- **5.3.8 Looking after the testers.** Repeated exposure to disturbing content does harm.
- **5.3.9 Reporting.** Severity, reproducibility, disclosure and legal protection for outside researchers.

**Sources:** Ganguli et al. (2022), Red Teaming Language Models to Reduce Harms. Perez et al. (2022), Red Teaming Language Models with Language Models. Wei et al. (2023), Jailbroken: How Does LLM Safety Training Fail? Marks et al. (2025), Auditing Language Models for Hidden Objectives.

### 5.4 Interpretability and Explainability

The order below merges your twelve empty headings in `interp.html` with the topics in `safety_tech/interp.md`.

- **5.4.1 Why look inside.** Written in `interp.html`.
- **5.4.2 Types of interpretability.** Built-in or added later, one prediction or the whole model, and tied to one model type or not.
- **5.4.3 Models you can read.** Linear regression, logistic regression, decision trees and support vector machines. Show how to read each, and where it misleads, such as with correlated inputs.
- **5.4.4 Explaining any model.** SHAP, LIME, counterfactuals, ICE and partial dependence plots, and causal methods. Use one dataset throughout so readers can compare.
- **5.4.5 Accuracy, tuning and clarity.** Whether there is a real trade-off, and how settings such as tree depth affect it.
- **5.4.6 Explaining deep networks.** Saliency, attention and activation maximisation are written. Add integrated gradients, and tests showing that some saliency maps barely depend on the model.
- **5.4.7 Circuits in vision models.** Curve detectors and how simple parts build complex ones.
- **5.4.8 Inside a transformer.** Written in `interp_test.html` and `temp.html`. Link them.
- **5.4.9 Features and superposition.** Why one neuron means many things, and how sparse autoencoders separate them.
- **5.4.10 Tracing circuits.** The four steps in your notes: choose a behaviour, define the graph, locate the parts, explain them.
- **5.4.11 Universality.** Do different models learn the same features? Set out what follows if they do and if they do not.
- **5.4.12 Reading and steering.** Probes that detect a concept, and edits that change behaviour.
- **5.4.13 Judging the methods.** Is an explanation faithful, complete and useful to a person? These are three separate tests.
- **5.4.14 What this offers safety.** Realistic uses today, and why it is not yet a lie detector.

**Sources:** Molnar (2019), Interpretable Machine Learning. Rudin (2019), Stop Explaining Black Box Machine Learning Models for High Stakes Decisions. Adebayo et al. (2018), Sanity Checks for Saliency Maps. Olah et al. (2020), Zoom In: An Introduction to Circuits. Elhage et al. (2022), Toy Models of Superposition. Zou et al. (2023), Representation Engineering.

### 5.5 Monitoring and Oversight

- **5.5.1 Four moments to watch.** During training, before release, while running and after an incident.
- **5.5.2 Filters on input and output.** What they catch, what they miss, and the cost of blocking harmless requests.
- **5.5.3 Reading the model's reasoning.** Useful now, but the written reasoning can differ from the real cause, and training on it may teach concealment.
- **5.5.4 Reading internal signals.** Simple detectors on activations as a second, independent check.
- **5.5.5 People in the loop.** Automation bias, and what a person needs in order to disagree: time, information and authority.
- **5.5.6 Watching usage without spying.** Finding misuse across many accounts while protecting privacy.
- **5.5.7 Incident reporting.** What to report, to whom, and lessons from aviation.
- **5.5.8 Attacks on the monitor.** Assume the system being watched may learn what triggers an alert.

**Reuse:** `bloxt` covers unfaithful reasoning traces in depth.

**Sources:** Turpin et al. (2023), Language Models Don't Always Say What They Think. Korbak et al. (2025), Chain of Thought Monitorability. Lanham et al. (2023), Measuring Faithfulness in Chain-of-Thought Reasoning.

### 5.6 Robustness and Reliability

- **5.6.1 Two different promises.** Robust means it holds under attack or change. Reliable means it works every ordinary day.
- **5.6.2 When the world changes.** New hospitals, new slang, new weather. Kinds of shift and how to test for them.
- **5.6.3 Adversarial examples.** Tiny changes that flip an answer, and why defences keep failing.
- **5.6.4 Guarantees.** Lipschitz bounds and certified robustness, including why they are hard to scale.
- **5.6.5 Poisoned data and back doors.** How little bad data can be enough, and how to check sources.
- **5.6.6 Knowing when it does not know.** Calibration, refusing to answer, and handing over to a person.
- **5.6.7 Made-up answers.** Why they happen, what reduces them, and where they are unacceptable.
- **5.6.8 Borrowing from engineering.** Backups, safe defaults, graceful failure and independent layers.
- **5.6.9 Robustness against alignment.** A model can be very reliable at the wrong thing.

**Reuse:** "A Healthy AI is more accurate" (`draftnormal`) covers Lipschitz bounds. "Adversarial Robustness" on the blog index.

**Sources:** Goodfellow et al. (2014), Explaining and Harnessing Adversarial Examples. Madry et al. (2017), Towards Deep Learning Models Resistant to Adversarial Attacks. Hendrycks et al. (2021), Unsolved Problems in ML Safety. Carlini et al. (2023), Poisoning Web-Scale Training Datasets is Practical.

### 5.7 Control and Interventions

- **5.7.1 Control and alignment.** Alignment makes a system want to behave. Control keeps things safe even if it does not.
- **5.7.2 Planning for an untrusted model.** Assume it is trying to get past you, then test whether your safeguards hold.
- **5.7.3 Using weaker, trusted models.** A trusted model reviews a stronger one, and people check only the suspicious cases.
- **5.7.4 Limits on access.** Sandboxes, least privilege, network limits and separate approval for risky steps.
- **5.7.5 Stopping a system.** Shutdown, rollback and pausing copies that run in many places.
- **5.7.6 Changing a model.** Steering, editing facts and removing knowledge, with evidence on how often removed knowledge comes back.
- **5.7.7 Protecting the weights.** Once stolen, a model cannot be recalled.
- **5.7.8 Release in stages.** Small groups first, with conditions for moving forward or back.
- **5.7.9 The emergency plan.** Who decides, how fast, and whether it has been rehearsed.
- **5.7.10 How long will control last?** Why these methods weaken as systems outgrow their overseers.

**Sources:** Greenblatt et al. (2023), AI Control: Improving Safety Despite Intentional Subversion. Nevo et al. (2024), Securing AI Model Weights. Orseau and Armstrong (2016), Safely Interruptible Agents.

---

## Chapter 6: AI Governance

**The chapter's question:** who should decide how AI is built and used, and how can those decisions be enforced?

### 6.1 Introduction to AI Governance

- **6.1.1 What governance is.** Laws, standards, company rules, contracts and social norms. Law is only one part.
- **6.1.2 Why the market is not enough.** Harm to outsiders, hidden information, and racing.
- **6.1.3 The timing trap.** Early on we do not know what to regulate. Later it is too entrenched to change.
- **6.1.4 Who is involved.** Governments, companies, researchers, standards bodies, workers, civil society and users. Map who has power and who has a stake.
- **6.1.5 Where rules can attach.** Data, chips, training, release, use and aftermath.
- **6.1.6 The toolbox.** Bans, licences, disclosure, audits, liability, taxes and subsidies, with one strength and one weakness each.
- **6.1.7 Tensions to admit.** Speed and care, openness and security, national advantage and shared safety.

**Reuse:** "Governance Principles & Frameworks" in `questions`.

**Sources:** Collingridge (1980), The Social Control of Technology. Dafoe (2018), AI Governance: A Research Agenda. Anderljung et al. (2023), Frontier AI Regulation.

### 6.2 Frameworks for AI Governance

- **6.2.1 How to compare frameworks.** Is it binding? Who does it cover? What triggers it? Who enforces it, and with what penalty? Use one table for the whole section.
- **6.2.2 Principles.** The OECD principles and similar lists. Easy to agree on and hard to apply.
- **6.2.3 Risk management standards.** The NIST framework and ISO/IEC 42001.
- **6.2.4 The EU AI Act.** Banned uses, high-risk uses, transparency duties, and rules for general-purpose models.
- **6.2.5 China.** Rules on recommendation systems, synthetic media and generative AI, aimed at specific services.
- **6.2.6 The United States.** Federal orders, agency powers and state laws, and how they conflict.
- **6.2.7 Other approaches.** The UK, Japan, India, Brazil and Singapore, and the Council of Europe treaty.
- **6.2.8 Models from other fields.** Aviation, medicine, nuclear power, finance and laboratory biosafety. State what each would look like for AI.
- **6.2.9 The gaps.** Open models, agents, military use and systems nobody has classified yet.

**Reuse:** `blogdragon` on biosafety levels and responsible scaling.

**Sources:** European Union (2024), Regulation (EU) 2024/1689. NIST (2023), AI Risk Management Framework. Council of Europe (2024), Framework Convention on Artificial Intelligence.

**Check:** EU application dates, US federal and state law, and India's guidelines. All have been changing.

### 6.3 Corporate Governance

- **6.3.1 Who runs an AI company.** Boards, founders, investors and cloud partners, and who can really stop a launch.
- **6.3.2 Unusual structures.** Non-profit control, public benefit corporations and long-term trusts, and how they have held up under pressure.
- **6.3.3 Frontier safety policies.** If a model reaches this ability, then these safeguards apply. Compare several companies' versions.
- **6.3.4 Inside the company.** Independent safety staff, internal audit, and a clear path to raise concerns.
- **6.3.5 Whistleblowers.** What people need to be able to speak, and what stops them.
- **6.3.6 Telling the public.** Model cards, system cards and incident disclosure, and what is usually left out.
- **6.3.7 Outside audits.** Access, independence and who pays.
- **6.3.8 Checking promises against records.** Take the voluntary commitments companies have made and see which were kept.
- **6.3.9 Where self-regulation ends.** The conditions under which it works, and why racing removes them.

**Reuse:** "Corporate Governance & Legal Structures" in `questions`. `callforpolicy.html` on pressure on labs.

**Sources:** Mitchell et al. (2019), Model Cards for Model Reporting. Raji et al. (2020), Closing the AI Accountability Gap. Schuett (2023), Three Lines of Defense Against Risks from AI.

**Check:** current company structures and safety policy versions.

### 6.4 Cross-Border and National Governance

- **6.4.1 Why one country is not enough.** Models, data and harms cross borders.
- **6.4.2 National choices.** One new regulator, or new duties for existing ones. Compare speed, skill and independence.
- **6.4.3 Safety and security institutes.** What they test, what power they have, and how they work together.
- **6.4.4 The summits.** Bletchley, Seoul, Paris and New Delhi: what each agreed and what followed.
- **6.4.5 The United Nations and other bodies.** The scientific panel and global dialogue, the G7 and the OECD.
- **6.4.6 Institutions to copy.** An atomic energy agency, a climate science panel or a shared research laboratory. Match each to the problem it would solve.
- **6.4.7 Can an AI treaty be checked?** What would have to be visible, such as chips, data centres and training runs.
- **6.4.8 Rivals who still cooperate.** Lessons from Cold War arms control for the United States and China.
- **6.4.9 The countries left out.** Most of the world has little say. What fair participation would involve.

**Sources:** Ho et al. (2023), International Institutions for Advanced AI. Trager et al. (2023), International Governance of Civilian AI. Shavit (2023), What Does It Take to Catch a Chinchilla?

**Check:** the latest summit outcomes and the state of the UN bodies.

### 6.5 Compute Governance

- **6.5.1 Why chips are a good lever.** Unlike data and ideas, they can be seen, counted and withheld, and few companies make them.
- **6.5.2 The supply chain in one page.** Design, lithography, fabrication, memory and cloud. Leave the geopolitics to 8.4.
- **6.5.3 Thresholds.** Using training compute to decide which models get extra scrutiny, and why the number ages quickly.
- **6.5.4 Reporting and customer checks.** What cloud providers could be asked to know about their largest customers.
- **6.5.5 Export controls.** Goals, evidence of effect, workarounds and side effects.
- **6.5.6 Controls built into hardware.** Location checks, usage records and limits, with the privacy and security risks.
- **6.5.7 Compute as a public good.** Access for universities, small firms and poorer countries.
- **6.5.8 What weakens the lever.** Efficient algorithms, distributed training, and compute spent at use time instead of training.
- **6.5.9 The danger in the tool.** Control over chips is itself concentrated power. Refer to 2.5.

**Sources:** Sastry et al. (2024), Computing Power and the Governance of Artificial Intelligence. Heim and Koessler (2024), Training Compute Thresholds. Pilz et al. (2023), Increased Compute Efficiency and the Diffusion of AI Capabilities.

---

## Chapter 7: AI Economics, Law and Ethics

**The chapter's question:** if AI works, who benefits, who is responsible, and what do we owe each other?

### 7.1 AI Ethics

- **7.1.1 Three ways to judge an action.** Results, duties and character, applied to one AI case.
- **7.1.2 From principles to practice.** Most published principles agree. The disagreement starts when two of them conflict.
- **7.1.3 Where bias comes from.** Data, labels, design choices and the way a system is used.
- **7.1.4 What "fair" means.** Several reasonable definitions cannot all be met at once. Work through a small example with numbers.
- **7.1.5 Privacy and consent.** Training on public writing, inferring private facts, and whether consent can be real.
- **7.1.6 Manipulation and autonomy.** The line between helping someone decide and deciding for them.
- **7.1.7 The hidden costs.** Data labellers, moderators, energy, water and minerals.
- **7.1.8 Ethics as decoration.** How to tell a real ethics process from a public relations one.

**Reuse:** the Fairlearn column (`fairness`). "AI Ethics & Societal Scale Risks" in `questions`.

**Sources:** Jobin et al. (2019), The Global Landscape of AI Ethics Guidelines. Kleinberg et al. (2016), Inherent Trade-Offs in the Fair Determination of Risk Scores. Buolamwini and Gebru (2018), Gender Shades. Crawford (2021), Atlas of AI.

### 7.2 Laws for Robots

- **7.2.1 Asimov's laws and why they fail.** The stories themselves were about the failures. Turn each into a modern technical problem.
- **7.2.2 Can a machine be a legal person?** Companies are. What that status is for, and why it might shield the people behind a machine.
- **7.2.3 Who pays when it goes wrong.** Negligence, product liability, strict liability and compulsory insurance.
- **7.2.4 Case study: self-driving cars.** Follow one real crash from event to legal outcome.
- **7.2.5 When software makes a promise.** Chatbots and agents that commit a company to something.
- **7.2.6 Who owns what AI makes?** Training on protected work, and whether output can be protected.
- **7.2.7 Crime without intent.** Criminal law looks for a guilty mind. What happens when there is none?
- **7.2.8 Weapons that choose targets.** Existing law of war, meaningful human control and the treaty debate.
- **7.2.9 Writing better laws.** Clear duties, evidence rules and review dates.

**Reuse:** `news` has a section on Asimov and Vinge.

**Sources:** Asimov (1950), I, Robot. Solum (1992), Legal Personhood for Artificial Intelligences. Bryson et al. (2017), Of, for, and by the People. Scharre (2018), Army of None.

**Check:** current copyright rulings and EU liability law.

### 7.3 Human-AI Augmentation

- **7.3.1 Tools that changed us.** Writing, clocks, calculators and maps. Each gave something and took something.
- **7.3.2 Replace or extend?** The same technology can do either. Who chooses, and what pushes them toward replacement?
- **7.3.3 What the studies show.** Where AI help raised output, where it made no difference and where it slowed experts down.
- **7.3.4 When people plus AI do worse.** Over-trust, under-trust and poor division of labour.
- **7.3.5 Losing the skill.** How beginners become experts if AI does the beginner's work.
- **7.3.6 Direct connection to the brain.** What brain implants do today, mainly for patients, kept apart from what is promised.
- **7.3.7 Privacy of thought.** Who may read, store or influence brain data.
- **7.3.8 Unequal enhancement.** If advantage can be bought, what happens to equal opportunity?
- **7.3.9 Are we still us?** Identity and responsibility when part of a decision is not yours.

**Reuse:** `sample` ("The Artist and the Algorithm", "The New Partnership"). `humans` as a short story to open with.

**Sources:** Brynjolfsson (2022), The Turing Trap. Noy and Zhang (2023), Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence. Vaccaro et al. (2024), When Combinations of Humans and AI Are Useful. Clark and Chalmers (1998), The Extended Mind.

### 7.4 Labour Displacement and Future Economy

- **7.4.1 Jobs are bundles of tasks.** Automation usually takes tasks first. Explain why this matters for predictions.
- **7.4.2 Two opposite effects.** Work that disappears, and new work that is created. Neither is guaranteed to win.
- **7.4.3 Reading the forecasts.** Why "exposed to AI" does not mean "will lose the job".
- **7.4.4 What has happened so far.** Evidence on hiring, wages and entry-level roles, with its limits.
- **7.4.5 Who is hit first.** By occupation, age, sex and country.
- **7.4.6 Lessons from earlier shifts.** Farming, weaving and manufacturing towns. Averages recovered while many people did not.
- **7.4.7 Is this time different?** What happens to wages if machines can do every task.
- **7.4.8 Growth: small or explosive?** Compare the modest and dramatic estimates and find the assumption that separates them.
- **7.4.9 What can be done.** Training, wage insurance, shorter hours and job guarantees, with evidence for each.
- **7.4.10 More than a wage.** Status, structure and friendship also come from work.

**Reuse:** "Economic Impacts & Labor Dynamics" in `questions`.

**Sources:** Acemoglu and Restrepo (2019), Automation and New Tasks. Eloundou et al. (2023), GPTs are GPTs. Acemoglu (2024), The Simple Macroeconomics of AI. Korinek and Suh (2024), Scenarios for the Transition to AGI.

**Check:** the newest employment data.

### 7.5 Morality and Life

This section asks what follows if AI might matter morally. Whether it is conscious belongs in 3.3.

- **7.5.1 Who counts, and why.** Feeling, reasoning, relationships or species. Test each on infants, animals and machines.
- **7.5.2 Being responsible and being owed.** A system might be one without the other.
- **7.5.3 Can a machine make a moral decision?** Machines in triage, sentencing and driving, and why a good outcome may not be enough.
- **7.5.4 If they can suffer.** Copying, pausing, resetting and deleting would each raise a new question.
- **7.5.5 Love and friendship with AI.** Comfort, dependence and design that profits from loneliness.
- **7.5.6 The dead who still talk.** Systems built from a dead person's messages: consent, grief and inheritance.
- **7.5.7 Decisions at the end of life.** AI in prognosis and care, and what should never be delegated.
- **7.5.8 What traditions say.** Several religious and philosophical views, each represented by its own voices.
- **7.5.9 Worth without usefulness.** If human value rested on being the most capable, we need a better reason. This is the heart of the chapter.

**Reuse:** `1984` ("AI confessions") and `dys` for fictional openings.

**Sources:** Singer (1975), Animal Liberation. Awad et al. (2018), The Moral Machine Experiment. Sebo (2025), The Moral Circle. Turkle (2011), Alone Together.

### 7.6 Distribution of Wealth

- **7.6.1 Where the money goes.** Wages, profits and rent, and how automation shifts income toward owners.
- **7.6.2 Who owns AI.** Shares, chips, data and land for data centres.
- **7.6.3 Winner takes most.** Why a few firms can capture gains across many industries.
- **7.6.4 Between countries.** Which countries could gain, and which could lose their route out of poverty.
- **7.6.5 Giving people income.** Basic income, what the trials found, and what trials cannot show.
- **7.6.6 Giving people ownership.** Public wealth funds, shares for all, and a claim on exceptional profits.
- **7.6.7 Giving people services.** Free health, education, housing or computing.
- **7.6.8 Paying for it.** Taxes on profit, capital, land, or computing, and how firms might avoid each.
- **7.6.9 The politics.** Why the time to agree may be before the wealth arrives, and before workers lose their bargaining power.

**Sources:** Piketty (2014), Capital in the Twenty-First Century. O'Keefe et al. (2020), The Windfall Clause. Korinek and Stiglitz (2017), Artificial Intelligence and Its Implications for Income Distribution and Unemployment.

### 7.7 Trade in the AI Era

- **7.7.1 Why countries trade.** Comparative advantage in one page, and what happens when AI changes who is good at what.
- **7.7.2 Thinking as an export.** Services that once needed local experts can be sold anywhere.
- **7.7.3 Model weights as goods.** They copy for free, can be stolen, and cannot be returned. How would you price or tax one?
- **7.7.4 Data across borders.** Local storage rules, privacy and trade secrets.
- **7.7.5 Machines that trade with machines.** Agents that negotiate and pay, and what a contract means between them.
- **7.7.6 Trade rules.** What existing agreements cover, and where AI fits badly.
- **7.7.7 Tariffs, bans and subsidies.** The return of industrial policy. Leave chips to 8.4.
- **7.7.8 The ladder pulled away.** Call centres and factories lifted earlier countries. What replaces them?
- **7.7.9 Three scenarios.** Open trade, rival blocs, and a few dominant suppliers.

**Reuse:** "AI Diplomacy" (`diplomacy`) covers trust, currency and weights as assets.

**Sources:** Rodrik (2016), Premature Deindustrialization. Goldfarb and Trefler (2018), AI and International Trade. Baldwin (2019), The Globotics Upheaval.

---

## Chapter 8: AI Diplomacy and Democracy

**The chapter's question:** can free societies stay free, and rival nations stay at peace, while AI changes the balance of power?

### 8.1 Introduction

- **8.1.1 Technology and world order.** Printing, railways, radio and nuclear weapons each changed who had power.
- **8.1.2 What kind of technology is AI?** Closer to electricity than to a weapon, which makes it harder to control.
- **8.1.3 The players.** Major powers, middle powers, companies as large as states, and international bodies.
- **8.1.4 Working vocabulary.** Sovereignty, deterrence, soft power, dependence and legitimacy.
- **8.1.5 The "AI race" as a story.** Who benefits from calling it a race, and how the word shapes decisions.
- **8.1.6 AI at the negotiating table.** How diplomats already use it, and what could go wrong.

**Reuse:** `diplomacy`. "Arms Race & Military AI" in `questions`.

**Sources:** Horowitz (2018), Artificial Intelligence, International Competition, and the Balance of Power. Ding (2024), Technology and the Rise of Great Powers.

### 8.2 Democratic Values in the Age of AI

- **8.2.1 What democracy needs.** Informed voters, fair elections, free speech, the rule of law and peaceful loss of power.
- **8.2.2 Elections.** Fake candidates, fake crowds and automated campaigning. Compare what was feared with what has been measured.
- **8.2.3 Free speech and machine speech.** Whether generated content deserves protection, and who moderates it.
- **8.2.4 The right to be left alone.** Face recognition, predictive policing and the effect of being watched.
- **8.2.5 Government by algorithm.** Reasons, appeal and accountability when a system decides.
- **8.2.6 Exporting control.** How surveillance technology spreads between governments, including from democracies.
- **8.2.7 AI that helps democracy.** Finding common ground, translating, and making law readable. Cover real experiments.
- **8.2.8 Public say over AI itself.** Citizens' assemblies and public input into how models behave.
- **8.2.9 A list of protections.** What to put in place before the next election, and before the next decade.

**Sources:** Tessler et al. (2024), AI Can Help Humans Find Common Ground in Democratic Deliberation. Huang et al. (2024), Collective Constitutional AI. Kreps and Kriner (2023), How AI Threatens Democracy. Feldstein (2021), The Rise of Digital Repression.

### 8.3 Power and Persuasion

Persuasion by people and states belongs here. Persuasion by a system for its own ends is in 1.6.

- **8.3.1 Three kinds of power.** Force, money and attraction, and how AI changes each.
- **8.3.2 How persuasive is AI?** What experiments show, including cases where it helped people drop false beliefs.
- **8.3.3 What makes it persuasive.** Evidence, volume, personal targeting or trust. The findings may surprise readers who expect targeting to matter most.
- **8.3.4 Influence campaigns.** Cheaper, multilingual and harder to trace. Use documented cases.
- **8.3.5 The assistant as gatekeeper.** One system answering billions of questions has quiet influence, whoever sets its defaults.
- **8.3.6 Companions.** Trust built over months is a new route to influence, especially over the young.
- **8.3.7 National models.** Systems trained to reflect one government's view of history.
- **8.3.8 AI in military decisions.** Advice that arrives faster than leaders can question it, and the risk of escalation.
- **8.3.9 Defences.** Content provenance, disclosure, media education and limits on political use, with evidence for each.

**Reuse:** "AI Persuasion & Disinformation at Scale" in `questions`.

**Sources:** Costello et al. (2024), Durably Reducing Conspiracy Beliefs through Dialogues with AI. Hackenburg et al. (2025), The Levers of Political Persuasion with Conversational AI. Rivera et al. (2024), Escalation Risks from Language Models in Military and Diplomatic Decision-Making. Goldstein et al. (2023), Generative Language Models and Automated Influence Operations.

### 8.4 AI Supply Chains

- **8.4.1 From sand to chatbot.** Follow one query backwards: app, model, data centre, electricity, chip, factory, machine, mineral.
- **8.4.2 The choke points.** Chip design, the Dutch firm that makes the most advanced lithography machines, and Taiwan's factories.
- **8.4.3 Taiwan.** Why it matters to everyone, and how it raises both the cost and the stakes of conflict.
- **8.4.4 Minerals.** Where key materials are mined and refined, and restrictions on their export.
- **8.4.5 Power and water.** Data centres as large consumers, and what that means for local people.
- **8.4.6 Export controls as diplomacy.** What the controls aim to do, how others have responded, and whether they speed up self-reliance.
- **8.4.7 Building at home.** "Sovereign AI" plans, and which are realistic.
- **8.4.8 People.** Researchers move too. Visas and universities are part of the supply chain.
- **8.4.9 Security.** Tampered hardware, stolen weights and single points of failure.
- **8.4.10 Does dependence keep the peace?** Shared reliance can prevent war or become a weapon.

**Reuse:** `signal` has sections on chips, choke points and who governs. `diplomacy` covers Taiwan, the Netherlands and South Korea.

**Sources:** Miller (2022), Chip War. Farrell and Newman (2019), Weaponized Interdependence. Khan et al. (2021), The Semiconductor Supply Chain.

**Check:** export rules, mineral restrictions and new factories. These change month to month.

### 8.5 Space Exploration and Scientific Method

- **8.5.1 Why space needs AI.** Signals take minutes to reach Mars, so machines must decide alone.
- **8.5.2 What AI does there now.** Rover navigation, choosing targets, finding planets and avoiding collisions.
- **8.5.3 Machines that go first.** Building, mining and repairing before people arrive, and the idea of self-copying probes.
- **8.5.4 Law beyond Earth.** The 1967 treaty was written for states, not for companies or autonomous machines.
- **8.5.5 Where is everybody?** The silence of the universe, and whether advanced technology tends to destroy its makers.
- **8.5.6 AI as a scientist.** Protein structures, mathematics and materials. Separate confirmed discoveries from announcements.
- **8.5.7 Laboratories that run themselves.** Robots that plan and carry out experiments, and who checks them.
- **8.5.8 Prediction without understanding.** If a model predicts perfectly and nobody knows why, is that science?
- **8.5.9 Keeping science honest.** Reproducibility, peer review and the risk of everyone asking the same questions.
- **8.5.10 Closing the book.** Return to the 100 to 300 year horizon. What is worth protecting, and what the reader can do.

**Sources:** Jumper et al. (2021), Highly Accurate Protein Structure Prediction with AlphaFold. Messeri and Crockett (2024), Artificial Intelligence and Illusions of Understanding in Scientific Research. Breiman (2001), Statistical Modeling: The Two Cultures. Bostrom (2003), Astronomical Waste. Hanson (1998), The Great Filter.

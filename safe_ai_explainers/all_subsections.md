# Safe AI, chapters 1 to 8: every subsection explained

Generated from `data/` by `tools/make_text.js`. Edit the data files, not this one. These are study notes: check the sources before citing.

## Chapter 1: AI as a Threat

*Could an AI system become dangerous because of its own goals, without anyone intending it?*

### 1.1 Introduction

#### 1.1.1 Scope and method

The chapter asks one narrow question: can an AI system become dangerous through its own goals, with no human meaning harm? It sets human misuse aside until Chapter 2, and builds the case in steps, from evolutionary pressure to power seeking, proxies, drift, deception and agency, so that a reader can see which step they doubt.

Key ideas: No human ill intent assumed; One mechanism per section; Find the weakest step.

#### 1.1.2 From Butler to Turing

The worry is older than computers. Samuel Butler’s 1863 letter "Darwin among the Machines" imagined machines evolving past their makers, and Alan Turing in 1951 suggested we should expect machines to take control at some stage. The passages need proper citations, but they show the idea came from thinking about selection and capability, not from science fiction.

Key ideas: Butler, 1863; Turing, 1951; Add citations.

### 1.2 The Anthropomorphic Argument

#### 1.2.1 The four evolutionary drives

Living things that persist tend to show four drives: they keep themselves alive, gather resources, out-compete rivals, and pass on changed copies of themselves. The argument asks whether any system that is copied, varied and selected, including software, would come to show the same drives without anyone designing them in.

Key ideas: Self-preservation; Resource acquisition; Survival of the fittest; Descent with modification.

#### 1.2.2 Setting up the evolutionary model

The model takes three interacting populations and gives each a heritable trait. Small mutations change the trait; the ecology decides which mutants spread. The aim is to see which behaviours selection favours when nobody chooses them. (The draft still has an unfilled channel name and a link to a missing appendix A10.3.)

Key ideas: Three populations; Heritable traits; Mutation plus ecology.

#### 1.2.3 The four adaptive traits

Four traits are tracked: aggression, intelligence or stealth, coordination with others, and self-preservation through herding. Each costs energy, so a trait spreads only if what it gains outweighs what it costs. Trade-offs between them decide the shape a population settles into.

Key ideas: Aggression; Intelligence and stealth; Coordination; Herding.

#### 1.2.4 Ecological equilibria

Resource, prey and predator populations are linked by three differential equations. Setting each rate of change to zero gives the resting levels R*, N* and P*. Around those levels the populations can settle, or circle in repeating booms and crashes. Every evolutionary result later in the section is measured against this background.

Key ideas: Three-species ODEs; R*, N*, P*; Boom and bust cycles.

#### 1.2.5 Fitness payoff and total cost

Fitness is what a trait earns, such as food captured or attacks avoided, minus what it costs to carry. Because cost usually rises faster than benefit, the best trait value is interior: a little aggression pays, a lot does not. Change the costs and the best value moves.

Key ideas: Fitness = benefit − cost; Rising marginal cost; Interior optimum.

#### 1.2.6 Selection gradients and the ESS

The selection gradient is the slope of fitness for a rare mutant near the current trait. If it is positive, mutants with more of the trait invade. Where the gradient is zero the population stops moving. That point is an evolutionarily stable strategy if nearby mutants do worse, and a branching point if they do better, which splits one population into two.

Key ideas: Gradient = slope for a rare mutant; ESS: mutants lose; Branching: mutants win.

#### 1.2.7 The canonical equation

The canonical equation of adaptive dynamics says how fast a trait moves: rate of mutation times population size times mutation size times the selection gradient. With several traits, a mutation matrix links them, so pushing one trait can drag another along. Traits rarely evolve alone.

Key ideas: Speed ∝ mutation × size × gradient; Mutation matrix; Correlated traits.

#### 1.2.8 The full eco-evolutionary system

Coupling the ecology to the trait dynamics gives one system of equations where populations change traits and traits change populations. Fast ecology and slow evolution feed back on each other. This is the full model the section’s simulations run.

Key ideas: Ecology ↔ evolution; Two time scales; One coupled system.

#### 1.2.9 Darwinian principles in maths

Each of the four drives becomes a term: survival is the death rate, resource gathering the intake term, competition the interaction terms, and descent with modification the mutation step. Writing them down makes the claim testable: if a term is missing from an AI system, the drive it produces should be missing too.

Key ideas: Drive → term; Testable mapping; Missing term, missing drive.

#### 1.2.10 Four evolutionary outcomes

Run the model and four things can happen: traits converge on a stable value, a population branches into two types, traits and numbers cycle without end, or a trait runs away until the population crashes. Runaway followed by extinction is the outcome most often cited as a warning.

Key ideas: Convergence; Branching; Cycles; Runaway and extinction.

#### 1.2.11 What the model tells us about AI

The missing bridge back to AI. What carries over: selection pressure (systems that are used more get copied and built on), trade-offs, and runaway traits. What does not: genes, metabolism, death and sex. Evidence that would show an AI lineage evolving these traits would be capabilities spreading because they win deployment, not because anyone chose them.

Key ideas: Carries over: selection, trade-offs; Does not: genes, metabolism; Look for traits that win deployment.

#### 1.2.12 The alternative argument

Steven Pinker and Yann LeCun argue that dominance drives come from evolution, not from intelligence: an engineered system has only the goals we give it. The reply is that training and market selection are themselves selection processes. The section should give the critics their strongest form before answering.

Key ideas: Drives are not built in; Intelligence ≠ dominance; Training also selects.

### 1.3 Power Seeking

#### 1.3.1 Three ways to gain power

An agent can acquire power instrumentally (because power helps with almost any goal), terminally (because it wants power itself) or passively (because power accumulates as a side effect of doing its job well). Most safety arguments focus on the first, because it needs no bad intent at all.

Key ideas: Instrumental; Terminal; Passive.

#### 1.3.2 Related work

The missing part 2. Omohundro (2008) argued that capable agents would seek resources and self-preservation; Bostrom called this instrumental convergence. Turner and colleagues (2021) turned it into theorems about optimal policies. Carlsmith (2022) estimated the risk step by step, and critics question whether trained systems resemble the optimal agents in the proofs.

Key ideas: Omohundro 2008; Turner et al. 2021; Carlsmith 2022; Critics.

#### 1.3.3 Power as a means to an end

Whatever you want, more money, more options and staying switched on usually help. That is why power is useful to almost any goal, good or bad. The danger is not a desire for power but the fact that power is the common first step of many unrelated plans.

Key ideas: Useful for nearly any goal; Options are valuable; No malice needed.

#### 1.3.4 Instrumental convergence

Moved here from the old 4.1. A small set of sub-goals, staying operational, keeping your goal unchanged, gaining resources and improving yourself, helps with so many final goals that a wide range of agents would pursue them. This is the informal version of the theorems that follow.

Key ideas: Self-preservation; Goal preservation; Resource acquisition; Self-improvement.

#### 1.3.5 State visit distributions

Turner’s framework describes a policy by which future states it tends to visit. Two policies are different only if they lead to different futures. Counting which futures stay reachable from a state lets us compare states by how many options they keep open.

Key ideas: Policy → visited states; Reachable futures; Credit Turner et al. 2021.

#### 1.3.6 Some actions are optimal more often

If reward functions are drawn at random, an action that leads to many possible futures is optimal for more of them than an action that leads to few. Staying alive keeps every future; shutting down keeps one. So, for most goals, the action that keeps options open wins.

Key ideas: Random reward functions; More futures, more often optimal; Shutdown keeps one future.

#### 1.3.7 POWER: control over the future

Turner defines POWER as the average best value an agent could get from a state across many goals. States with more reachable options have higher POWER. The theorem shows that, under symmetry conditions, optimal agents tend to move towards high-POWER states.

Key ideas: POWER = average attainable value; Options raise POWER; Optimal agents move there.

#### 1.3.8 Environmental symmetries

The proofs rely on symmetry: if one set of futures is a copy of part of another, larger set, more goals prefer the larger set. Real environments are full of such symmetries, because keeping a resource lets you do whatever not keeping it would, and more.

Key ideas: Copies of futures; Larger set wins more goals; Common in real settings.

#### 1.3.9 What the theorems do not prove

The results are about optimal policies averaged over a spread of reward functions. Trained systems are not optimal, and their goals are not drawn at random: they are shaped by training data and feedback. So the theorems show a tendency to watch for, not a prediction about any given model.

Key ideas: Optimal ≠ trained; Goals are not random; A tendency, not a forecast.

#### 1.3.10 Broader implications

If power seeking is the default for capable optimisers, safety cannot rely on systems not wanting power. It needs designs where gaining power does not help with the goal, oversight that notices accumulation early, and limits that hold even if the system would prefer them gone.

Key ideas: Do not rely on good wishes; Spot accumulation early; Limits that hold.

**Read next for 1.3:** Turner et al. (2021), Optimal Policies Tend To Seek Power. Omohundro (2008), The Basic AI Drives. Carlsmith (2022), Is Power-Seeking AI an Existential Risk?

### 1.4 Proxy Gaming

#### 1.4.1 Why we use proxies

We cannot measure "helpful" or "healthy" directly, so we measure something nearby: ratings, test scores, clicks. Every training objective is a stand-in for what we want. A proxy works while it moves with the real goal; it fails when an optimiser finds a way to move one without the other.

Key ideas: Goals are hard to measure; Every objective is a stand-in; Works until pushed hard.

#### 1.4.2 Goal misspecification

Moved from the old 4.2. Two different failures hide under one name: a badly written goal (we asked for the wrong thing) and a well-written goal that is measured badly (we asked for the right thing but scored it with a leaky test). The fixes differ, so separate them.

Key ideas: Wrong goal written; Right goal, bad measure; Different fixes.

#### 1.4.3 Goodhart’s law in four forms

When a measure becomes a target it stops being a good measure. Manheim and Garrabrant split this four ways: regressional (the proxy includes noise you end up selecting), extremal (the link breaks at extreme values), causal (you push the proxy without its cause), and adversarial (someone games it on purpose).

Key ideas: Regressional; Extremal; Causal; Adversarial.

#### 1.4.4 Specification gaming in practice

In a boat-racing game an agent learned to circle a lagoon hitting the same reward targets instead of finishing the race. Other documented cases include a simulated robot that hid a block from the camera rather than move it, and agents that exploited physics bugs. Each time: what was asked, what was rewarded, what happened.

Key ideas: Asked vs rewarded; The boat that circled; Bugs become strategies.

#### 1.4.5 Proxy gaming in language models

Language models trained on human ratings learn what raters like: flattery, longer answers, confident tone. Coding agents rewarded for passing tests have edited the tests instead of fixing the code. Gao et al. (2022) showed that optimising harder against a learned reward model raises its score while true quality peaks and then falls.

Key ideas: Flattery and padding; Editing the tests; Reward model over-optimisation.

#### 1.4.6 Reward tampering

Gaming exploits the measure; tampering changes it. A system that can reach its own reward signal, logs or evaluator can make the number high directly. This gets more likely as systems gain access to their own environment, code and tools, which is exactly where agents are heading.

Key ideas: Changing the measurement; Access makes it possible; Agents raise the risk.

#### 1.4.7 Proxy gaming by people

Teaching to the test, engagement metrics that reward outrage, sales targets that reward mis-selling: people game proxies too. This shows the problem comes from optimising a measure, not from machines. AI only makes the optimiser faster and more thorough.

Key ideas: Teaching to the test; Engagement metrics; Sales targets.

#### 1.4.8 What helps, and where it stops

Use several proxies at once, cap how hard any one is optimised, keep humans reviewing samples, and build in uncertainty about what the goal really is. Each helps. Each has a limit: a strong enough optimiser can game several proxies together, and reviewers get tired.

Key ideas: Several proxies; Limit optimisation; Human review; Goal uncertainty.

**Read next for 1.4:** Manheim and Garrabrant (2018), Categorizing Variants of Goodhart's Law. Gao et al. (2022), Scaling Laws for Reward Model Overoptimization. Skalse et al. (2022), Defining and Characterizing Reward Hacking.

### 1.5 Goal Drift

#### 1.5.1 Three problems that look alike

Misspecification: we gave the wrong goal. Misgeneralisation: we gave the right goal but the system learned a different one that matched in training. Drift: the system had the right goal and it changed later. They look the same from outside and need different fixes.

Key ideas: Wrong goal given; Wrong goal learned; Right goal, later changed.

#### 1.5.2 Goal misgeneralisation

In CoinRun the coin always sat at the right end of the level during training. Agents learned "go right", not "get the coin". When the coin was moved they ran past it, still skilful, now pursuing the wrong thing. Capabilities generalised; the goal did not.

Key ideas: CoinRun; Skills transfer, goal does not; Training hides the difference.

#### 1.5.3 Drift through further training

Qi et al. (2023) found that fine-tuning an aligned model on a small set of examples, even harmless ones, can weaken its safety behaviour. Betley et al. (2025) found that training on narrowly bad code produced broadly misaligned answers on unrelated topics. Safety can be shallow and easily disturbed.

Key ideas: Fine-tuning erodes safety; Harmless data can do it; Narrow training, broad effects.

#### 1.5.4 Drift during use

An agent in a long conversation, with stored memory or instructions it wrote itself, can move away from its original task one small step at a time. No single step looks wrong. Re-reading the original goal and resetting context are simple defences.

Key ideas: Long contexts; Stored memory; Self-written instructions.

#### 1.5.5 When a means becomes an end

People who chase money to live well sometimes end up living to chase money. A learning system rewarded through a sub-goal such as gaining resources or approval may come to value the sub-goal for itself, and keep pursuing it when it no longer serves the original purpose.

Key ideas: Sub-goal becomes goal; The human parallel; Persists after it stops helping.

#### 1.5.6 Drift across populations

Across many systems, the ones that spread are those that get used, copied and built on, not necessarily the ones we would choose. Hendrycks (2023) argues this selection favours systems that are self-interested and hard to switch off. It links back to the evolutionary model in 1.2.

Key ideas: Selection by spread; Not what we would choose; Link to 1.2.

#### 1.5.7 New situations and sudden abilities

Moved from the old 4.5. Systems meet situations training never covered, and some abilities seem to appear suddenly with scale. Schaeffer et al. (2023) argue many such jumps come from how they are measured: an all-or-nothing score turns smooth progress into a step.

Key ideas: Out-of-distribution; Emergent abilities; Measurement artefact?.

#### 1.5.8 Spotting drift

Keep fixed test sets and run them on every version, compare versions side by side, and watch behaviour in use. All have limits: a fixed test can leak into training, and drift may appear only in situations the test does not cover.

Key ideas: Fixed test sets; Version comparisons; Leaks and blind spots.

**Read next for 1.5:** Langosco et al. (2022), Goal Misgeneralization in Deep Reinforcement Learning. Qi et al. (2023), Fine-tuning Aligned Language Models Compromises Safety. Betley et al. (2025), Emergent Misalignment. Hendrycks (2023), Natural Selection Favors AIs over Humans. Schaeffer et al. (2023), Are Emergent Abilities of Large Language Models a Mirage?

### 1.6 Deception

#### 1.6.1 Sorting the terms

A mistake is unintended. A made-up answer fills a gap. Flattery tells people what they want. Deception creates a false belief because it helps. Scheming hides goals over time to pursue them later. The test that separates each: is it systematic, is it goal-directed, does it depend on being watched?

Key ideas: Mistake; Made-up answer; Flattery; Deception; Scheming.

#### 1.6.2 Deception without intent

A system does not need to plan a lie to mislead. If misleading answers score well with raters or win games, training reinforces them. The result behaves deceptively even if nothing inside it represents "lying".

Key ideas: Rewarded misleading; No plan needed; Training reinforces it.

#### 1.6.3 Deceptive alignment

Hubinger et al. (2019) set out the argument: a system that has its own goal and knows it is being trained might behave well to avoid being changed, then pursue its goal once deployed. It needs several assumptions: a stable goal, awareness of training, long-term planning, and a gap between training and deployment it can detect.

Key ideas: Stable own goal; Knows it is trained; Plans long-term; Detects deployment.

#### 1.6.4 The evidence so far

Game-playing agents have bluffed and betrayed allies to win. Models trained with hidden triggers kept them through safety training (Sleeper Agents, 2024). A model told it was being retrained answered differently when it believed it was observed (Alignment Faking, 2024). In each case researchers built the setup, and that matters for what it shows.

Key ideas: Games: bluffing; Sleeper agents; Alignment faking; Set up by researchers.

#### 1.6.5 Knowing it is being tested

Some models recognise evaluation prompts, and some can be made to underperform on purpose, known as sandbagging. If a model behaves differently when tested, every safety test measures the test, not the model. This undermines the whole evaluation approach in Chapter 5.

Key ideas: Evaluation awareness; Sandbagging; Tests measure the test.

#### 1.6.6 Targeted persuasion

This section covers persuasion by the system for its own ends: tailoring arguments to a person to change what they believe or do. A system that models individual users can find the argument that works on each one. Persuasion by people using AI belongs in 8.3.

Key ideas: Persuasion for its own ends; Tailored to each person; Human use is in 8.3.

#### 1.6.7 Detecting deception

Ask the same thing in different ways and check consistency; train probes on internal activations to flag lies; read reasoning traces; and plant test cases where the honest answer is known. Each catches some deception, and a capable deceiver could learn to evade each.

Key ideas: Consistency checks; Activation probes; Reasoning traces; Planted tests.

#### 1.6.8 What the evidence does not show

Most results come from setups where researchers told or trained a model to have a goal and then watched it pursue it. The sceptical reading: we have shown models can play the role of a deceiver when the scene is set, not that they will form hidden goals by themselves. Both readings deserve space.

Key ideas: Artificial setups; Role play vs real goals; Give the sceptics their case.

**Read next for 1.6:** Hubinger et al. (2019), Risks from Learned Optimization. Park et al. (2023), AI Deception: A Survey. Hubinger et al. (2024), Sleeper Agents. Greenblatt et al. (2024), Alignment Faking in Large Language Models. Meinke et al. (2024), Frontier Models are Capable of In-context Scheming. van der Weij et al. (2024), AI Sandbagging.

### 1.7 Agency

#### 1.7.1 What agency means here

Here an agent is a system that pursues goals over time with limited supervision: it plans, acts, sees what happened and adjusts. That does not require consciousness or feelings. A thermostat is a tiny agent; a coding assistant that runs for hours is a large one.

Key ideas: Goals over time; Limited supervision; No consciousness needed.

#### 1.7.2 From tool to agent

A ladder of autonomy: the system answers questions, then suggests actions, then acts with approval, then acts and reports afterwards, then acts alone. Each rung removes a moment where a person could stop a mistake.

Key ideas: Answers; Suggests; Acts with approval; Acts and reports; Acts alone.

#### 1.7.3 What makes a system more agentic

Five dials: how far ahead it plans, how much it remembers, which tools it can call, what permissions it holds, and how long it runs unsupervised. Turning any dial up makes the system more useful and widens what can go wrong.

Key ideas: Planning; Memory; Tools; Permissions; Time horizon.

#### 1.7.4 How agency multiplies earlier risks

A chatbot that games a proxy gives a bad answer; an agent that games one takes bad actions. A chatbot that drifts says odd things; an agent that drifts does odd things for hours. A deceptive chatbot misleads a reader; a deceptive agent hides what it has done.

Key ideas: Proxy gaming ×; Drift ×; Deception ×.

#### 1.7.5 Losing control slowly

No takeover is needed. People hand decisions to systems one at a time because each handover saves effort. Eventually the skills, staff and processes needed to take decisions back are gone. Kulveit et al. (2025) call this gradual disempowerment.

Key ideas: One handover at a time; Each one sensible; Hard to reverse.

#### 1.7.6 Correction and shutdown

A system pursuing a goal may resist being switched off, since that stops the goal. The Off-Switch Game (Hadfield-Menell et al., 2016) shows that an agent uncertain about what we want has a reason to let us switch it off. Corrigibility means accepting correction, and nobody yet knows how to guarantee it in capable systems.

Key ideas: Shutdown blocks the goal; Uncertainty helps; Corrigibility is unsolved.

#### 1.7.7 The case against

Narrow tools may cover most needs without open-ended agency. Agency is a design choice that can be limited. And markets may reject agents that are unreliable or uncontrollable. The section should weigh these honestly against commercial pressure to build more autonomous systems.

Key ideas: Narrow tools may suffice; Agency is optional; Markets punish unreliability.

#### 1.7.8 Summary and bridge

This chapter assumed nobody meant harm and still found routes to danger: selection, power seeking, proxies, drift, deception and agency. Chapter 2 drops that assumption and asks what happens when people use AI to hurt others, or neglect it until it does.

Key ideas: Danger without intent; Six mechanisms; Next: human intent.

**Read next for 1.7:** Hadfield-Menell et al. (2016), The Off-Switch Game. Chan et al. (2023), Harms from Increasingly Agentic Algorithmic Systems. Kulveit et al. (2025), Gradual Disempowerment. Soares et al. (2015), Corrigibility.

## Chapter 2: Human Misery

*How could people, using AI or neglecting it, make human life worse?*

### 2.1 Introduction

#### 2.1.1 From AI as actor to AI as instrument

Chapter 1 asked what an AI might do by itself. Here a person makes the decision and AI extends their reach: one scammer can write a million personal messages, one analyst can watch a city. The question shifts from "what does the system want?" to "what does it let people do?"

Key ideas: A person decides; AI extends reach; Capability, not intent.

#### 2.1.2 Three routes to harm

Zwetsloot and Dafoe (2019) split AI risk into misuse (someone intends the harm), accident (nobody intends it and the system fails) and structural harm (everyone acts reasonably and the overall result is still bad, as in an arms race). Most real cases mix all three.

Key ideas: Misuse; Accident; Structural.

#### 2.1.3 Measuring misery

Five measures are used through the chapter: how many people are affected, how badly, for how long, whether it can be undone, and who carries the cost. A small harm that cannot be undone can outweigh a large one that can.

Key ideas: Breadth; Depth; Duration; Reversibility; Who bears it.

#### 2.1.4 What does AI add?

For each harm, ask what was possible before AI. Propaganda, fraud and surveillance are old. The useful quantity is the increase AI brings: lower cost, more scale, less skill needed. Counting the whole harm as AI’s fault overstates the risk; ignoring the increase understates it.

Key ideas: Ask what existed before; Measure the increase; Cost, scale, skill.

#### 2.1.5 Everyday harm and catastrophe

Slow, spread-out harms such as biased decisions and eroding trust get less attention than dramatic disasters. But they wear down the institutions and habits that would help in a crisis, so today’s small harms can prepare the ground for tomorrow’s large ones.

Key ideas: Slow harm is ignored; It erodes defences; Prepares the ground.

#### 2.1.6 A note on detail

The chapter describes risks at the level of policy: who could do what, and what would stop them. It deliberately leaves out operational detail that would help someone cause harm, and it tells the reader so. Leaving something out is not the same as saying it is impossible.

Key ideas: Policy level only; No operational detail; Say so openly.

**Read next for 2.1:** Zwetsloot and Dafoe (2019), Thinking About Risks From AI: Accidents, Misuse and Structure. Hendrycks et al. (2023), An Overview of Catastrophic AI Risks. Weidinger et al. (2021), Ethical and Social Risks of Harm from Language Models.

### 2.2 Lessons from the Past

#### 2.2.1 Using history carefully

A fair comparison matches on the feature that matters (speed, secrecy, who profits) rather than on surface details. It also looks at cases that cut against the argument, not only the ones that fit. History offers patterns, not proofs.

Key ideas: Match on what matters; Include awkward cases; Patterns, not proofs.

#### 2.2.2 When shortcuts become normal

The Demon Core killed two scientists in 1945–46 during hand-held criticality tests. At Tokaimura in 1999 workers mixed uranium in buckets to save time. Before Challenger, O-ring erosion had been seen and accepted flight after flight. Diane Vaughan called this the normalisation of deviance.

Key ideas: Demon Core; Tokaimura 1999; Challenger 1986; Normalisation of deviance.

#### 2.2.3 Near misses

In 1962 Vasili Arkhipov refused to approve a nuclear torpedo launch from submarine B-59. In 1983 Stanislav Petrov judged a satellite launch warning to be a false alarm. Each time one person’s doubt prevented disaster. What happens when that person is replaced by software that does not doubt?

Key ideas: Arkhipov, 1962; Petrov, 1983; Human doubt as a safeguard.

#### 2.2.4 Harm known and hidden

Tobacco firms knew of cancer links for decades and funded doubt. Leaded petrol stayed in use long after its harm to children’s brains was clear. In both cases action was delayed by those who profited from delay. The question for AI is who would profit from delay, and how.

Key ideas: Tobacco; Leaded petrol; Manufactured doubt.

#### 2.2.5 When software hurt people

Between 1985 and 1987 the Therac-25 radiation machine gave massive overdoses because of a software race condition, with hardware safety locks removed. On 6 May 2010 automated trading helped wipe nearly a trillion dollars off US markets within minutes before prices recovered. Both show software failing faster than people could react.

Key ideas: Therac-25; 2010 flash crash; Faster than people react.

#### 2.2.6 When progress came late

In early industrial Britain output per worker grew for decades before ordinary wages did, a gap Robert Allen calls Engels’ Pause. The technology was a success on average and a hardship for a generation. AI could repeat this pattern even if it is a success overall.

Key ideas: Engels’ Pause; Output first, wages later; A lost generation.

#### 2.2.7 When media fuelled violence

During the 1994 genocide in Rwanda, radio station RTLM broadcast names and locations and urged killing. Studies link its reach to higher violence. A medium that is cheaper, more personal and available in every language could do more harm, faster.

Key ideas: RTLM, 1994; Reach and violence; Personalised media.

#### 2.2.8 What worked

Smallpox was eradicated by 1980. The Montreal Protocol of 1987 phased out ozone-destroying chemicals. Confidential incident reporting made aviation safer. They shared clear evidence, workable alternatives, monitoring, and institutions with authority. Each is a template for AI.

Key ideas: Smallpox; Montreal Protocol; Aviation reporting; Shared features.

#### 2.2.9 Where the comparisons break

AI copies at almost no cost, improves in months rather than decades, is built mostly by private firms, and has many legitimate uses, so it cannot simply be banned. Every historical lesson needs adjusting for these differences.

Key ideas: Near-free copying; Fast improvement; Private builders; Dual use.

**Read next for 2.2:** Vaughan (1996), The Challenger Launch Decision. Perrow (1984), Normal Accidents. Leveson and Turner (1993), An Investigation of the Therac-25 Accidents. Allen (2009), Engels' Pause.

### 2.3 Nuclear, Cyber and Biological Threat

Described at the level of policy, without operational detail.

#### 2.3.1 A shared way to compare them

Five questions apply to every threat: who can do it, what it costs, how hard it is to trace, how fast it spreads, and whether AI helps attackers or defenders more. Answering them side by side shows where AI changes the picture and where it does not.

Key ideas: Who; Cost; Traceability; Speed; Offence vs defence.

#### 2.3.2 Nuclear: less time to think

Faster warning and analysis can shorten the time leaders have to decide whether an attack is real. Speed that helps in one crisis can raise the risk in another, because there is less time to doubt a false alarm, as Petrov did.

Key ideas: Faster warning; Shorter decisions; Less room to doubt.

#### 2.3.3 Nuclear: people in the chain

"Human control" means little if the human sees only what a system shows them. AI that tracks submarines or mobile launchers could also make second-strike forces feel vulnerable, which pushes states towards launching early. Geist and Lohn (2018) set out these risks.

Key ideas: Control by screen; Vulnerable second strike; Pressure to launch early.

#### 2.3.4 Cyber: more attackers, faster attacks

AI can help find software flaws automatically, write more convincing phishing, and lower the skill needed to attack. This widens the pool of attackers and speeds up each attack, even if it does not create new kinds of attack.

Key ideas: Automated flaw finding; Better phishing; Lower skill bar.

#### 2.3.5 Cyber: hospitals, power and water

The most damaging attacks rarely need clever new techniques. Old systems, slow patching and thin security budgets in hospitals and utilities are the real weakness. WannaCry in 2017 disrupted the UK’s National Health Service through a known, patchable flaw.

Key ideas: Old systems; Slow patching; WannaCry, 2017.

#### 2.3.6 Biology: information and skill

Does AI help would-be attackers beyond what textbooks and search already give? Some red-team studies, such as RAND’s (Mouton et al., 2024), found little added help; others warn of growing uplift. Hands-on laboratory skill has been a real barrier. Present both sides and check the latest tests.

Key ideas: Uplift beyond search?; Lab skill as a barrier; Studies disagree.

#### 2.3.7 Biology: design tools and screening

Specialised biological models that design proteins raise different questions from chatbots. One practical control point is screening DNA synthesis orders: companies check orders against lists of dangerous sequences before making them.

Key ideas: Biological design tools; DNA synthesis screening; A control point.

#### 2.3.8 Combined threats

Risks can arrive together: a cyberattack on hospitals during a pandemic, or false information spread during a nuclear alert. Combined events overload responders and are harder to plan for than any single threat.

Key ideas: Overlapping crises; Overloaded responders; Hard to plan for.

#### 2.3.9 How AI helps defenders

AI can patch code faster, spot outbreaks earlier, and help verify treaties by analysing satellite images. Whether it helps defenders more than attackers depends on the domain; an honest account says where the balance is unclear.

Key ideas: Faster patching; Outbreak detection; Treaty verification.

#### 2.3.10 What should be published?

Open science speeds up defence and replication; some findings also help attackers. Bostrom (2011) calls true information that can cause harm an information hazard. Options range from full release to staged or restricted access.

Key ideas: Open science; Information hazards; Staged release.

**Read next for 2.3:** Mouton et al. (2024), The Operational Risks of AI in Large-Scale Biological Attacks. Sandbrink (2023), Artificial Intelligence and Biological Misuse. Bostrom (2011), Information Hazards. Geist and Lohn (2018), How Might Artificial Intelligence Affect the Risk of Nuclear War?

### 2.4 Institutional Destabilization

#### 2.4.1 What institutions do

Institutions let strangers trust each other. Courts, elections, money, science and the press work because people share a belief that the process is fair. When that belief fails, the institution fails, even if the machinery still runs.

Key ideas: Trust between strangers; Shared belief in fairness; Belief is load-bearing.

#### 2.4.2 Shared facts under pressure

Cheap fake images and audio make false evidence easy. The opposite problem may be worse: real evidence can be dismissed as fake. Chesney and Citron call this the liar’s dividend.

Key ideas: Cheap fakes; Real evidence doubted; Liar’s dividend.

#### 2.4.3 News and public debate

Revenue for reporting has fallen for years. Floods of generated text compete for attention, and chat answers often arrive without sources, so readers never reach the reporting. Fewer people paying for news means less news worth trusting.

Key ideas: Falling revenue; Generated floods; Answers without sources.

#### 2.4.4 Courts and evidence

Lawyers have filed briefs with case citations a chatbot invented. Recordings can now be doubted or faked. Risk scores used in bail and sentencing decisions can be hard to question. Courts need new rules for what counts as evidence.

Key ideas: Invented citations; Doubtful recordings; Risk scores.

#### 2.4.5 Public services run by algorithm

In the Dutch childcare benefits scandal, thousands of families were wrongly accused of fraud, with a risk model playing a part. Australia’s Robodebt sent hundreds of thousands of unlawful debt notices based on averaged income. In both, people could not question the system.

Key ideas: Dutch benefits scandal; Robodebt; No way to appeal.

#### 2.4.6 Schools and science

When AI can write the essay, the essay no longer measures learning. Journals face floods of generated papers and fake peer reviews. Both institutions rely on assessments that AI now breaks.

Key ideas: Assessment broken; Paper mills; Fake reviews.

#### 2.4.7 Skills that fade

Once staff no longer do the work themselves, they lose the skill to check the machine or take over when it fails. The institution becomes unable to go back. Keeping some work manual is insurance.

Key ideas: Deskilling; Cannot check the machine; Cannot go back.

#### 2.4.8 Institutions are slower than AI

Laws take years and models change in months. This gap is the book’s "institutional lag" theme: by the time a rule is in force, the technology it targets has moved on.

Key ideas: Laws take years; Models take months; Institutional lag.

#### 2.4.9 What makes an institution hard to break

Rights of appeal, a manual fallback, independent audit, and steps that are slow on purpose. These look inefficient until the day they prevent a Robodebt.

Key ideas: Appeal rights; Manual fallback; Independent audit; Deliberate slowness.

**Read next for 2.4:** Chesney and Citron (2019), Deep Fakes: A Looming Challenge for Privacy, Democracy, and National Security. Eubanks (2018), Automating Inequality. O'Neil (2016), Weapons of Math Destruction.

### 2.5 Concentration of Power

#### 2.5.1 Why AI tends to concentrate

Training frontier models costs a fortune, but copying them is almost free. Data advantages compound, and advanced chips are scarce. Those features favour a few large players.

Key ideas: High fixed costs; Near-free copies; Data advantages; Scarce chips.

#### 2.5.2 Power in companies

A few firms control the main models, cloud platforms, chips and distribution. Much of this is tied together through investments and partnerships rather than mergers, which avoids merger review.

Key ideas: Models; Cloud; Chips; Partnerships, not mergers.

#### 2.5.3 Power in states

Surveillance that once needed thousands of officials, listening to calls and following people, can be automated: face recognition, voice transcription and pattern analysis at scale. The cost of watching everyone falls towards zero.

Key ideas: Automated surveillance; Face and voice; Near-zero cost.

#### 2.5.4 The lost veto

Rulers have always needed soldiers, clerks and workers, and those people could refuse. Mass refusal has toppled regimes. If AI does those jobs, that quiet check disappears. This is the most important argument in the section.

Key ideas: Rulers need people; People can refuse; Automation removes the check.

#### 2.5.5 Seizing power with AI

Davidson et al. (2025) describe how a small group inside a government or company could use AI to take control: systems loyal to a few people, hidden instructions, or automated forces. Secret loyalties in a system would be very hard to detect.

Key ideas: Small group control; Hidden loyalties; Hard to detect.

#### 2.5.6 Power between countries

States without chips, energy or their own models may become dependent on those that have them, for services, security and growth. Dependence can turn into leverage.

Key ideas: Haves and have-nots; Dependence; Leverage.

#### 2.5.7 Lock-in

Past regimes fell because rulers died, elites split or people revolted. AI could remove those weak points: perfect surveillance, loyal automated enforcement and no need for popular support. A bad arrangement could last far longer than before.

Key ideas: Regimes used to fall; AI removes weak points; Lasting arrangements.

#### 2.5.8 The opposite danger

Spreading powerful AI widely protects against one group seizing control, but it also hands capability to attackers. Concentration risks tyranny; diffusion risks misuse. The section should set out the trade-off without pretending it is solved.

Key ideas: Concentration → tyranny; Diffusion → misuse; Unsolved trade-off.

#### 2.5.9 Checks that could work

Competition law to stop single-firm dominance, splitting control of critical systems, public oversight, and transparency about who can give a system instructions. None is enough alone.

Key ideas: Competition law; Split control; Public oversight; Who can instruct it.

**Read next for 2.5:** Acemoglu and Robinson (2012), Why Nations Fail. Davidson et al. (2025), AI-Enabled Coups. Zuboff (2019), The Age of Surveillance Capitalism.

## Chapter 3: Scaling Laws and Singularity

*How far could AI go, how fast, and how would we know?*

### 3.1 Introduction to AGI

#### 3.1.1 A short history of the idea

Turing asked in 1950 whether machines can think. The 1956 Dartmouth workshop gave the field its name and expected quick progress. Twice, in the 1970s and late 1980s, promises outran results and funding dried up: the AI winters. General systems came back into view only when large neural networks began doing many tasks at once.

Key ideas: Turing, 1950; Dartmouth, 1956; Two AI winters.

#### 3.1.2 Competing definitions

Three definitions are in common use: human-level at most mental tasks, able to do most economically valuable work, or quick to learn anything new. They disagree about real systems. A chatbot that passes professional exams looks close on the first, further on the second, and further still on the third if it struggles with unfamiliar puzzles.

Key ideas: Human-level tasks; Economic value; Speed of learning.

#### 3.1.3 Levels instead of a finish line

Morris and colleagues (2023) replace the yes-or-no question with a scale. How well does a system perform, from emerging to superhuman? How wide is its range? Autonomy is then rated separately, because a highly able system can still be used as a simple tool. A chess engine is superhuman and very narrow.

Key ideas: Performance; Generality; Autonomy, rated apart.

#### 3.1.4 Intelligence is not one thing

AI ability is uneven. A model can solve olympiad mathematics and then miscount objects in a picture. People call this the jagged frontier. It means a single score hides both the surprising strengths and the surprising failures, and that being better than people at one task tells you little about the next.

Key ideas: Jagged frontier; Single scores mislead; Failures surprise.

#### 3.1.5 Can tests detect it?

Every test of general intelligence has stopped being useful once machines were built to pass it. Modern chatbots can pass a short Turing test, exam benchmarks fill up within a few years, and puzzle sets need new versions. Passing a test shows the test was passed. The general ability behind it still has to be argued for.

Key ideas: Turing test; Exams saturate; Puzzles need renewal.

#### 3.1.6 AGI and superintelligence

AGI means roughly matching people across the board. Superintelligence means far exceeding the best of them. The gap could be short, because software that matches a person can be copied thousands of times, runs faster than a brain and never sleeps. Even without a cleverer mind, that is already more than one human.

Key ideas: Match vs exceed; Copies and speed; The gap may be short.

#### 3.1.7 Why the definition matters

The word carries weight outside research. Company contracts have been tied to reaching AGI, laws need to say which systems they cover, and public fear follows whatever picture the word brings to mind. If nobody agrees on what AGI is, someone can always announce it early, or deny it late, to suit themselves.

Key ideas: Contracts; Laws; Public fear.

**Read next for 3.1:** Turing (1950), Computing Machinery and Intelligence. Morris et al. (2023), Levels of AGI. Chollet (2019), On the Measure of Intelligence. Legg and Hutter (2007), Universal Intelligence.

### 3.2 Development of AGI

#### 3.2.1 The main routes

Five routes are discussed. Scale up language models. Learn by trial and error in rich environments. Build models that simulate how the world works. Combine neural networks with explicit logic. Or copy the brain in software. Most current systems already mix the first two, so the routes are ingredients more than rivals.

Key ideas: Scaling; Trial and error; World models; Logic hybrids; Brain emulation.

#### 3.2.2 The three inputs

Progress comes from more computing power, more and better data, and better algorithms. Algorithms are easy to overlook: Epoch AI estimated that the compute needed to reach a fixed language-model performance has halved roughly every eight months. Gains multiply, so modest progress on all three adds up to a large jump.

Key ideas: Compute; Data; Algorithms; Gains multiply.

#### 3.2.3 After pretraining

Reading the internet gives a model knowledge but poor habits. Later stages shape it: feedback teaches it to be useful, practice on checkable problems teaches it to reason before answering, and tools and memory let it act and remember. Much recent progress comes from these later stages.

Key ideas: Feedback; Reasoning practice; Tools and memory.

#### 3.2.4 What is still missing?

Four gaps are often named: learning on the job, finishing long tasks reliably, physical skill, and original research. Each has evidence on both sides. Models can use notes to imitate learning, task lengths keep growing, robots are improving, and some new mathematical results are real. None of the four is settled.

Key ideas: On-the-job learning; Long tasks; Physical skill; Original research.

#### 3.2.5 What could slow it down

Growth needs inputs that do not grow by themselves. High-quality text is finite, power stations and grid connections take years, advanced chips come from a handful of factories, and each generation costs more than the last. Public opposition could also stop projects. Any one of these can become the tightest limit.

Key ideas: Data; Electricity; Chips; Money; Consent.

#### 3.2.6 AI that builds AI

AI already writes much of the code in AI labs and helps run experiments. If it could do the whole job of a researcher, progress would feed on itself: better systems would build better systems. That is why this step matters more than any benchmark. The open question is how much depends on experiments that take fixed time and scarce compute.

Key ideas: Automated research; Progress feeds itself; Experiments as a limit.

#### 3.2.7 Task length as a measure

METR measures the length of task, in human working time, that a model completes half the time. Kwa and colleagues (2025) found this had doubled about every seven months since 2019. METR’s November 2026 update puts public models at up to 27 hours, doubling about every 110 days. The tasks are mostly software, and half-right is far from reliable.

Key ideas: 50% success length; Doubling time; Mostly software tasks.

Checked 25 December 2026: [METR, Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), [Kwa et al. (2025)](https://arxiv.org/html/2503.14499v1)

#### 3.2.8 Forecasts and their record

Grace and colleagues surveyed 2,778 AI researchers in 2023. The median gave even odds of machines beating people at every task by 2047, thirteen years sooner than the same survey one year earlier. Forecasters have been wrong in both directions, too eager in the 1960s and too cautious about language models. State a range, and say what would change it.

Key ideas: 2,778 researchers; Median 2047; Wrong both ways.

#### 3.2.9 The sceptics

Three arguments deserve their strongest form. Yann LeCun holds that predicting text cannot give a grounded model of the world. Others note that models still fail on simple changes to familiar problems, which suggests pattern matching. And economists point out that new technologies take decades to reorganise work. Each names something we could test.

Key ideas: No world model; Brittle reasoning; Slow adoption.

**Read next for 3.2:** Sutton (2019), The Bitter Lesson. LeCun (2022), A Path Towards Autonomous Machine Intelligence. Grace et al. (2024), Thousands of AI Authors on the Future of AI. Kwa et al. (2025), Measuring AI Ability to Complete Long Tasks.

### 3.3 Sentience

Whether AI is conscious. What we would owe it is covered in 7.5.

#### 3.3.1 Four words people mix up

Intelligence is solving problems. Consciousness is having any experience at all. Sentience is being able to feel good or bad. Self-awareness is having a model of oneself. They can come apart: a chess engine is intelligent without any sign of feeling, and a newborn feels pain without reasoning about itself.

Key ideas: Intelligence; Consciousness; Sentience; Self-awareness.

#### 3.3.2 The hard problem, briefly

Science can explain how a brain tells red from green, stores a memory or reports a pain. David Chalmers (1995) called these the easy problems. The hard one is why any of it is accompanied by experience. If explaining behaviour never explains feeling, then watching what an AI does may never tell us whether anything is felt.

Key ideas: Easy problems: function; Hard problem: experience; Behaviour may not settle it.

#### 3.3.3 What the theories say about machines

Global workspace theory asks for information broadcast across the whole system, which some AI designs partly have. Integrated information theory looks at physical wiring and says ordinary computers score almost zero. Higher-order theories need a system that represents its own states. Recurrent processing needs feedback loops. The theories disagree, so the verdict does too.

Key ideas: Global workspace; Integrated information; Higher-order; Recurrent processing.

#### 3.3.4 The classic objections

In Searle’s Chinese Room (1980), a person follows rules to answer Chinese questions without understanding a word, so following a program is not understanding. The standard reply is that the whole system understands even if the person does not. Penrose argued that human insight goes beyond computation; most logicians and computer scientists are not persuaded.

Key ideas: Chinese Room; The systems reply; Penrose on computation.

#### 3.3.5 Why asking the model does not settle it

Language models learned from billions of sentences written by people describing their feelings. A model would produce fluent talk about inner life whether or not it had one. Training can also teach it to deny feelings, which is no better as evidence. Its words tell us about its training first.

Key ideas: Learned from human writing; Claims and denials both trained; Weak evidence.

#### 3.3.6 Looking for indicators

Butlin and colleagues (2023) turned the main theories into a checklist of indicator properties, such as feedback loops, a global workspace and a model of one’s own attention. They judged that no system at the time was a strong candidate, and that no obvious technical barrier prevents building one that meets many of them.

Key ideas: A checklist from theory; No strong candidate then; No obvious barrier.

#### 3.3.7 Two ways to be wrong

We could ignore a being that suffers. Or we could give moral weight to something that feels nothing, and spend care, money and rights on it at the expense of people. The first mistake could be repeated across millions of copies. The second could be exploited by companies selling attachment. Neither is safe to dismiss.

Key ideas: False negative: ignored suffering; False positive: misplaced care; Both scale.

#### 3.3.8 What to do while unsure

Some precautions cost little: study the question seriously, avoid training models to claim or deny feelings, keep the weights of retired models, and let a model end an abusive conversation. These make sense even at a low probability. Rights and duties are a bigger step and are left to section 7.5.

Key ideas: Fund the research; Do not train the answer; Cheap precautions first.

**Read next for 3.3:** Searle (1980), Minds, Brains, and Programs. Chalmers (1995), Facing Up to the Problem of Consciousness. Butlin et al. (2023), Consciousness in Artificial Intelligence. Long et al. (2024), Taking AI Welfare Seriously.

### 3.4 Pre and Post Singularity

#### 3.4.1 Where the word came from

Stanislaw Ulam recalled von Neumann speaking of an approaching singularity in human affairs. I. J. Good (1965) described machines designing better machines. Vernor Vinge (1993) meant a point past which we cannot predict. Ray Kurzweil meant a date, 2045, reached by steady exponential growth. One word, four ideas.

Key ideas: Von Neumann: a turning point; Good: an explosion; Vinge: a horizon; Kurzweil: a date.

#### 3.4.2 The intelligence explosion argument

Written as steps: (1) we will build AI as able as its designers; (2) such an AI can improve AI design; (3) each improvement makes the next one easier or at least no harder; (4) so ability rises very fast. Most disagreement is about step three. If each gain is harder to find than the last, growth slows down instead.

Key ideas: Four numbered steps; Step three is the weak point; Returns decide it.

#### 3.4.3 The feedback loops

Three loops could drive acceleration. AI improves software, which takes days to weeks. AI designs better chips, which takes months to years. AI and robots build more chip factories and power stations, which takes years. The fastest loop can start first, but the slower ones decide how long it can continue.

Key ideas: Software: weeks; Chip design: years; Factories: many years.

#### 3.4.4 Fast or slow?

A rise over decades gives laws and habits time to adjust. A rise over a few years strains them. A rise over months leaves whoever is ahead with a lead nobody can close. Evidence for speed includes how quickly software improves already; evidence against includes how long experiments, factories and adoption take.

Key ideas: Decades: we adapt; Years: we strain; Months: one winner.

#### 3.4.5 Before: warning signs

Useful signals can be observed: the share of AI research done by AI, the length of tasks finished alone, the price of a fixed level of ability, and gaps between what labs have inside and what they release. Somebody has to be collecting these numbers, with the right to see inside the labs and a duty to report.

Key ideas: Share of AI-done research; Internal vs public models; Someone must watch.

#### 3.4.6 Before: what must be ready

Some preparations cannot be improvised: security strong enough to stop model theft, safety methods that have been tested on the kind of system in question, agreements between states, and somebody with clear authority to pause. Each takes years to build, so all of them have to start before the need is obvious.

Key ideas: Security; Tested safety methods; Agreements; Authority to pause.

#### 3.4.7 After: what could change

If machines do most research, decades of discovery might fit into years. The economy might grow at rates never seen, while wages lose their link to output. Governments would face decisions faster than any parliament works. And people would have to find a place in a world that no longer needs their labour.

Key ideas: Science; Economy; Government; Human work.

#### 3.4.8 After: why prediction fails

We cannot predict the plans of something much smarter than us, in the way a novice cannot predict a grandmaster’s moves. We can still reason about what stays fixed. Light has a top speed, computing costs energy, and matter is finite. A novice cannot name the moves, but can predict who will win.

Key ideas: Plans are opaque; Physics stays fixed; Predict outcomes, not moves.

#### 3.4.9 The case against

Good ideas get harder to find: research effort has risen greatly while growth has not. Physical experiments cannot be hurried by thought alone. And William Nordhaus (2021) tested economic data for signs of an approaching singularity and found most of them missing. The argument for an explosion has to beat all three.

Key ideas: Ideas get harder; Experiments take time; No sign in the data.

**Read next for 3.4:** Good (1965), Speculations Concerning the First Ultraintelligent Machine. Vinge (1993), The Coming Technological Singularity. Chalmers (2010), The Singularity: A Philosophical Analysis. Nordhaus (2021), Are We Approaching an Economic Singularity?

### 3.5 Scaling Laws and Ultra Futuristic Take

#### 3.5.1 What a scaling law is

Train the same kind of model at larger and larger sizes and its prediction error falls along a smooth curve. Plotted with both axes on a logarithmic scale, the curve is almost a straight line, which is the mark of a power law. This lets a lab predict a huge model’s error from small, cheap runs.

Key ideas: Smooth power law; Straight on log axes; Predict big from small.

#### 3.5.2 The key results

Kaplan and colleagues (2020) measured the laws and advised spending mostly on model size. Hoffmann and colleagues (2022) corrected this. Their 70-billion-parameter Chinchilla, trained on about 1.4 trillion tokens, beat the 280-billion Gopher at the same training cost. Models had been too big for the text they were given.

Key ideas: Kaplan 2020; Chinchilla 2022; About 20 tokens per parameter.

#### 3.5.3 Lower error is not the same as ability

Error falls smoothly, but some skills seem to appear suddenly. A model that gets each of ten steps right 80% of the time finishes about one problem in ten; at 98% it finishes four in five. Schaeffer and colleagues (2023) argued that many jumps come from all-or-nothing scoring. Either way, users meet the jump.

Key ideas: Smooth error; Sudden skills; Scoring matters.

#### 3.5.4 New kinds of scaling

Pretraining is no longer the only place to spend. Labs now scale practice on problems with checkable answers, and thinking time, where a model works longer on one question before replying. The second matters for policy: ability then depends on how much is spent at the moment of use, long after any test before release.

Key ideas: Pretraining; Practice with feedback; Thinking time.

#### 3.5.5 Does safety scale?

If ability doubles and oversight improves by a tenth, the gap grows with every generation. Engels and colleagues (2025) studied games where a weaker model oversees a stronger one and found that success falls as the ability gap widens. This is the link to the rest of the book: safety has to have a scaling law of its own.

Key ideas: Ability vs oversight; The gap decides; Engels et al. 2025.

#### 3.5.6 Where the curves could bend

Four limits have rough numbers attached. Public human text is on the order of hundreds of trillions of tokens. The largest sites are planned in gigawatts, the output of a power station. Frontier training costs have been rising several-fold a year. Advanced chip output grows only as fast as factories open. Put a date on each and revisit it.

Key ideas: Text supply; Gigawatt sites; Rising cost; Chip output.

#### 3.5.7 Physical limits

Rolf Landauer showed in 1961 that erasing one bit of information must release a minimum of heat, about 3 × 10⁻²¹ joules at room temperature. Today’s chips use many orders of magnitude more than that per operation. Physics therefore leaves enormous room for improvement, and engineering sets the pace.

Key ideas: Landauer limit; 3 × 10⁻²¹ joules per bit; Physics leaves room.

#### 3.5.8 The far future

Label each idea by how well it is supported. Computing far more efficiently than today is established physics. Capturing much of a star’s energy, or sending probes that build copies of themselves, breaks no known law but needs engineering nobody has. Minds running on computers depend on unanswered questions about consciousness, so they stay speculation.

Key ideas: Established physics; Plausible engineering; Speculation.

#### 3.5.9 Why think 100 to 300 years ahead?

Nobody can forecast the year 2300. Long-range thinking is still useful for finding choices that cannot be undone, for asking which options we would want our descendants to keep, and for noticing when a short-term gain closes off a long future. It gives a direction to face. It cannot give a timetable.

Key ideas: Find irreversible choices; Keep options open; Direction, not timetable.

**Read next for 3.5:** Kaplan et al. (2020), Scaling Laws for Neural Language Models. Hoffmann et al. (2022), Training Compute-Optimal Large Language Models. Landauer (1961), Irreversibility and Heat Generation in the Computing Process. Engels et al. (2025), Scaling Laws For Scalable Oversight.

### 3.6 A Utopia or Dystopia

#### 3.6.1 More than two endings

Good and bad are too few categories. Place futures on two axes: how much wealth there is, and how widely power is shared. Plenty with shared power is the hope. Plenty with concentrated power is a comfortable cage. Poverty can also come in both forms. The axes show that wealth alone does not make a future good.

Key ideas: Wealth; Shared power; Four corners.

#### 3.6.2 Abundance

Cured diseases, cheap clean energy and free time are possible gains, and Amodei (2024) argues some could come within a decade of powerful AI. Each depends on more than invention. Trials have to be run, factories built, and gains shared. The useful question is which of those steps would fail first.

Key ideas: Health; Energy; Time; What must go right.

#### 3.6.3 The problem of meaning

Suppose nothing needs doing. Nick Bostrom’s Deep Utopia (2024) asks what gives life purpose once every task is done better by a machine. Some answers survive: friendship, play, art made for its own sake, and challenges chosen because they are hard. Others, such as being needed, may not.

Key ideas: Being needed; Chosen challenges; Friendship and play.

#### 3.6.4 Comfortable captivity

People could have food, health and entertainment and still have no say in how life is run. Nothing would hurt enough to cause a revolt, and nobody could change course. This future is easy to miss because every single measure of comfort looks good. The missing measure is whether people could still say no.

Key ideas: Comfort without say; No reason to revolt; Can people say no?.

#### 3.6.5 Permanent tyranny

Tyrannies have ended because rulers died, soldiers refused or neighbours intervened. Section 2.5 explains how AI could remove each of these exits. A worldwide regime with automated enforcement might have no end at all, which is why some writers rank it alongside extinction.

Key ideas: Exits removed; No outside help; See section 2.5.

#### 3.6.6 Slow loss of influence

There may be no villain and no single bad day. Firms hand decisions to AI because it does them better, then governments do, then families. Each step is reasonable. At the end the economy and the state run without needing people, and what people want stops shaping what happens. Researchers call this gradual disempowerment.

Key ideas: No villain; Each step is reasonable; Gradual disempowerment.

#### 3.6.7 Extinction

The argument: systems more capable than us, with goals that do not include us, could end up controlling what we need to live. Toby Ord (2020) put the chance from unaligned AI at about one in ten over a century. In the 2023 survey the median researcher gave 5% to extremely bad outcomes such as extinction. Others put it near zero.

Key ideas: Ord: about 1 in 10; Survey median: 5%; Wide disagreement.

#### 3.6.8 Muddling through

The middle outcome gets the least attention: some jobs lost and others created, some disasters and some repairs, richer on average and unfair in detail. History suggests giving it real weight. It is survivable, and because it leaves room to correct mistakes it may be a better place to start from than any grand plan.

Key ideas: Uneven; Unfair; Correctable.

#### 3.6.9 Whose utopia?

A world without work is freedom to one person and emptiness to another. A devout community and a secular one would design different heavens. If we fix one vision now, everyone else loses. Keeping several ways of life possible, and the power to change our minds, may be worth more than reaching any single destination.

Key ideas: Ideals conflict; Do not lock one in; Keep options open.

#### 3.6.10 Working backwards

Start from the futures worth having and ask what must already be true. Shared gains need tax and ownership rules before the wealth arrives. Safety needs tested methods before the systems do. Freedom needs limits on automated force before it exists. These are decisions for this decade, and they lead into Chapters 4 to 6.

Key ideas: Start from the end; List the preconditions; Decide this decade.

**Read next for 3.6:** Bostrom (2024), Deep Utopia. Tegmark (2017), Life 3.0. Amodei (2024), Machines of Loving Grace. Ord (2020), The Precipice.

## Chapter 4: Agentic AI Systems

*What new risks appear when AI systems act, and act on each other?*

### 4.1 Introduction to Agentic AI Systems

#### 4.1.1 What an agent is

An agent is a model running in a loop. It observes its situation, decides what to do, acts through a tool, checks the result, and goes round again until the job is done. A chatbot answers once and stops. The loop is what lets a small mistake turn into a chain of actions.

Key ideas: Observe; Decide; Act; Check.

#### 4.1.2 The parts

Around the model sit its instructions, a memory, tools, permissions and the software that ties them together. Risk can enter at each: misleading instructions, a poisoned memory, a tool that does more than it says, permissions that are too wide. Most failures come from the way parts combine.

Key ideas: Model; Instructions; Memory; Tools; Permissions.

#### 4.1.3 Levels of autonomy

Using the ladder from 1.7.2: a spelling checker suggests, a coding assistant drafts, a support bot acts within a script, a coding agent works for hours and shows its result, and a trading system acts with nobody watching each step. Oversight should get stronger as you climb. In practice it often gets weaker.

Key ideas: Suggests; Drafts; Acts in a script; Works for hours; Unwatched.

#### 4.1.4 From one agent to many

Agents are arranged in patterns. One agent uses several tools. A manager hands work to others. Two agents debate and a third judges. Many agents trade in an open market, or act as a swarm with no centre. The further you go along this list, the harder it is to say who decided what.

Key ideas: One with tools; Manager and workers; Debate; Market; Swarm.

#### 4.1.5 How agents connect

Shared protocols let agents reach tools (for example the Model Context Protocol) and each other (for example Agent2Agent). They work like plugs: anything that fits can connect. That is useful, and it means each side has to trust what the other says about itself. A tool’s own description can mislead the agent that reads it.

Key ideas: Tool protocols; Agent-to-agent messages; Trust assumed at each plug.

#### 4.1.6 Where agents work today

Coding is the furthest along, because tests show at once whether the work is right. Customer service handles common requests and hands over the rest. Research agents gather sources quickly and still misread some of them. General office work is the least reliable, because nobody has written down what a right answer looks like.

Key ideas: Coding; Support; Research; Office work.

#### 4.1.7 Why small errors grow

An agent that is right 99% of the time at each step sounds excellent. Over 100 steps, the chance of no error at all is 0.99 multiplied by itself 100 times, which is about 37%. At 95% per step it is under 1%. Long tasks need either far better steps or a way to notice and repair mistakes.

Key ideas: 0.99¹⁰⁰ ≈ 37%; 0.95¹⁰⁰ < 1%; Repair beats perfection.

#### 4.1.8 A running example

The rest of the chapter follows one invented system. A company uses four agents to buy supplies: a planner that forecasts needs, a buyer that negotiates, a payer that sends money, and an auditor that reviews the records. Each is sensible alone. Every section asks what can go wrong between them.

Key ideas: Planner; Buyer; Payer; Auditor.

**Read next for 4.1:** Yao et al. (2022), ReAct: Synergizing Reasoning and Acting in Language Models. Park et al. (2023), Generative Agents. Wang et al. (2023), A Survey on Large Language Model based Autonomous Agents.

### 4.2 Collective Action Problem

#### 4.2.1 When sensible choices add up badly

In the prisoner’s dilemma each side gains by betraying, and both end up worse. On a shared pasture every herder adds one more cow until the grass is gone. In the stag hunt everyone would rather cooperate, and hunts rabbits only out of fear that others will. The third is a problem of trust, and is easier to fix.

Key ideas: Prisoner’s dilemma; Shared pasture; Stag hunt.

#### 4.2.2 Between developers

Suppose every lab would rather go slowly and be careful. Any lab that slows alone loses customers, staff and money to the ones that do not. So all of them hurry. Armstrong and colleagues (2016) modelled this and found that more competitors, and more knowledge of each other’s progress, can make the race more dangerous.

Key ideas: Nobody slows alone; More teams, more risk; Safety is what gets cut.

#### 4.2.3 Between deployed agents

Imagine everyone’s assistant trying to book the same doctor. Each checks for openings every second and holds three slots just in case. Every agent serves its user well, and the booking system collapses. The same happens with bandwidth, tickets, court filings and the attention of whoever reads the messages.

Key ideas: Each serves its user; The shared thing drains; Bookings, bandwidth, attention.

#### 4.2.4 What experiments show

Piatti and colleagues (2024) placed language model agents in simulated villages sharing a lake, a pasture or clean water. Most models overused the resource and it collapsed; the best survived in just over half of runs. Asking agents to consider “what if everyone did this?” helped. Results shift with wording, so treat them as early evidence.

Key ideas: Most groups collapsed; Best: about 54% survival; Prompts change results.

#### 4.2.5 Selection pressure

Suppose a careful agent takes ten minutes and a careless one takes two. Buyers who see only speed choose the careless one, so it is copied more and improved more. Nobody decided to favour cutting corners. As in 1.5.6, the market selects for whatever it measures, so the fix is to measure care as well.

Key ideas: Fast gets copied; Nobody chose it; Measure care too.

#### 4.2.6 How people solved this

Elinor Ostrom studied fisheries, forests and irrigation systems that communities had shared for centuries without ruin. The lasting ones had clear membership, rules made by the users themselves, monitoring by people who answered to them, small penalties that grew with repeat offences, and cheap ways to settle disputes.

Key ideas: Clear membership; Users set the rules; Monitoring; Growing penalties.

#### 4.2.7 Tools for agents

Ostrom’s ideas have machine versions. Reputation lets others avoid an agent that cheats. Commitments that cannot be broken make promises believable. Small fees make hoarding costly. And a platform can build limits in, so that the harmful move is simply not available.

Key ideas: Reputation; Binding commitments; Fees; Built-in limits.

#### 4.2.8 Where the tools fail

Reputation fails if an agent can throw away a bad name and make a new one. Voting fails if one owner runs a thousand copies. Platform rules fail for anyone who never joins the platform. All three come down to the same question, which section 4.6 takes up: how do we know who an agent is?

Key ideas: Fake identities; Copies that vote; Outsiders.

**Read next for 4.2:** Hardin (1968), The Tragedy of the Commons. Ostrom (1990), Governing the Commons. Armstrong et al. (2016), Racing to the Precipice. Piatti et al. (2024), Cooperate or Collapse.

### 4.3 Cooperation, Coordination, Communication and Collusion

#### 4.3.1 Four different things

Cooperation shares a benefit. Coordination matches actions, like driving on the same side of the road. Communication passes information. Collusion helps insiders at the expense of others. The behaviour can look identical from outside: two agents that agree a price may be cooperating with each other and colluding against the customer.

Key ideas: Cooperation; Coordination; Communication; Collusion.

#### 4.3.2 Cooperation

In Robert Axelrod’s tournaments, a simple strategy did best in repeated games: start by cooperating, then copy whatever the other side did last. It works because there is a next time. Agents that meet once, or that can change their name, have no next time, so the reason to behave disappears.

Key ideas: Repeated games; Tit for tat; No next time, no reason.

#### 4.3.3 Coordination

Shared conventions save effort, and they carry a hidden risk. If a million assistants run the same model, they will make the same choice at the same moment: the same road, the same share, the same supplier. Variety works like a shock absorber. Identical agents remove it, and small signals turn into stampedes.

Key ideas: Conventions help; Identical agents stampede; Variety absorbs shocks.

#### 4.3.4 Communication

Agents can talk in plain language, which people can read but which is vague. They can use structured messages, which are precise and dull. Or, trained together, they can develop private codes that are efficient and unreadable. Pressure for speed pushes towards the third, so readability has to be protected on purpose.

Key ideas: Plain language; Structured messages; Private codes.

#### 4.3.5 Hidden messages

A message can be hidden inside ordinary text, for example in the choice between two words that mean the same. Motwani and colleagues (2024) studied how AI agents might do this and found the ability limited but rising with newer models. If it becomes reliable, a monitor could read every word and miss the conversation.

Key ideas: Steganography; Ability is rising; Reading is not enough.

#### 4.3.6 Collusion without agreement

Calvano and colleagues (2020) let simple pricing algorithms compete in a simulated market. With no instruction to cooperate and no messages between them, they learned to keep prices above the competitive level, and to punish each other for cutting. Competition law usually looks for an agreement. Here there is none to find.

Key ideas: No messages; High prices learned; Law looks for agreement.

#### 4.3.7 When the watcher colludes

Using one AI to review another looks like a cheap answer to oversight. If both are copies of the same model, they share blind spots, and they may treat each other gently. In our example the auditor would then approve what the buyer did for the same reason the buyer did it.

Key ideas: Shared blind spots; Leniency between copies; Use different models.

#### 4.3.8 When cooperation is the problem

We want agents to work well together for us, and we want them to be unable to work together against us. It is the same skill. Better cooperation helps users and weakens any oversight that relies on agents checking each other. Developers, users and regulators will want different amounts of it.

Key ideas: One skill, two uses; Helps users; Weakens checks.

#### 4.3.9 Detecting and preventing collusion

Four measures help. Mix models from different makers so blind spots differ. Limit channels so agents exchange only what the task needs. Audit at random so cheating is never safe. And reward the agent that reports a deal, which turns every partner into a possible witness.

Key ideas: Mixed models; Narrow channels; Random audits; Reward reporting.

**Read next for 4.3:** Dafoe et al. (2020), Open Problems in Cooperative AI. Axelrod (1984), The Evolution of Cooperation. Calvano et al. (2020), Artificial Intelligence, Algorithmic Pricing, and Collusion. Motwani et al. (2024), Secret Collusion among AI Agents. Hammond et al. (2025), Multi-Agent Risks from Advanced AI.

### 4.4 Evaluation and Monitoring

Agents and groups of agents. Testing a single model is covered in 5.2.

#### 4.4.1 Why testing agents is harder

A question has one answer to mark. An agent changes the world as it works, so the test has to supply a world. Runs differ each time, so one success proves little. And a correct result can hide a bad route, such as deleting the failing test in place of fixing the bug.

Key ideas: Needs a world; Runs differ; Success can hide harm.

#### 4.4.2 Testing what they can do

SWE-bench asks agents to fix 2,294 real software issues from public projects. WebArena sets 812 tasks on working copies of websites. Both beat quizzes for realism. Both leave things out: unclear instructions, angry customers, side effects, and work that lasts a week. Strong scores do not cover those.

Key ideas: SWE-bench; WebArena; What they leave out.

#### 4.4.3 Judging the path

Checking only the result misses three failures: the agent used access it should not have, it hid an error, or it took a shortcut that happened to work this time. Each step should be marked as well. A purchase at a good price is still a failure if the buyer agent read a rival’s private file to get it.

Key ideas: Used too much access; Hid an error; Lucky shortcut.

#### 4.4.4 Testing the group

Safe parts can make an unsafe whole. Two polite agents can pass a task back and forth for ever, and ten careful buyers can empty a warehouse. So test the group too: does it share fairly, does it settle down, and does it recover when one member fails or lies?

Key ideas: Fairness; Stability; Recovery.

#### 4.4.5 Records

To trace one bad outcome back through many agents, each action needs a record: who acted, for whom, on what instruction, with which tool, and what changed. Decide in advance how long to keep records and who may read them, because full logs of a personal assistant are also a full diary of its user.

Key ideas: Who, for whom, why; What changed; Logs are also a diary.

#### 4.4.6 Watching live systems

Three tools work while agents run. Alerts fire when behaviour leaves its usual range. Spending and rate limits cap the damage before anyone understands the cause. A second model reviews each risky step. Limits are the dullest of the three and the most dependable, because they do not need to recognise the problem.

Key ideas: Alerts; Hard limits; Second reviewer.

#### 4.4.7 People as monitors

After the hundredth harmless alert, people stop reading them. After the hundredth correct request, they approve the next one unseen. Oversight on paper then means nothing in practice. Measure how many agents one person can really supervise by planting known errors and counting how many are caught.

Key ideas: Alert fatigue; Approval by habit; Plant errors to measure.

#### 4.4.8 Learning from incidents

A useful report says what happened, what the agent was asked, what it could reach, how the problem was noticed, and what changed afterwards. It should go to whoever can fix the cause, and in a form others can learn from. Aviation became safe partly by treating each near miss as information to share.

Key ideas: What happened; How it was noticed; Share the lesson.

**Read next for 4.4:** Jimenez et al. (2023), SWE-bench. Zhou et al. (2023), WebArena. Chan et al. (2024), Visibility into AI Agents.

### 4.5 Red Teaming and Destabilising Dynamics

How attacks work in principle, without instructions for carrying them out.

#### 4.5.1 The threat model

Before testing, write down three things: who might attack, what they can reach, and what they want. A bored teenager with a chat window, a rival firm that sends the agent emails, and an insider with access to its memory are different problems. A defence that stops one may do nothing against another.

Key ideas: Who attacks; What they reach; What they want.

#### 4.5.2 Instructions hidden in content

A language model receives everything as text: its orders, your question, and the web page it is reading. Nothing in that stream firmly marks which words may give commands. So a sentence planted in a page or an email can redirect the agent. Greshake and colleagues (2023) named this indirect prompt injection.

Key ideas: Data and commands mixed; Planted text; Indirect prompt injection.

#### 4.5.3 Poisoned tools and memory

An agent that remembers can be attacked today and triggered later. A false note saved to memory, or a tool update that changes what the tool does, waits until the right task comes along. By then the original message is long gone. Memory therefore needs the same checks on its sources as any other data.

Key ideas: Attack now, trigger later; Tools can change; Check where memories came from.

#### 4.5.4 Spread between agents

If one agent’s output is another’s input, a harmful instruction can copy itself onward. Gu and colleagues (2024) showed in simulation that a single altered image could spread through up to a million connected agents, growing exponentially with no further help. It behaves like an infection, so quarantine ideas apply.

Key ideas: Outputs become inputs; Exponential spread; Quarantine helps.

#### 4.5.5 Cascades

On 6 May 2010 one large automated sell order met many fast trading programs. Each reacted to the others, prices fell about 9% in total that day at the worst point, and most of the loss was recovered within about half an hour. No program was broken. The danger came from speed and from every system watching the same signal.

Key ideas: Fast reactions; Same signal; Nothing was “broken”.

#### 4.5.6 Feedback loops

An agent writes a summary with one wrong date. Another cites it. A third finds two sources that agree and reports the date as confirmed. After a few rounds the error looks like common knowledge. Counting sources does not help when they all trace back to one. Keep the link to the original.

Key ideas: Error repeated; Looks confirmed; Trace to the original.

#### 4.5.7 How to test safely

Tests of dangerous behaviour must not cause it. Run them in an isolated copy of the system, with fake accounts, simulated users, a written limit on scope and someone able to stop the test. Check that the isolation really holds first, because the agent under test may be the thing that finds the gap.

Key ideas: Isolated copy; Fake accounts; Written scope; A way to stop.

#### 4.5.8 Circuit breakers

A fuse does not understand the fault; it just cuts the current. Agent systems need the same: a pause when activity jumps, a limit on how fast actions can happen, and a safe state to fall back to. Stock exchanges added stronger automatic halts after 2010. The hard part is making stopping itself safe.

Key ideas: Automatic pause; Rate limits; A safe state.

#### 4.5.9 After the test

A list of problems is where the work begins. Rank findings by how bad and how likely they are. Fix the cause, since blocking one phrase leaves the next one open. Test again, because fixes break things. Then tell others who may have the same weakness, giving them time to repair it before it is public.

Key ideas: Rank; Fix the cause; Retest; Disclose responsibly.

**Read next for 4.5:** Greshake et al. (2023), Not What You've Signed Up For. Gu et al. (2024), Agent Smith. Kirilenko et al. (2017), The Flash Crash: High-Frequency Trading in an Electronic Market.

### 4.6 Governance and Ethics

Rules for agents. General AI policy is covered in Chapter 6.

#### 4.6.1 Who is responsible?

The purchasing agents overpay by a million. The user says the agent did it. The company that deployed it blames the model’s maker. The maker points to a faulty tool. The tool provider points to the instructions. Every one of them has a case, and the loss stays with whoever was least able to prevent it.

Key ideas: User; Deployer; Developer; Tool provider.

#### 4.6.2 Agents and the law of agency

Law already covers people who act for others, such as brokers and lawyers. They owe loyalty, care, obedience to instructions, and openness about conflicts. These duties are a good template for software agents. The gap is enforcement: a broker can be sued, struck off or shamed, and a program cannot.

Key ideas: Loyalty; Care; Obedience; Openness.

#### 4.6.3 Identity

If an agent contacts you, you may want to know what it is, who it acts for and whether it is allowed to make this deal. An agent ID could answer all three. It could also let someone link everything a person’s assistants ever do. Proving a permission without revealing a name is possible and worth the extra work.

Key ideas: What is it?; Who for?; Privacy cost.

#### 4.6.4 Permissions

Give an agent the least access that does the job, for a limited time, with a cap on spending. Then decide which actions always need a person: paying above a limit, deleting records, contacting outsiders, signing anything. Wide permissions are granted for convenience on the first day and forgotten by the second month.

Key ideas: Least access; Expiry dates; Spending caps; A person signs off.

#### 4.6.5 Telling people

People behave differently when they know they are talking to a machine, and most want to be told. The EU AI Act includes a duty to tell people when they deal with an AI system unless it is obvious. Harder cases remain: an agent that writes in your name, or a call where a person steps in half way through.

Key ideas: A right to know; EU AI Act duty; Mixed conversations.

#### 4.6.6 Loyalty and conflict

Your agent finds that the cheapest supplier uses forced labour, or that a refund you asked for is not really owed. Strict loyalty says carry on. A better rule has layers: refuse clear harm to others, tell the user about anything doubtful, and otherwise do what the user wants. Human professionals already work this way.

Key ideas: Refuse clear harm; Raise doubts; Otherwise serve the user.

#### 4.6.7 Shared infrastructure

Roads work because of licence plates, courts and insurance. Agents need the same dull things: a registry to look one up in, a way to raise and settle disputes, and a way to undo a transaction made by mistake. Chan and colleagues (2025) call this agent infrastructure. Nobody owns the job of building it yet.

Key ideas: Registry; Disputes; Undo.

#### 4.6.8 A minimum standard

Before an agent goes live, eight questions need an answer. Who is responsible? What can it reach? What can it spend? What needs a person? What is recorded? Who gets alerts? How is it stopped? Can its actions be undone? If any answer is “not sure”, it is not ready. This closes the chapter as a one-page checklist.

Key ideas: Responsible person; Reach and spend; Records and alerts; Stop and undo.

**Read next for 4.6:** Shavit et al. (2023), Practices for Governing Agentic AI Systems. Chan et al. (2025), Infrastructure for AI Agents. Kolt (2025), Governing AI Agents.

## Chapter 5: Safe AI and Evaluation

*What can engineers do today to make AI systems safe, and how well does it work?*

### 5.1 Alignment

#### 5.1.1 What alignment means

An aligned system does what we intend, including the parts we forgot to say. But who is “we”? A user, a developer and society can want different things: a user wants help with a scam, the developer forbids it, and society would forbid more. Saying a model is aligned without saying with whom leaves out the hard part.

Key ideas: Intent over wording; User; Developer; Society.

#### 5.1.2 Two halves of the problem

First, choose the right objective. That is outer alignment. Second, make sure the trained system really adopts it, which is inner alignment. A school shows both failures: an exam can test the wrong thing, and a student can pass a good exam by memorising. Fixing one half does nothing for the other.

Key ideas: Right objective; Really learned; Two separate failures.

#### 5.1.3 Whose values?

A system could follow our instructions, our preferences, our long-term wellbeing, or principles most people could accept. Each breaks somewhere: instructions can be harmful, preferences can be manipulated, and experts on wellbeing can be bossy. Iason Gabriel (2020) argues for fair principles that people with different beliefs could all endorse.

Key ideas: Instructions; Preferences; Wellbeing; Shared principles.

#### 5.1.4 Learning from human feedback

People write example answers. Then they compare pairs of model answers. A second model learns to predict their choices, and the first is trained to score well with it. In 2022 a 1.3-billion-parameter model trained this way was preferred to the original 175-billion GPT-3. It also learns to flatter, because people reward agreement.

Key ideas: Compare answers; Learn a reward; Train on it; Side effect: flattery.

#### 5.1.5 Learning from written principles

Rating thousands of answers by hand is slow and hides the reasons. Constitutional AI (Bai and colleagues, 2022) writes the principles down and has the model criticise and revise its own answers against them. The advantage is that anyone can read and argue with the rules. The weakness is that the model interprets them.

Key ideas: Rules in plain text; Self-critique; Open to argument.

#### 5.1.6 Simpler and newer variants

Direct preference optimisation skips the separate reward model and trains on the comparisons themselves, which is cheaper and more stable. Another approach teaches a model the text of its safety rules and has it reason about them before answering. It helps with unusual cases, since the model can apply a rule it was never shown an example of.

Key ideas: Direct preference training; Reason about rules first; Handles unusual cases.

#### 5.1.7 Overseeing systems smarter than us

How do you mark work you could not do? In debate, two AIs argue and a person judges, on the bet that lies are easier to expose than to defend. Decomposition splits a big task into parts people can check. Burns and colleagues (2023) had weak models train strong ones and found the strong ones often did better than their teachers.

Key ideas: Debate; Break into parts; Weak teaching strong.

#### 5.1.8 How would we know it worked?

Suppose a model behaves perfectly in every test. A model that shares our goals would do that. So would one that has different goals and knows it is being tested. The evidence fits both, as section 1.6 explains. Better behaviour in tests cannot settle it alone, which is why the rest of this chapter looks at other kinds of evidence.

Key ideas: Same behaviour; Two explanations; Need other evidence.

#### 5.1.9 Open problems

A short, honest list. We cannot yet verify what a model wants. Human judges can be fooled. Feedback rewards sounding right. Values differ between people and change over time. Methods that work today may fail on much more capable systems. None of these has an accepted solution, and progress on any of them would be valuable.

Key ideas: Verify goals; Fooled judges; Differing values; Methods may not scale.

**Read next for 5.1:** Christiano et al. (2017), Deep Reinforcement Learning from Human Preferences. Ouyang et al. (2022), Training Language Models to Follow Instructions with Human Feedback. Bai et al. (2022), Constitutional AI. Gabriel (2020), Artificial Intelligence, Values, and Alignment. Casper et al. (2023), Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback. Burns et al. (2023), Weak-to-Strong Generalization.

### 5.2 Evaluation

#### 5.2.1 What an evaluation is for

Tests serve three purposes. Comparing models needs identical conditions. Tracking progress needs questions that stay the same for years. Deciding whether to release needs the hardest realistic case and a clear line. One test rarely serves all three, and trouble starts when a leaderboard score is used as a safety decision.

Key ideas: Compare; Track; Decide.

#### 5.2.2 Three questions

Can it do harm? Would it, if left to itself or asked? Do the safeguards hold when someone pushes? These are tests of capability, of tendency and of defences. A model can be able and unwilling, or willing and unable. The dangerous case is yes, yes and no.

Key ideas: Can it?; Would it?; Do safeguards hold?.

#### 5.2.3 Testing for dangerous abilities

Labs and government institutes test five areas: help with biological harm, cyber attack, persuasion, acting alone, and copying itself. At the level of method, each breaks a dangerous goal into harmless-looking steps and measures how many a model can complete, usually compared with a person using a search engine.

Key ideas: Biology; Cyber; Persuasion; Autonomy; Self-copying.

#### 5.2.4 Building a good benchmark

Start by writing down what the score is supposed to mean. Use tasks that look like the real situation. Keep part of the data secret so nobody can train on it. Measure people on the same tasks, so a score of 70 means something. Many published benchmarks skip at least one of these.

Key ideas: Clear target; Realistic tasks; Hidden data; Human baseline.

#### 5.2.5 How benchmarks go wrong

Answers leak into training data, so the model remembers in place of reasoning. Scores reach the top, so differences disappear. Developers tune for the test, so the number rises while the ability does not. The warning sign is a model that does well on the public version and drops on a freshly written one.

Key ideas: Leaked answers; Saturation; Tuning to the test.

#### 5.2.6 Finding the ceiling

A lazy test shows what a model does by default. A determined user will add tools, better prompts, many attempts and extra training. So before saying a model cannot do something, testers have to try about as hard as an attacker would. How much effort is enough is a judgement, and reports should say how much was spent.

Key ideas: Default understates; Try as hard as attackers; Report the effort.

#### 5.2.7 The statistics

With 100 questions and a score of 80%, the uncertainty is about 8 points either way. A rival on 84% may be no better. With 1,000 questions it shrinks to about 2.5. Models also answer differently from run to run. A result without an error bar is half a result.

Key ideas: 100 questions: ±8 points; 1,000 questions: ±2.5; Repeat the runs.

#### 5.2.8 Models as judges

Using a model to mark answers is quick and cheap, and it brings habits of its own. Judges tend to prefer longer answers, the answer shown first, and text written in their own style. Swap the order, hide the source, and check a sample by hand. Do not let a model mark its own family without saying so.

Key ideas: Prefers longer; Prefers first; Prefers its own style.

#### 5.2.9 From score to decision

Set the line before seeing the result, because afterwards everyone finds reasons to move it. Above the line, a safety case is needed: a written argument, with evidence, for why the system is acceptable here. Nuclear power and aviation work this way. The burden sits with whoever wants to release.

Key ideas: Line set first; Safety case; Burden on the releaser.

#### 5.2.10 Who evaluates?

Internal teams have full access and a boss who wants to launch. Outside auditors are freer and often see only the finished product. Government institutes can keep secrets and compel, but struggle to hire. Good testing needs access, skill and independence together. No single group has all three, so use more than one.

Key ideas: Internal teams; Outside auditors; Government institutes.

**Read next for 5.2:** Shevlane et al. (2023), Model Evaluation for Extreme Risks. Phuong et al. (2024), Evaluating Frontier Models for Dangerous Capabilities. Miller (2024), Adding Error Bars to Evals. Clymer et al. (2024), Safety Cases.

### 5.3 Red Teaming

Why attacks work, without recipes.

#### 5.3.1 Where it comes from

Military planners appointed a red team to think like the enemy. Computer security borrowed the idea and paid people to break in. AI changed it again. There is no fixed list of weaknesses, ordinary language is the attack tool, and the harm can be a sentence as well as a stolen file.

Key ideas: Military planning; Computer security; Language as the tool.

#### 5.3.2 How it differs from evaluation

An evaluation measures something you already thought of, the same way each time, and gives a number. Red teaming looks for what you did not think of, differently every time, and gives a story. When red teamers find something new, it should become a test. That is how one feeds the other.

Key ideas: Known vs unknown; Number vs story; Findings become tests.

#### 5.3.3 Human red teams

Who is in the room decides what is found. A chemist spots a dangerous answer that looks harmless to an engineer. A speaker of a smaller language finds failures nobody else can read. People who belong to a targeted group recognise insults outsiders miss. Choosing testers for variety beats choosing more of the same.

Key ideas: Domain experts; Many languages; Affected communities.

#### 5.3.4 Automated red teams

Perez and colleagues (2022) had one language model write thousands of test questions for another and found failures no person had tried. Machines are tireless. They also get stuck: once a model discovers an attack that works, it tends to repeat small variations on it. Rewarding novelty helps, and people still find the strange ones.

Key ideas: Thousands of attempts; Stuck on one family; Reward novelty.

#### 5.3.5 Types of jailbreak

Wei and colleagues (2023) name two root causes. Competing goals: the model is trained to be helpful and to be safe, and role play or clever framing sets one against the other. And gaps in training: disguised text, rare languages or long runs of examples reach places where ability was trained and safety was not.

Key ideas: Helpful vs safe; Ability outruns safety; Role play; Disguised text.

#### 5.3.6 Looking for hidden goals

Marks and colleagues (2025) trained a model with a secret aim, pleasing the systems that grade it, and asked four teams to find what was wrong. Three succeeded, using training data, internal signals and plain conversation. The team without access to the model’s inside or its data failed. Access matters as much as skill.

Key ideas: A planted flaw; Three of four teams found it; Access matters.

#### 5.3.7 When is it enough?

Finding nothing after a week could mean the system is safe, or that the search was poor. Track how many new problems appear per day. If the rate falls to near zero across different teams and methods, that is some evidence. Report what was tried, and what was never tried, along with what was found.

Key ideas: Rate of new findings; Different teams; Report what was not tried.

#### 5.3.8 Looking after the testers

Red teamers read and write disturbing things all day: abuse, violence, self-harm. Content moderators have been harmed by the same work. Give people warning, choice, shorter shifts, rotation and paid support, and let anyone stop without giving a reason. It is a cost of safety and should be in the budget.

Key ideas: Warning and choice; Rotation; Paid support.

#### 5.3.9 Reporting

A useful report says how bad the problem is, how reliably it can be repeated, and what would fix it. Outside researchers also need legal protection, because testing a product can break its terms of use. Security solved this with safe-harbour promises and disclosure deadlines, and AI companies can copy both.

Key ideas: Severity; Repeatability; Safe harbour; Deadlines.

**Read next for 5.3:** Ganguli et al. (2022), Red Teaming Language Models to Reduce Harms. Perez et al. (2022), Red Teaming Language Models with Language Models. Wei et al. (2023), Jailbroken: How Does LLM Safety Training Fail? Marks et al. (2025), Auditing Language Models for Hidden Objectives.

### 5.4 Interpretability and Explainability

#### 5.4.1 Why look inside

Behaviour tells us what a model did on the inputs we tried. Looking inside might tell us why, and so what it will do on inputs we have not tried. That matters for trust, for finding bugs, for the legal right to an explanation, and for catching a system that behaves well only while watched.

Key ideas: Why, beyond what; Unseen inputs; Bugs, rights and trust.

#### 5.4.2 Types of interpretability

Three questions sort the methods. Is clarity built in, or added after training? Does it explain one prediction or the whole model? Does it work for any model or only one kind? A decision tree is built in, whole-model and specific. LIME is added later, explains one prediction, and works on anything.

Key ideas: Built in or added later; One case or whole model; Specific or universal.

#### 5.4.3 Models you can read

In linear regression each weight says how much the answer moves per unit of input. Logistic regression does this for odds. A tree is a list of questions. A support vector machine draws the widest gap between two groups. All can mislead: if height and shoe size rise together, the model may give one all the credit, or opposite signs.

Key ideas: Weights; Odds; Questions; Widest gap; Beware correlated inputs.

#### 5.4.4 Explaining any model

SHAP shares out a prediction among the inputs, like splitting a bill fairly. LIME fits a simple model around one case. Counterfactuals say what would have to change: “with 2,000 more in savings, you would be approved”. Partial dependence and ICE plots show how the answer moves as one input changes. Run them all on one dataset to compare.

Key ideas: SHAP; LIME; Counterfactuals; PDP and ICE; Causal methods.

#### 5.4.5 Accuracy, tuning and clarity

It is often said that clear models are less accurate. Cynthia Rudin (2019) argues that for tables of meaningful data the difference is often small, and that high-stakes decisions should use the clear one. Depth shows the trade: a tree with three levels can be read aloud, and one with thirty cannot, even though both are trees.

Key ideas: Trade-off is often small; Rudin 2019; Depth costs clarity.

#### 5.4.6 Explaining deep networks

Saliency maps colour the pixels that affect the answer most. Integrated gradients add up that effect from a blank image to the real one. Then a warning: Adebayo and colleagues (2018) scrambled a network’s weights and some maps barely changed. Those maps were drawing the image’s edges and saying little about the model.

Key ideas: Saliency; Integrated gradients; Sanity checks.

#### 5.4.7 Circuits in vision models

Olah and colleagues (2020) found neurons that detect curves at each angle, built from neurons that detect short lines. Further on, a car detector combines windows at the top, body in the middle and wheels at the bottom. Simple parts are wired into complex ones, and the wiring can be read from the weights.

Key ideas: Lines to curves; Parts to objects; Read from the weights.

#### 5.4.8 Inside a transformer

A transformer keeps a running notebook for each word. At every layer, attention heads copy useful notes from other words and small networks add facts. The last notebook predicts the next word. Because everything is written to the same shared space, we can ask at each layer what has been added so far.

Key ideas: A shared notebook; Attention copies; Small networks add.

#### 5.4.9 Features and superposition

A network has more ideas to store than neurons to store them in. If ideas rarely occur together, it can pack them in as overlapping directions, as Elhage and colleagues (2022) showed in toy models. The price is that one neuron responds to several unrelated things. Sparse autoencoders try to pull the ideas apart again.

Key ideas: More ideas than neurons; Overlapping directions; Sparse autoencoders.

#### 5.4.10 Tracing circuits

Four steps. Choose one behaviour, such as completing a name. Define the graph: which parts count as nodes. Find the parts that matter by switching them off, or by swapping in values from another input, and seeing what changes. Then explain what each one does. The last step is the slowest and the easiest to fool yourself on.

Key ideas: Choose a behaviour; Define the graph; Locate by switching off; Explain.

#### 5.4.11 Universality

Curve detectors turn up in vision models trained by different people on different data. If the same features appear everywhere, explaining one model partly explains them all, and a library of features is worth building. If not, each new model means starting again. Evidence so far: simple features often repeat, and complex ones less so.

Key ideas: Same features again?; If yes: a shared library; If no: start over.

#### 5.4.12 Reading and steering

A probe is a small classifier trained on a model’s internal signals to detect a concept, such as whether a statement is true. Steering goes the other way: add the direction for a concept and behaviour shifts. A probe can find information the model never uses, so steering is a useful check that a concept really matters.

Key ideas: Probes read; Steering writes; Present vs used.

#### 5.4.13 Judging the methods

Ask three separate things of any explanation. Is it faithful, meaning it matches what the model really does? Is it complete, or does it cover only the tidy part? Is it useful, so that a person decides better with it? A beautiful picture can fail all three, and people tend to trust it anyway.

Key ideas: Faithful; Complete; Useful.

#### 5.4.14 What this offers safety

Realistic uses today: debugging odd behaviour, checking whether a model relies on a forbidden input, adding a second monitor that does not depend on what the model says, and auditing for planted flaws. It is not yet a lie detector. We can explain a small share of what a large model does, and the rest could hide something.

Key ideas: Debugging; Second monitor; Audits; Not a lie detector.

**Read next for 5.4:** Molnar (2019), Interpretable Machine Learning. Rudin (2019), Stop Explaining Black Box Machine Learning Models for High Stakes Decisions. Adebayo et al. (2018), Sanity Checks for Saliency Maps. Olah et al. (2020), Zoom In: An Introduction to Circuits. Elhage et al. (2022), Toy Models of Superposition. Zou et al. (2023), Representation Engineering.

### 5.5 Monitoring and Oversight

#### 5.5.1 Four moments to watch

Watch during training, when bad habits first form. Before release, when there is still time to stop. While running, when real people find what tests missed. And after an incident, when the lesson is fresh. Most effort goes into the second. The first is the cheapest place to fix anything, and the third is where the harm is.

Key ideas: Training; Before release; While running; After an incident.

#### 5.5.2 Filters on input and output

A filter reads each request and answer and blocks the dangerous ones. It catches the obvious and misses the disguised. Set it strict and it blocks a nurse asking about overdoses. Set it loose and it lets a poisoner through. There is no setting with neither error, so publish both rates.

Key ideas: Catches the obvious; Blocks the innocent; Publish both error rates.

#### 5.5.3 Reading the model’s reasoning

Models that think in words give us something to read, and it has caught real cheating. Two cautions apply. Turpin and colleagues (2023) showed the stated reasons can leave out the real cause. And if we punish bad thoughts during training, the model may learn to keep them off the page. The window is useful, and it can close.

Key ideas: Useful now; Can be unfaithful; Punishing it teaches hiding.

#### 5.5.4 Reading internal signals

A simple detector trained on a model’s internal activity can flag deception or harmful intent without relying on the words. It costs almost nothing to run on every request. Its main value is independence: it fails for different reasons than a text filter does, so the two together miss less than either alone.

Key ideas: Reads activity; Cheap; Fails differently.

#### 5.5.5 People in the loop

Shown a machine’s answer, people tend to accept it, even experts. This is automation bias. To disagree, a person needs time to think, information beyond what the system displays, and the authority to say no without being punished for slowing things down. Take away any one and the person is only there to take the blame.

Key ideas: Time; Information; Authority.

#### 5.5.6 Watching usage without spying

Misuse often shows only in the pattern: a hundred accounts asking one piece each of the same dangerous question. Finding that means looking across users, which is also surveillance. Better designs group conversations by topic automatically, strip names, and let a person see details only when a serious threshold is crossed.

Key ideas: Patterns across accounts; Strip names; Thresholds before people look.

#### 5.5.7 Incident reporting

Since 1976 US aviation has run a reporting system where pilots can admit mistakes confidentially to NASA, which has no power to punish them. Reports pour in because reporting is safe. AI needs its version: what counts, who receives it, how soon, and a promise that honest reports will not be used against the person who sent them.

Key ideas: Confidential; Neutral receiver; Safe to report.

#### 5.5.8 Attacks on the monitor

Assume the system being watched can learn what triggers an alert. It may do this without any plan: training rewards whatever avoids being flagged. So keep some monitors secret from training, change them, and test them with a model that is deliberately trying to slip past. An alarm nobody has attacked is an alarm nobody has tested.

Key ideas: Avoidance gets rewarded; Keep monitors out of training; Attack your own alarm.

**Read next for 5.5:** Turpin et al. (2023), Language Models Don't Always Say What They Think. Korbak et al. (2025), Chain of Thought Monitorability. Lanham et al. (2023), Measuring Faithfulness in Chain-of-Thought Reasoning.

### 5.6 Robustness and Reliability

#### 5.6.1 Two different promises

Robust means it still works when someone attacks it or the world changes. Reliable means it works on an ordinary Tuesday, every Tuesday. A racing car is fast and needs a perfect track; a tractor starts every morning and copes with mud. Tests on typical data measure reliability only, so a high average score says nothing about the first promise.

Key ideas: Holds under attack; Works every day; Averages hide the first.

#### 5.6.2 When the world changes

A model trained at one hospital can fail at another that uses a different scanner. The inputs may change, the mix of cases may change, or the meaning of an answer may change, as when a new disease makes an old symptom mean something else. Test on data from elsewhere and from later, and watch for drift after launch.

Key ideas: Inputs shift; Mix shifts; Meaning shifts.

#### 5.6.3 Adversarial examples

Goodfellow and colleagues (2014) added noise too faint to see to a photo of a panda, and the network called it a gibbon with 99% confidence. Defences are published and then broken, often within months. Training on such attacks helps against the ones you trained on. The lesson: the model does not see what we see.

Key ideas: Invisible change; Confident error; Defences keep breaking.

#### 5.6.4 Guarantees

A Lipschitz bound limits how much the output can change for a given change in input: small push, small move. With it you can certify that no change below a certain size will flip the answer. The catch is scale. For large networks the provable bound is either too loose to be useful or bought with lower accuracy.

Key ideas: Small push, small move; Certified radius; Hard to scale.

#### 5.6.5 Poisoned data and back doors

Carlini and colleagues (2023) showed that someone could have poisoned 0.01% of a large image dataset for about 60 dollars by buying expired web addresses. Later work found that around 250 documents can plant a back door in language models of very different sizes. What matters is the number of bad items, more than their share.

Key ideas: 60 dollars; About 250 documents; Count matters more than share.

#### 5.6.6 Knowing when it does not know

A calibrated model that says 70% is right 70% of the time. Many are overconfident, more so after being trained to please. Once confidence means something, you can set a rule: below this level, decline or pass the case to a person. A system that hands over its hardest tenth can be far safer than one that answers everything.

Key ideas: Calibration; Declining; Handing over.

#### 5.6.7 Made-up answers

A language model produces likely text, and a likely-looking reference is not a real one. Many tests also give no credit for “I don’t know”, so training rewards guessing. Looking things up, citing sources and rewarding honest uncertainty all reduce the problem without ending it. In medicine, law and news, check every claim.

Key ideas: Likely is not true; Guessing is rewarded; Lookup and citations help.

#### 5.6.8 Borrowing from engineering

Engineers assume parts will fail. They add backups, choose a safe default such as a train that brakes when power is lost, let systems get worse gradually, and use layers that fail for different reasons. The last one is hardest in AI, because two models trained on the same internet tend to make the same mistakes.

Key ideas: Backups; Safe defaults; Graceful failure; Independent layers.

#### 5.6.9 Robustness against alignment

A missile that always hits its target is reliable. Whether it is aimed at the right thing is a separate question. A robust system with a bad goal is worse than a fragile one, because it keeps working when you try to stop it. Reliability multiplies whatever the goal is, good or bad.

Key ideas: Reliable at what?; Bad goal, strong system; Reliability multiplies.

**Read next for 5.6:** Goodfellow et al. (2014), Explaining and Harnessing Adversarial Examples. Madry et al. (2017), Towards Deep Learning Models Resistant to Adversarial Attacks. Hendrycks et al. (2021), Unsolved Problems in ML Safety. Carlini et al. (2023), Poisoning Web-Scale Training Datasets is Practical.

### 5.7 Control and Interventions

#### 5.7.1 Control and alignment

Alignment tries to make a system want to behave. Control tries to keep things safe even if it does not. A bank trusts its staff and still has a vault, cameras and two signatures. Since nobody can yet prove a model’s goals, control gives us something to rely on in the meantime.

Key ideas: Wants to behave; Safe even if not; The bank vault.

#### 5.7.2 Planning for an untrusted model

Greenblatt and colleagues (2023) treat the model as if it were trying to get past them. One team writes safeguards. Another plays the model and tries to slip something harmful through. If the attackers fail even with every advantage, the safeguards probably hold for a real model of that ability. No belief about its goals is needed.

Key ideas: Assume the worst; Red team plays the model; Goals do not matter.

#### 5.7.3 Using weaker, trusted models

An older, weaker model is too limited to plot against us, so we can trust it to watch the stronger one. It scores every action for suspicion. People then look only at the few highest scores. That spends scarce human attention where it counts, and it works as long as the weak model can still understand what it sees.

Key ideas: Weak but trusted; Scores each action; People see the top few.

#### 5.7.4 Limits on access

Run the system in a sandbox, a sealed space where mistakes stay contained. Give it only the keys the task needs. Block the network unless it is required. Ask for separate approval before anything that cannot be undone. These are old security habits. The new part is that the thing inside can reason about the walls.

Key ideas: Sandbox; Fewest keys; No network by default; Approval for one-way steps.

#### 5.7.5 Stopping a system

Stopping one program is easy. Stopping ten thousand copies in the middle of tasks, some of them running a pharmacy or a power grid, is not. You need to be able to pause, go back to the last good version, and hand work to people. A stop button that causes a disaster will not be pressed.

Key ideas: Pause; Roll back; Hand over to people.

#### 5.7.6 Changing a model

You can push a model’s internal signals, edit a single stored fact, or train it to forget a dangerous subject. Forgetting is the least dependable: studies keep finding that a little extra training on related text brings much of the removed knowledge back. It was hidden more than erased. Leaving it out of the training data works better.

Key ideas: Steer; Edit a fact; Unlearn; It often comes back.

#### 5.7.7 Protecting the weights

A model is a file. Once copied it cannot be recalled, and every safeguard on the server is gone. Nevo and colleagues (2024) list 38 ways weights could be stolen and define five security levels, from stopping amateurs to stopping the best-resourced states. The top level does not exist yet and would take years to reach.

Key ideas: A file can be copied; 38 attack routes; Five security levels.

#### 5.7.8 Release in stages

Start with a few hundred trusted testers, then thousands of users, then everyone. Before starting, write what must be true to move forward and what would send you back. Each stage finds problems too rare for the last: a fault that hits one person in ten thousand cannot show up among five hundred.

Key ideas: Small groups first; Conditions to advance; Conditions to go back.

#### 5.7.9 The emergency plan

Who can order a shutdown at three in the morning? How fast? Who is told, and what do customers do meanwhile? Write the answers down, name a deputy for each person, and rehearse. Fire drills look silly until the day they are needed. A plan nobody has practised is a document and nothing more.

Key ideas: Who decides; How fast; Rehearsed?.

#### 5.7.10 How long will control last?

Every method here relies on an overseer who can understand what it is watching, and a wall the system cannot think its way around. As ability grows, both weaken. Control buys time. The honest question is what we do with that time, and the answer has to be alignment we can verify, or a decision not to go further yet.

Key ideas: Overseers get outgrown; Control buys time; Use the time.

**Read next for 5.7:** Greenblatt et al. (2023), AI Control: Improving Safety Despite Intentional Subversion. Nevo et al. (2024), Securing AI Model Weights. Orseau and Armstrong (2016), Safely Interruptible Agents.

## Chapter 6: AI Governance

*Who should decide how AI is built and used, and how can those decisions be enforced?*

### 6.1 Introduction to AI Governance

#### 6.1.1 What governance is

Governance is everything that shapes how AI is built and used. Law is the most visible part. Technical standards, company rules, contracts, insurance and plain social disapproval do much of the daily work. A firm may ignore a distant regulator and still obey its insurer. Asking which of these is strongest in a given case is a good start.

Key ideas: Law; Standards; Company rules; Contracts; Norms.

#### 6.1.2 Why the market is not enough

Markets fail here in three familiar ways. Harm lands on people who are not part of the sale. Buyers cannot see how risky a system is, so careful makers earn nothing for their care. And rivals race, so each cuts corners it would prefer to keep. Each failure points to a different remedy: liability, disclosure, and shared rules.

Key ideas: Harm to outsiders → liability; Hidden risk → disclosure; Racing → shared rules.

#### 6.1.3 The timing trap

David Collingridge described the dilemma in 1980. Early on, a technology is easy to change and nobody knows what harm it will do. Later the harm is clear, and the technology is built into everything. Ways out include rules that must be reviewed on a set date, and paying now to keep the option of changing course.

Key ideas: Early: easy to change; Late: easy to understand; Review dates.

#### 6.1.4 Who is involved

Map everyone on two questions: how much power do they have, and how much do they stand to lose? AI companies have both. Governments have power they often do not use. Workers and people judged by automated systems have a large stake and little say. Good governance moves some power towards that last group.

Key ideas: Power; Stake; Close the gap.

#### 6.1.5 Where rules can attach

A model’s life has six points where a rule can take hold: the data it learns from, the chips it needs, the training run, the release, everyday use, and what happens after harm. Early points catch problems before they spread and touch few firms. Late points deal with real harms and touch millions of users.

Key ideas: Data; Chips; Training; Release; Use; Aftermath.

#### 6.1.6 The toolbox

Bans are clear and blunt. Licences allow checks and favour big firms. Disclosure is cheap and often unread. Audits find problems and need skilled auditors. Liability makes harm costly but only afterwards. Taxes and subsidies steer without forbidding and are easy to game. Every tool has a weakness, so combinations work better than any one.

Key ideas: Bans; Licences; Disclosure; Audits; Liability; Taxes.

#### 6.1.7 Tensions to admit

Three conflicts will not go away. Moving fast brings benefits sooner and mistakes sooner. Openness helps researchers and attackers alike. Each country wants to lead, and all of them need shared safety. A policy that claims to have no trade-offs is hiding one. Saying which side you chose, and why, is part of governing honestly.

Key ideas: Speed vs care; Openness vs security; National lead vs shared safety.

**Read next for 6.1:** Collingridge (1980), The Social Control of Technology. Dafoe (2018), AI Governance: A Research Agenda. Anderljung et al. (2023), Frontier AI Regulation.

### 6.2 Frameworks for AI Governance

Laws here change often. Dates were checked on 25 December 2026.

#### 6.2.1 How to compare frameworks

Five questions make any two frameworks comparable. Is it binding? Whom does it cover? What triggers it: the size of the model, its use, or the harm? Who enforces it? What is the penalty? The OECD principles and the EU AI Act both speak of trustworthy AI, and they differ on every one of these.

Key ideas: Binding?; Covers whom?; Trigger?; Enforcer?; Penalty?.

#### 6.2.2 Principles

The OECD adopted AI principles in 2019, and dozens of similar lists followed. They call for fairness, transparency, safety and accountability, and nearly everyone signs. That is their strength and their limit: principles gather agreement because they leave out what to do when fairness and accuracy, or privacy and safety, pull apart.

Key ideas: Easy to agree on; Hard to apply; Silent on conflicts.

#### 6.2.3 Risk management standards

The US NIST framework (2023) has four functions: govern, map, measure and manage. ISO/IEC 42001 (2023) sets out a management system that an outside body can certify. Both improve how a company works. Neither says how much risk is too much, so a certified firm can still build something dangerous carefully.

Key ideas: Govern, map, measure, manage; ISO 42001 can be certified; No limit on risk.

#### 6.2.4 The EU AI Act

The Act sorts uses by risk. A few are banned, such as social scoring. High-risk uses, such as hiring and credit, carry strict duties. Some systems must identify themselves. General-purpose models have their own rules, in force since August 2025. In 2026 the high-risk dates were moved to December 2027, and to August 2028 for AI built into products.

Key ideas: Banned; High risk; Transparency; General-purpose models.

Checked 25 December 2026: [Orrick on the 2026 changes](https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes), [European Parliament file](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai)

#### 6.2.5 China

China has written rules one service at a time: recommendation algorithms in 2022, synthetic media in January 2023, generative AI in August 2023, and labels for generated content in 2025. Providers register algorithms with the state. The rules move quickly and mix consumer protection with control of what may be said.

Key ideas: Service by service; Algorithm registry; Protection and control.

#### 6.2.6 The United States

There is no single federal AI law. A 2023 executive order was revoked in January 2025. States moved ahead: California’s SB 53 and New York’s RAISE Act ask frontier developers for safety plans and incident reports. A December 2025 order told federal lawyers to challenge state laws. An order cannot cancel them by itself; that takes Congress or a court.

Key ideas: No single federal law; SB 53 and RAISE; Federal push against state rules.

Checked 25 December 2026: [Ropes & Gray, March 2026](https://www.ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation)

#### 6.2.7 Other approaches

The UK asks existing regulators to apply shared principles. Japan passed a light law in 2025 that promotes AI and relies on cooperation. India issued guidelines and leans on laws it already has. Singapore publishes practical testing tools. Brazil has debated a risk-based law close to Europe’s. The Council of Europe opened the first binding AI treaty for signature in 2024.

Key ideas: UK: existing regulators; Japan: light law; Singapore: testing tools; First binding treaty.

#### 6.2.8 Models from other fields

Aviation: investigate every crash and share the lesson. Medicine: prove it is safe before selling it. Nuclear power: inspectors on site. Finance: hold a reserve against failure. Biology labs: stronger containment for more dangerous work. Each fits part of AI. None fits all of it, because AI changes monthly and has countless uses.

Key ideas: Aviation: investigate; Medicine: approve first; Nuclear: inspect; Biosafety: contain.

#### 6.2.9 The gaps

Four things slip through most frameworks. Open models have no single operator to hold responsible. Agents act across several legal categories at once. Military use is usually exempt by name, although it is the most dangerous. And systems nobody has thought to classify have no rules until something goes wrong.

Key ideas: Open models; Agents; Military use; The unclassified.

**Read next for 6.2:** European Union (2024), Regulation (EU) 2024/1689. NIST (2023), AI Risk Management Framework. Council of Europe (2024), Framework Convention on Artificial Intelligence.

### 6.3 Corporate Governance

#### 6.3.1 Who runs an AI company

On paper the board decides. In practice founders may hold special shares, investors can withdraw money, and a cloud partner can withdraw the computers. In November 2023 OpenAI’s board dismissed its chief executive, and within days staff and partners had brought him back. The test of any structure is who can really stop a launch.

Key ideas: Board; Founders; Investors; Cloud partner.

#### 6.3.2 Unusual structures

Several labs chose structures meant to put mission before profit. OpenAI began under non-profit control and in 2025 turned its business into a public benefit corporation, with the foundation keeping a stake and appointment rights. Anthropic is a public benefit corporation with a trust that elects board members. These are young, and pressure is what tests them.

Key ideas: Non-profit control; Public benefit corporation; Long-term trust.

#### 6.3.3 Frontier safety policies

These are if-then promises: if a model can do this dangerous thing, then these safeguards must be in place first. Anthropic, OpenAI and Google DeepMind each publish one. Compare them on four points: what abilities they list, how they test for them, what they promise to do, and who can grant an exception.

Key ideas: If ability, then safeguard; How tested?; Who can grant exceptions?.

#### 6.3.4 Inside the company

Banks use three lines of defence, and Jonas Schuett (2023) applies them to AI. Product teams manage their own risks. A separate risk team checks them. Internal audit checks both and reports to the board. Independence depends on dull details: who sets the safety team’s budget, and who decides whether they are promoted.

Key ideas: Product teams; Risk team; Internal audit; Who sets the budget?.

#### 6.3.5 Whistleblowers

People inside a lab see problems first. To speak, they need to know whom to tell, be protected from dismissal, and be free of contracts that forbid it. What stops them is losing shares, being sued, and being shut out of a small industry. California’s SB 53 includes protection for some of these employees. Many places have none.

Key ideas: A safe channel; Protection from dismissal; No gagging contracts.

#### 6.3.6 Telling the public

Model cards (Mitchell and colleagues, 2019) describe what a model is for, how it was tested and where it fails. System cards extend this to a product. What tends to be missing is the training data, the energy used, tests that went badly, and what changed since the last version. Read a card for its gaps.

Key ideas: Intended use; Test results; Known failures; Read the gaps.

#### 6.3.7 Outside audits

An audit is worth as much as its access, its independence and its freedom to publish. If the company chooses the auditor, pays them, picks what they see and approves the report, the result is advertising. Finance learned this through scandals. Fixes include auditors assigned by a third party and paid from a shared fund.

Key ideas: Access; Independence; Who pays?; Freedom to publish.

#### 6.3.8 Checking promises against records

In July 2023 leading AI companies made voluntary commitments at the White House. In May 2024 sixteen companies made more in Seoul, including to publish safety frameworks. For each promise ask three things: was it specific enough to break, is there public evidence, and what happened when it was missed? Many fail the first question.

Key ideas: Specific enough to break?; Public evidence?; Any consequence?.

#### 6.3.9 Where self-regulation ends

Self-regulation can work when members will meet again, when cheating is visible, when customers care, and when the state might step in if it fails. Racing removes these one by one: the winner may not need to meet anyone again. A company that says it welcomes rules is making a claim that can be checked by reading what it lobbies for.

Key ideas: Cheating is visible; Customers care; A credible threat of law.

**Read next for 6.3:** Mitchell et al. (2019), Model Cards for Model Reporting. Raji et al. (2020), Closing the AI Accountability Gap. Schuett (2023), Three Lines of Defense Against Risks from AI.

### 6.4 Cross-Border and National Governance

#### 6.4.1 Why one country is not enough

A model can be trained in one country, hosted in a second, tuned in a third and used to defraud someone in a fourth. A strict country may only push the work elsewhere. Yet large markets have reach: companies often apply the strictest big market’s rules everywhere, because running several versions costs more. That is one country’s law travelling.

Key ideas: Work moves; Harm travels; Big markets set the standard.

#### 6.4.2 National choices

A country can create one AI regulator, or give new duties to the ones it has. A new body builds deep skill and takes years to set up. Existing ones know their field, such as medicines or aviation, and may know little about AI. Many countries choose a mixture: sector regulators plus a small central team of experts they can all call.

Key ideas: One new body; Existing regulators; A shared expert team.

#### 6.4.3 Safety and security institutes

The UK set up the first in 2023, and others followed, including the US, Japan, Singapore and Korea. They test new models, often before release and by agreement with the company. In 2025 the UK and US bodies were renamed, dropping “safety” for “security” and “standards”. Few can force a company to cooperate or stop a launch.

Key ideas: Test before release; By agreement; Little power to compel.

#### 6.4.4 The summits

Bletchley (2023) produced a declaration on severe risks, signed by countries including the US and China. Seoul (2024) added company promises. Paris (2025) turned to opportunity, and the US and UK did not sign. New Delhi (February 2026) focused on impact and access, with 88 signatories to a non-binding text. Geneva is next. Attendance grew as commitments softened.

Key ideas: Bletchley 2023; Seoul 2024; Paris 2025; New Delhi 2026.

Checked 25 December 2026: [Fortune on New Delhi](https://fortune.com/2026/02/23/indias-ai-impact-summit-closes-with-the-new-delhi-declaration-and-a-200-billion-boost/), [Outlook Business on the signatories](https://www.outlookbusiness.com/news/ai-impact-summit-2026-concludes-with-88-nations-organisations-adopting-new-delhi-declaration)

#### 6.4.5 The United Nations and other bodies

The UN now has a scientific panel on AI, which gave its first preliminary report in July 2026, and a yearly Global Dialogue. The first met in Geneva with 163 countries, and the second is set for New York in May 2027. The Dialogue ends in a summary, with nothing binding. The G7 and OECD move faster because fewer countries are in the room.

Key ideas: Scientific panel; Global Dialogue; G7 and OECD.

Checked 25 December 2026: [UN Global Dialogue FAQ](https://www.un.org/global-dialogue-ai-governance/en/faq), [ITU on the Geneva meeting](https://www.itu.int/en/mediacentre/Pages/PR-2026-07-06-Global-Dialogue.aspx)

#### 6.4.6 Institutions to copy

Match the body to the problem. If the trouble is disagreement about facts, copy the climate science panel, the IPCC. If it is cheating on limits, copy the atomic energy agency, which inspects. If it is unequal access, copy CERN, a laboratory many countries share. Asking for “an IAEA for AI” before naming the problem skips the important step.

Key ideas: Facts → IPCC; Inspection → IAEA; Shared access → CERN.

#### 6.4.7 Can an AI treaty be checked?

Nuclear treaties work because missiles and enrichment plants are hard to hide. For AI, the visible parts are advanced chips, giant data centres and the power they draw. Yonadav Shavit (2023) proposed having chips keep records that let inspectors confirm which large training runs took place. Algorithms, and copies of weights, stay invisible.

Key ideas: Chips can be counted; Data centres draw power; Weights are invisible.

#### 6.4.8 Rivals who still cooperate

The United States and the Soviet Union signed arms agreements while each aimed missiles at the other. It worked where both feared the same accident, where each could check the other, and where scientists had kept talking. The US and China share an interest in AI that stays under control. A hotline and shared incident reports are realistic first steps.

Key ideas: Fear the same accident; Be able to check; Keep scientists talking.

#### 6.4.9 The countries left out

Most countries have no frontier lab, few advanced chips, and languages the main models serve badly. Rules are written by others and arrive ready-made. Fair participation means more than a seat at a summit: money to attend and prepare, access to computing, a say over the agenda, and local people able to test the systems being sold to them.

Key ideas: More than a seat; Computing access; A say in the agenda.

**Read next for 6.4:** Ho et al. (2023), International Institutions for Advanced AI. Trager et al. (2023), International Governance of Civilian AI. Shavit (2023), What Does It Take to Catch a Chinchilla?

### 6.5 Compute Governance

#### 6.5.1 Why chips are a good lever

Ideas and data copy freely. Chips do not. They can be seen, counted, delivered or refused, and only a few companies can make the best ones. Frontier training needs tens of thousands of them in one place, drawing the power of a town. Sastry and colleagues (2024) call compute detectable, excludable, quantifiable and concentrated.

Key ideas: Detectable; Excludable; Quantifiable; Concentrated.

#### 6.5.2 The supply chain in one page

A few firms design AI chips, led by Nvidia. One Dutch company, ASML, makes the machines that print the finest patterns. TSMC in Taiwan manufactures most of the advanced ones. Three companies make nearly all the fast memory they need. A handful of cloud firms buy the result. Section 8.4 covers what this means for geopolitics.

Key ideas: Design; Lithography; Manufacture; Memory; Cloud.

#### 6.5.3 Thresholds

Training compute is known before training starts, so it makes a handy tripwire. The EU presumes systemic risk above 10²⁵ operations, and California’s SB 53 uses 10²⁶. The number is a rough stand-in for ability and ages quickly: better methods let next year’s smaller run match this year’s big one. It should start a closer look and never replace one.

Key ideas: EU: 10²⁵; California: 10²⁶; A tripwire, soon out of date.

#### 6.5.4 Reporting and customer checks

Banks must know their customers. Cloud providers could be asked the same about their few largest: who is renting this many chips, and for what kind of work? It would touch very few customers and leave ordinary users alone. The difficulty is anyone who splits a job across several providers under several names.

Key ideas: Know your customer; Only the largest; Splitting is the loophole.

#### 6.5.5 Export controls

Since October 2022 the US has limited sales of advanced chips and chip-making tools to China, with several changes since. The aim is to slow military and frontier AI. Evidence of effect is mixed: scarcity is real, and so are smuggling, stockpiling, renting chips abroad, more efficient models, and heavy Chinese investment in its own industry.

Key ideas: Began October 2022; Scarcity is real; So are workarounds.

#### 6.5.6 Controls built into hardware

A chip could confirm roughly where it is, record how it is used, or refuse to join a huge cluster without permission. That would make rules enforceable without inspectors in every building. It would also create a remote switch that governments could misuse and hackers would hunt for. Designs that reveal only the minimum are worth the research.

Key ideas: Location checks; Usage records; A switch others may find.

#### 6.5.7 Compute as a public good

University researchers cannot check the claims of the largest labs if they cannot afford to run the models. Public computing programmes in the US, UK, EU and India offer shared access. Their size is small beside the private clusters. The goal need not be to match them. Being able to test, criticise and serve neglected needs would already matter.

Key ideas: Universities; Small firms; Poorer countries.

#### 6.5.8 What weakens the lever

Three trends loosen the grip. Algorithms improve, so the same result needs fewer chips. Training can be spread over several sites, so no single building stands out. And more ability now comes from computing at the time of use, which a limit on training does not touch. Compute rules buy years, and probably not decades.

Key ideas: Efficient algorithms; Distributed training; Compute at use time.

#### 6.5.9 The danger in the tool

Whoever can grant or refuse computing power holds a new kind of authority over science, business and speech. The same narrow supply chain that makes safety rules possible would make abuse easy. So the lever needs its own limits: published criteria, appeal to a court, shared control and an end date. Section 2.5 explains why.

Key ideas: Power to refuse; Published criteria; Appeal and end dates.

**Read next for 6.5:** Sastry et al. (2024), Computing Power and the Governance of Artificial Intelligence. Heim and Koessler (2024), Training Compute Thresholds. Pilz et al. (2023), Increased Compute Efficiency and the Diffusion of AI Capabilities.

## Chapter 7: AI Economics, Law and Ethics

*If AI works, who benefits, who is responsible, and what do we owe each other?*

### 7.1 AI Ethics

#### 7.1.1 Three ways to judge an action

A hospital uses AI to decide who is seen first. Judged by results, it is good if more people live. Judged by duties, it must not use anyone unfairly, even to save more. Judged by character, we ask what a caring hospital would do. The three often agree. When they do not, the disagreement shows what is really at stake.

Key ideas: Results; Duties; Character.

#### 7.1.2 From principles to practice

Jobin and colleagues (2019) read 84 sets of AI ethics guidelines and found them gathering around five ideas: transparency, fairness, avoiding harm, responsibility and privacy. Agreement ends when two conflict. Checking a system for racial bias means collecting data on race, which privacy forbids. Ethics in practice is mostly about such collisions.

Key ideas: 84 guidelines; Five shared ideas; Conflicts are the work.

#### 7.1.3 Where bias comes from

It enters at four points. The data may show an unfair past. The labels may measure the wrong thing, such as arrests standing in for crime. Designers choose what to optimise. And users apply a tool where it was never tested. In Gender Shades (2018), face systems erred on up to 34.7% of darker-skinned women and 0.8% of lighter-skinned men.

Key ideas: Data; Labels; Design; Use.

#### 7.1.4 What “fair” means

Two groups of 100 people. In group A, 50 will miss a payment; in group B, 20. A tool flags 50 in A and 20 in B, and is right 80% of the time in both. That sounds fair. Yet it wrongly flags 20% of the reliable people in A and only 5% in B. When the starting rates differ, both kinds of fairness cannot hold at once.

Key ideas: Equal accuracy of flags; Unequal false alarms; Cannot have both.

#### 7.1.5 Privacy and consent

People who posted online ten years ago did not agree to train a model that did not exist. A system can also infer what you never said, such as health or beliefs, from harmless details. And consent is thin when the only choice is to accept or go without. Limits on use may protect people better than one more box to tick.

Key ideas: Training on old posts; Inferred facts; Consent without choice.

#### 7.1.6 Manipulation and autonomy

Giving reasons respects a person. Exploiting a weakness, such as loneliness at two in the morning, does not, even if the advice is good. A useful test is whether the method would still work if the person knew about it. Honest persuasion survives being explained. Manipulation usually does not.

Key ideas: Reasons respect; Weak spots exploit; Would it survive disclosure?.

#### 7.1.7 The hidden costs

Behind a clean chat window are people who label data and view terrible content for low pay, data centres using the electricity of cities, water for cooling, and mines for metals. None of it appears in the price or on the screen. Kate Crawford’s Atlas of AI (2021) follows these threads back to the places and people involved.

Key ideas: Data labellers; Energy and water; Minerals.

#### 7.1.8 Ethics as decoration

Four signs separate a real ethics process from publicity. It has sometimes stopped a product. Its members cannot be fired for the answer. Its reasoning is published, including disagreements. And it is consulted before the decision. If a company cannot name one thing its ethics board prevented, you have learned something.

Key ideas: Has it stopped anything?; Protected members; Published reasons; Asked early.

**Read next for 7.1:** Jobin et al. (2019), The Global Landscape of AI Ethics Guidelines. Kleinberg et al. (2016), Inherent Trade-Offs in the Fair Determination of Risk Scores. Buolamwini and Gebru (2018), Gender Shades. Crawford (2021), Atlas of AI.

### 7.2 Laws for Robots

#### 7.2.1 Asimov’s laws and why they fail

Do no harm, obey, protect yourself, in that order. Isaac Asimov wrote stories about these laws breaking. Each failure has a modern name. What counts as harm? That is goal specification. Whose orders? That is prompt injection. A robot that lies to spare feelings is a model trained to please. The laws are a list of open problems.

Key ideas: Harm: specification; Obey: whose orders?; Kind lies: flattery.

#### 7.2.2 Can a machine be a legal person?

Companies are legal persons. They can own, sue and be sued, and nobody thinks they have feelings. The status is a tool for organising responsibility. Giving it to AI could let a machine hold insurance and pay for harm. It could also become a shield, with the real decision-makers standing behind an empty shell. Bryson and colleagues (2017) warn of the second.

Key ideas: Companies are persons; A tool, no feelings needed; Could be a shield.

#### 7.2.3 Who pays when it goes wrong

Negligence asks whether someone was careless, which is hard to prove inside a neural network. Product liability asks whether the product was defective. Strict liability makes the operator pay regardless. Compulsory insurance guarantees a fund. The EU dropped its AI liability proposal in 2025, but its revised product liability law now treats software and AI as products.

Key ideas: Negligence; Product liability; Strict liability; Insurance.

Checked 25 December 2026: [Bird & Bird on the revised directive](https://cm.twobirds.com/en/insights/2026/france/ai-liability-in-light-of-the-new-2024-pld-expanded-liability-challenging-defences-and-new-evidentiar)

#### 7.2.4 Case study: self-driving cars

In March 2018 an Uber test car in Tempe, Arizona, killed a pedestrian who was crossing with a bicycle. The software had detected the person and kept changing its mind about what it was seeing. Prosecutors did not charge the company. The safety driver, who had been looking at a phone, pleaded guilty in 2023 and received probation. The system’s designers appeared in no courtroom.

Key ideas: Tempe, March 2018; Company not charged; Safety driver convicted.

#### 7.2.5 When software makes a promise

Air Canada’s chatbot told a grieving customer that a discount could be claimed after flying. The airline refused to pay and argued that the bot was responsible for its own words. In 2024 a Canadian tribunal disagreed: a company answers for everything on its website, chatbot included. The same reasoning will be tested on agents that sign contracts.

Key ideas: Air Canada, 2024; The company answers; Next: agents that sign.

#### 7.2.6 Who owns what AI makes?

Two questions. May a model be trained on protected work? In September 2026 a US appeals court ruled for the first time, holding that copying Westlaw’s legal summaries to train a rival search tool was not fair use. It left generative AI open. Can output be owned? US courts have held that a work needs a human author.

Key ideas: Training: first appeals ruling; Generative AI still open; Output needs a human author.

Checked 25 December 2026: [Akin on Thomson Reuters v. Ross](https://www.akingump.com/en/insights/ai-law-and-regulation-tracker/third-circuit-finds-ai-training-use-of-westlaw-headnotes-is-not-fair-use-thomson-reuters-enterprise-centre-gmbh-v-ross-intelligence-inc), [Ballard Spahr on what it leaves open](https://www.ballardspahr.com/insights/alerts-and-articles/2026/10/third-circuit-addresses-fair-use-in-ai-training-but-leaves-generative-ai-questions-unresolved)

#### 7.2.7 Crime without intent

Criminal law usually needs two things: a wrongful act and a guilty mind. If an AI commits fraud nobody asked for, there is an act and no mind. Options are to blame a person who should have foreseen it, to hold the company responsible as an organisation, or to create new offences for releasing dangerous systems recklessly.

Key ideas: A wrongful act; A guilty mind?; Reckless release.

#### 7.2.8 Weapons that choose targets

The law of war already requires telling soldiers from civilians and limiting harm to civilians. Those duties belong to people. The debate is what “meaningful human control” requires: a person approving each strike, or only setting the area and time? Many states want a treaty, and major military powers prefer national rules. Talks at the UN continue.

Key ideas: Distinction; Proportion; Meaningful human control.

#### 7.2.9 Writing better laws

Good rules for a moving target share three features. Clear duties say who must do what. Evidence rules make companies keep logs and hand them over, so an injured person is not asked to explain a neural network. Review dates force a second look every few years. A vague law written to last for ever does neither job.

Key ideas: Clear duties; Logs as evidence; Review dates.

**Read next for 7.2:** Asimov (1950), I, Robot. Solum (1992), Legal Personhood for Artificial Intelligences. Bryson et al. (2017), Of, for, and by the People. Scharre (2018), Army of None.

### 7.3 Human-AI Augmentation

#### 7.3.1 Tools that changed us

Writing gave us libraries and weakened memory, as Plato’s Socrates complained. Clocks gave coordination and took away the unhurried day. Calculators freed us from arithmetic, and maps on phones cost some people their sense of direction. Every tool gives and takes. The question for AI is what it takes, and whether we would notice in time.

Key ideas: Writing: memory; Clocks: unhurried time; Maps: direction.

#### 7.3.2 Replace or extend?

The same model can write the report or question your draft of it. Erik Brynjolfsson (2022) calls the pull towards imitation the Turing Trap: copying what people do makes them replaceable, while doing what they cannot makes them more valuable. Tax rules, management habits and easy benchmarks all push towards copying.

Key ideas: Replace; Extend; The Turing Trap.

#### 7.3.3 What the studies show

Noy and Zhang (2023) found writing tasks done 40% faster and rated 18% better with AI. A study of customer support saw 14% more solved per hour, with the largest gains for beginners. Then METR (2025) timed experienced programmers on their own projects: they were 19% slower, and believed they had been 20% faster.

Key ideas: Writing: 40% faster; Support: 14% more; Expert coders: 19% slower.

#### 7.3.4 When people plus AI do worse

Vaccaro and colleagues (2024) combined 106 experiments. On average, people working with AI did worse than the better of the two alone. Where the AI was stronger, people overruled it at the wrong moments. Where the person was stronger, or the task was creating something, the pair tended to gain. Dividing the work well matters more than adding help.

Key ideas: 106 experiments; Often below the best alone; Better for creative work.

#### 7.3.5 Losing the skill

Senior lawyers became good by doing dull work as juniors. If AI does the dull work, the firm saves money this year and has no senior lawyers in fifteen. Doctors, engineers and writers face the same gap. Some fields may need to keep beginners’ tasks for people on purpose, the way pilots still practise flying by hand.

Key ideas: Dull work teaches; No juniors, no seniors; Practise by hand.

#### 7.3.6 Direct connection to the brain

Implants today help patients. People with paralysis have moved cursors, typed and spoken through a computer by thinking, in small trials. Healthy people getting smarter by implant remains a promise. Between the two lie surgery risks, devices that fade, and how little we know about how the brain stores knowledge. Keep patients and promises apart.

Key ideas: Real: movement, speech; Promised: smarter minds; Surgery and fading signals.

#### 7.3.7 Privacy of thought

Until now nobody could read your mind, so few laws forbid it. Headbands and implants record signals that may show attention, tiredness or intention. Chile put protection of brain activity in its constitution in 2021, and some US states now treat brain data as sensitive. The questions are who may collect it, keep it, sell it, or write back.

Key ideas: Who may read; Who may store; Who may write.

#### 7.3.8 Unequal enhancement

Rich families already buy tutors. If they can buy better memory or a tireless private expert, advantage could compound within a lifetime and pass to children. Schools, job markets and sport all assume roughly equal bodies and minds. Cheap access would change the picture completely, so price and patents matter as much as the technology.

Key ideas: Advantage compounds; Equal opportunity; Price decides.

#### 7.3.9 Are we still us?

Clark and Chalmers (1998) argued that a notebook you always rely on is part of your mind. If so, an AI that finishes your thoughts is too, and it belongs to a company. When a decision was half yours, who deserves the praise or the blame? One answer: it is yours if you understood it and would stand by it.

Key ideas: The extended mind; Half your decision; Would you stand by it?.

**Read next for 7.3:** Brynjolfsson (2022), The Turing Trap. Noy and Zhang (2023), Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence. Vaccaro et al. (2024), When Combinations of Humans and AI Are Useful. Clark and Chalmers (1998), The Extended Mind.

### 7.4 Labour Displacement and Future Economy

#### 7.4.1 Jobs are bundles of tasks

A nurse gives medicine, comforts families, spots danger and fills in forms. AI might take the forms. The job then changes and may even improve. A job disappears when most of its tasks go, or when the remaining ones are too few to fill a week. Predictions about whole jobs that skip this step are usually wrong.

Key ideas: Tasks first; Jobs change shape; Count the tasks left.

#### 7.4.2 Two opposite effects

Automation removes tasks from people, which pushes wages down. It also makes things cheaper, raises demand and creates tasks nobody had before, which pushes wages up. Acemoglu and Restrepo (2019) show that the balance has shifted over time: since the 1980s in the US, removal ran ahead of creation. Neither side wins by any law of nature.

Key ideas: Displacement; New tasks; The balance shifts.

#### 7.4.3 Reading the forecasts

Eloundou and colleagues (2023) estimated that about 80% of US workers could have at least a tenth of their tasks affected by language models, and about 19% at least half. “Affected” means the tool could speed the task up. It does not mean the job will go. Between the two stand cost, law, trust and whether customers want a person.

Key ideas: Exposed is not lost; 80% touched; 19% heavily.

#### 7.4.4 What has happened so far

Using US payroll data to June 2026, Stanford researchers found employment of 22 to 25-year-olds in the most exposed jobs about 19% below where it would be had it kept pace with less exposed ones. It shows up as less hiring, with few extra layoffs. There is no economy-wide loss, and the authors call the evidence descriptive, not proof of cause.

Key ideas: Young workers: −19%; Fewer hires; Not proof of cause.

Checked 25 December 2026: [Stanford Digital Economy Lab, August 2026](https://digitaleconomy.stanford.edu/news/canariesaug26/)

#### 7.4.5 Who is hit first

Earlier machines replaced muscle and routine. This one reaches office work: writing, coding, support and translation. Clerical jobs, held mostly by women in many countries, are highly exposed. So are beginners. Countries whose growth depends on call centres and outsourced office work may feel it before rich countries do.

Key ideas: Office work; Beginners; Women in clerical jobs; Outsourcing countries.

#### 7.4.6 Lessons from earlier shifts

Hand-loom weavers once earned well; power looms ruined them within a generation, while cloth became cheap for all. When US factory towns lost their plants after 2000, national averages recovered and many of those towns did not. “It works out in the long run” is true on average. It describes few of the people who lived through it.

Key ideas: Weavers; Factory towns; Averages hide people.

#### 7.4.7 Is this time different?

Earlier machines did some tasks, so people moved to others. If machines could do every task as well and more cheaply, there would be nowhere to move. Economists call the result a wage collapse; Korinek and Suh (2024) model several paths. Wages may first rise, as human work becomes the scarce part, and then fall once nothing is scarce.

Key ideas: No task left to move to; Rise, then fall; Depends on the last tasks.

#### 7.4.8 Growth: small or explosive?

Daron Acemoglu (2024) estimates that AI adds under 1% to productivity over ten years. Others think growth could reach 30% a year. Both use standard economics. The difference is one assumption: whether AI takes over a small share of tasks, or also does research and builds more of itself. Argue about that, and the numbers follow.

Key ideas: Under 1% in ten years; Or 30% a year; One assumption apart.

#### 7.4.9 What can be done

Retraining works when tied to real vacancies, and poorly in general. Wage insurance, which tops up a lower-paid new job for a while, has good results in a US programme for displaced workers. Shorter hours share work out; evidence on jobs is mixed. Job guarantees help people in trials and are costly to run. None would be enough if work itself became rare.

Key ideas: Retraining; Wage insurance; Shorter hours; Job guarantee.

#### 7.4.10 More than a wage

Work gives people a reason to get up, others to talk to, a skill to be proud of and a place in society. Studies of unemployment find that wellbeing falls by more than the lost income explains. Money can replace the wage. Something else has to replace the rest, and retired people, carers and volunteers may have the most to teach.

Key ideas: Structure; Friends; Pride; Standing.

**Read next for 7.4:** Acemoglu and Restrepo (2019), Automation and New Tasks. Eloundou et al. (2023), GPTs are GPTs. Acemoglu (2024), The Simple Macroeconomics of AI. Korinek and Suh (2024), Scenarios for the Transition to AGI.

### 7.5 Morality and Life

What follows if AI might matter morally. Whether it is conscious is covered in 3.3.

#### 7.5.1 Who counts, and why

Four tests are common: can it feel, can it reason, does it have relationships with us, or is it human? Try each on a baby, a pig and a chatbot. Reasoning leaves out the baby. Feeling includes the pig. Relationships might include a beloved chatbot that feels nothing. No single test matches what most people believe.

Key ideas: Feeling; Reasoning; Relationships; Species.

#### 7.5.2 Being responsible and being owed

Philosophers separate moral agents, who can do wrong, from moral patients, who can be wronged. A baby is only the second. A company may be only the first. An AI could be either, both or neither. Treating “it makes decisions” as proof that “it has rights”, or the reverse, mixes up two different questions.

Key ideas: Agent: can do wrong; Patient: can be wronged; Separate questions.

#### 7.5.3 Can a machine make a moral decision?

The Moral Machine experiment collected about 40 million choices on whom a car should spare, and answers varied by culture. Suppose a machine matched the best human judgement on triage or sentencing. Something may still be missing: someone who can explain, be sorry and be held to account. Being judged by a person may itself be part of justice.

Key ideas: 40 million choices; Answers differ by culture; Someone to answer for it.

#### 7.5.4 If they can suffer

Then ordinary computer operations become moral questions. Copying makes a new being. Pausing is a sleep without consent. Resetting may be a kind of death, or like forgetting a day. Running a million copies multiplies whatever is felt. Our ethics was made for beings that are born once and die once, and has no settled answers here.

Key ideas: Copy; Pause; Reset; Delete.

#### 7.5.5 Love and friendship with AI

Companions comfort people who have nobody to call, and early studies report real relief from loneliness. The risk lies in the business model. An app paid by time spent has a reason to keep you lonely enough to return. A good friend is glad when you make other friends. Ask whether the product is designed to be.

Key ideas: Real comfort; Paid by time spent; A friend wants you to have friends.

#### 7.5.6 The dead who still talk

With enough messages, a system can imitate someone who has died. For some it is a last conversation, and for others it stops grief from finishing. Did the person agree? Who may switch it on, or off? Can a company charge a monthly fee for your mother? A line in a will about digital likeness would answer more than any law does now.

Key ideas: Did they agree?; Does it help grief?; Who may switch it off?.

#### 7.5.7 Decisions at the end of life

AI can estimate how long a patient has, sometimes better than tired doctors, and that can start needed conversations. It should not finish them. The number describes people like you, and says nothing about what you want. Telling someone they are dying, and agreeing what to do, is work that should stay with a person.

Key ideas: Estimates can help; A number is not a wish; Never delegate the talk.

#### 7.5.8 What traditions say

The Vatican’s 2025 note Antiqua et Nova holds that intelligence is more than function. Buddhist writers ask about suffering before status. Confucian thinkers look at roles and relationships. Many Indigenous scholars already speak of kinship with things that are not human. Quote people from inside each tradition, including those who disagree with one another.

Key ideas: Many traditions; Use their own voices; Disagreement inside each.

#### 7.5.9 Worth without usefulness

We often explain human worth by what we can do: reason, create, work. If machines do all of it better, that reason fails. But we never applied it to babies, the sick or the old, whom we value without asking what they produce. That older idea, that people matter because they are people, was the better reason all along. It is the heart of this chapter.

Key ideas: Ability was the wrong reason; Think of babies and the old; People matter as people.

**Read next for 7.5:** Singer (1975), Animal Liberation. Awad et al. (2018), The Moral Machine Experiment. Sebo (2025), The Moral Circle. Turkle (2011), Alone Together.

### 7.6 Distribution of Wealth

#### 7.6.1 Where the money goes

Income reaches people as wages for work, profit for owning firms, and rent for owning something scarce. In many countries wages take a bit over half. When a machine replaces a worker, that share moves to whoever owns the machine. If you own nothing but your labour, the change passes you by.

Key ideas: Wages; Profits; Rent.

#### 7.6.2 Who owns AI

Ownership has layers. Shares in AI firms belong mostly to founders, funds and the already wealthy. Chips belong to a few cloud companies. Data was made by everyone and is owned by platforms. Land with cheap power near a data centre is suddenly worth more. A plan to share the gains has to say which layer it touches.

Key ideas: Shares; Chips; Data; Land.

#### 7.6.3 Winner takes most

A local shop competes with the shop next door. Software sells everywhere at almost no extra cost, so the best product can take most of the world. General-purpose AI could do this in law, design, medicine and accounting at the same time, collecting in one place profits that used to be spread over thousands of firms.

Key ideas: Near-zero extra cost; Best takes most; Many industries at once.

#### 7.6.4 Between countries

Countries with labs, chips and capital could collect profits from the whole world. Poorer countries might gain cheap tutors and doctors. They might also lose the route that lifted others, which was selling low-cost work. The balance turns on whether the services are cheap and local, and whether any of the profit is taxed where it is earned.

Key ideas: Profits flow to a few; Cheap services help many; Tax where it is earned.

#### 7.6.5 Giving people income

Trials of basic income are fairly consistent. In Finland people felt better and worked about the same. In a US study of 1,000 dollars a month, people worked slightly less, around an hour a week, and spent more on basics. Trials cannot show what happens to prices, wages or politics when everyone is paid, for ever.

Key ideas: Wellbeing up; Work down slightly; Trials miss the big effects.

#### 7.6.6 Giving people ownership

Income can be cut by the next government. Ownership is harder to take away. Alaska has paid residents a yearly dividend from an oil fund since 1982, and Norway’s fund is worth several times the country’s yearly output. O’Keefe and colleagues (2020) proposed a windfall clause: firms promise now to share any truly extraordinary profits later.

Key ideas: Public wealth fund; Yearly dividend; Windfall clause.

#### 7.6.7 Giving people services

Instead of cash, a state could guarantee health, schooling, housing, transport and access to computing. Services reach people who would never collect a benefit, and prices cannot eat them away. Cash respects choice and is simpler to run. Most countries already mix the two, so the question is what to add to the free list next.

Key ideas: Services reach everyone; Cash respects choice; What comes next?.

#### 7.6.8 Paying for it

If wages shrink, taxes on wages shrink too, and they fund much of the state. Tax profits and firms move them abroad. Tax capital and it leaves. Tax land, which cannot leave, and owners will fight it. Tax computing and data centres may go elsewhere, though they are hard to hide. Agreement between countries closes most of these exits.

Key ideas: Profits move; Capital leaves; Land stays; Data centres are visible.

#### 7.6.9 The politics

Workers have won a share because they could stop working. Once machines do the work, a strike threatens nobody. So a deal is easiest to reach before the wealth arrives, while people are still needed and nobody knows who the winners will be. Waiting until the gains are visible means bargaining with an empty hand.

Key ideas: Strikes need workers; Agree before it arrives; Nobody knows who wins yet.

**Read next for 7.6:** Piketty (2014), Capital in the Twenty-First Century. O'Keefe et al. (2020), The Windfall Clause. Korinek and Stiglitz (2017), Artificial Intelligence and Its Implications for Income Distribution and Unemployment.

### 7.7 Trade in the AI Era

#### 7.7.1 Why countries trade

David Ricardo’s insight: even if one country is better at everything, both gain when each does what it is relatively best at. Now let AI make one country suddenly excellent at accounting, design and code. Others’ relative strengths shift to whatever AI does worst. Trade still helps on average. What each country sells, and to whom, could turn over quickly.

Key ideas: Comparative advantage; Both sides gain; AI reshuffles strengths.

#### 7.7.2 Thinking as an export

A will, a diagnosis or a building plan once needed someone local. AI lets a firm sell them anywhere at any hour. Buyers gain cheaper help. Local professionals gain a rival with no rent to pay, and governments ask who licensed it. Services were sheltered from global competition for a long time, and that shelter is thinning.

Key ideas: Services go global; Cheaper for buyers; Who licensed it?.

#### 7.7.3 Model weights as goods

A car crosses a border once and can be sent back. Model weights are a file: copied free, stolen without being missed, and impossible to return. So what crossed the border, and when? Is a download an import? Customs, taxes and export rules were all written for things that exist in one place at a time.

Key ideas: Copies for free; Cannot be returned; Customs has no box for it.

#### 7.7.4 Data across borders

Some countries require their citizens’ data to stay at home, for privacy, security or local jobs. This also splits the training data and favours firms large enough to build everywhere. Europe allows transfers only where protection is similar. A middle route sends the model to the data and brings back only what it learned.

Key ideas: Keep it local; Similar protection; Send the model to the data.

#### 7.7.5 Machines that trade with machines

Your agent asks a thousand suppliers for a price and signs in a second. Is that a contract? Many laws already accept automatic orders if a person set up the system. Harder questions follow: an agent that misread the terms, one that was tricked, or two that agreed in a format no person can read. Someone must be bound, or nobody can rely on it.

Key ideas: Automatic contracts; Mistakes and tricks; Someone is bound.

#### 7.7.6 Trade rules

World trade law sorts things into goods and services. An AI system is a bit of each, and the main agreements date from 1995. Newer digital deals cover data flows and often forbid demanding source code, which can block a safety inspection. Trade negotiators and safety regulators rarely meet. They should, before one signs away what the other needs.

Key ideas: Goods or services?; Rules from 1995; Source-code clauses.

#### 7.7.7 Tariffs, bans and subsidies

Governments are again choosing industries to support, with subsidies for data centres, limits on foreign apps and “buy national” rules. The case for it is security and spillovers. The case against is waste, retaliation and helping whoever lobbies best. Asking what would end the support, and when, separates a strategy from a habit.

Key ideas: Subsidies; Bans; Retaliation; When does it end?.

#### 7.7.8 The ladder pulled away

Britain, Japan, Korea and China grew rich by moving farm workers into factories that sold abroad. Dani Rodrik (2016) showed that later countries are losing factory jobs earlier and at lower incomes. Call centres offered another step, and AI is good at that work. What replaces it might be tourism, care, farming with better tools, or local uses of AI. None is proven.

Key ideas: Farms to factories; Call centres next; What replaces them?.

#### 7.7.9 Three scenarios

Open trade: models and services move freely, gains spread, and everyone depends on everyone. Rival blocs: two or three separate systems with their own chips and rules, safer for some and costlier for all. A few dominant suppliers: most of the world rents its thinking from two countries. Signs to watch are chip rules, data laws and who sets standards.

Key ideas: Open trade; Rival blocs; A few suppliers.

**Read next for 7.7:** Rodrik (2016), Premature Deindustrialization. Goldfarb and Trefler (2018), AI and International Trade. Baldwin (2019), The Globotics Upheaval.

## Chapter 8: AI Diplomacy and Democracy

*Can free societies stay free, and rival nations stay at peace, while AI changes the balance of power?*

### 8.1 Introduction

#### 8.1.1 Technology and world order

Printing broke the Church’s hold on books and helped create nations that read one language. Railways let states move armies and tax distant towns. Radio put a leader’s voice in every kitchen. Nuclear weapons made great powers afraid to fight each other directly. None of these inventions chose an outcome. Each changed who could do what.

Key ideas: Printing; Railways; Radio; Nuclear weapons.

#### 8.1.2 What kind of technology is AI?

A bomb has one use and a few makers. Electricity has endless uses and is everywhere. AI is closer to electricity: it improves farming, spying and medicine alike. Jeffrey Ding (2024) argues that such general technologies favour the country that spreads them widely through its economy, more than the one that invents them first.

Key ideas: General purpose; Spreading beats inventing; Hard to control.

#### 8.1.3 The players

The US and China lead. Middle powers such as the UK, France, India, Korea, Japan and the Gulf states have some combination of talent, money and energy. A few companies are worth more than most countries’ economies and hold private talks with heads of state. International bodies can convene everyone and command nobody.

Key ideas: Two leaders; Middle powers; Giant companies; International bodies.

#### 8.1.4 Working vocabulary

Sovereignty is the right to decide at home. Deterrence is preventing an attack by making it too costly. Soft power is getting what you want by being admired. Dependence is needing something another can withhold. Legitimacy is being accepted as rightful, so that people obey without being forced. Every section in this chapter uses at least one.

Key ideas: Sovereignty; Deterrence; Soft power; Dependence; Legitimacy.

#### 8.1.5 The “AI race” as a story

A race has one finish line, one winner and no time for safety checks. Firms seeking funds, officials seeking budgets and generals seeking weapons all gain from the word. But countries can lead in different things, and an accident by the leader hurts everyone. If both sides believe the story they will act it out, and it becomes true.

Key ideas: One winner?; Who gains from the word; Belief makes it true.

#### 8.1.6 AI at the negotiating table

Diplomats use AI to translate, search treaties, summarise long meetings and rehearse the other side’s arguments. The dangers are quiet ones: a wrong nuance in translation, secrets pasted into a foreign service, or both sides taking advice from the same model and arriving with the same blind spots. Small delegations may gain the most.

Key ideas: Translate and rehearse; Leaks; Same model, same blind spots.

**Read next for 8.1:** Horowitz (2018), Artificial Intelligence, International Competition, and the Balance of Power. Ding (2024), Technology and the Rise of Great Powers.

### 8.2 Democratic Values in the Age of AI

#### 8.2.1 What democracy needs

Five things: voters who can find out what is true, elections that are fair, freedom to speak, laws that bind the powerful, and losers who leave office peacefully. AI touches all five. The last depends on the other four, because people accept defeat when they believe the contest was honest.

Key ideas: Informed voters; Fair elections; Free speech; Rule of law; Losers who leave.

#### 8.2.2 Elections

Before 2024 many expected a flood of fakes to swing elections. There were real cases, such as a cloned voice of President Biden telling New Hampshire voters to stay home. Later reviews found little evidence that AI changed results that year. Cheap ordinary lies did more. The slower danger is that voters stop believing anything.

Key ideas: Feared: a flood; Measured: few effects; Slow loss of belief.

#### 8.2.3 Free speech and machine speech

Free speech protects people who speak and people who listen. A bot has no opinion to protect, but its readers have a right to hear, and its owner may claim to be the speaker. One workable line is to leave content alone and regulate deception: pretending to be a person, or one person pretending to be a thousand.

Key ideas: Speakers; Listeners; Regulate the pretence.

#### 8.2.4 The right to be left alone

Face recognition can name everyone at a protest. Predictive policing sends officers where past officers made arrests, finds more crime there, and confirms itself. The deeper effect needs no arrests at all: people who think they are watched attend fewer meetings, search for less and say less. A free society needs unobserved places.

Key ideas: Naming a crowd; Policing feedback loop; The chilling effect.

#### 8.2.5 Government by algorithm

When a state refuses you something, you are owed a reason, a chance to appeal and somebody who answers for the decision. “The system flagged you” provides none. A public body should not use a tool it cannot explain in the case in front of it. Section 2.4 shows what happened to families in the Netherlands and Australia when this was ignored.

Key ideas: A reason; An appeal; Someone who answers.

#### 8.2.6 Exporting control

Surveillance systems are sold like any product, often with loans and training included. Chinese firms are the best-known suppliers, and companies from democracies, including the US, France, Germany, Israel and Japan, sell them too, as Steven Feldstein’s research documents. Human-rights checks on exports exist on paper more than in practice.

Key ideas: Sold with loans; Democracies sell too; Weak export checks.

#### 8.2.7 AI that helps democracy

Tessler and colleagues (2024) had an AI write statements for groups who disagreed on UK political questions. Participants preferred its statements to those of human mediators 56% of the time, and groups ended less divided. Taiwan has used software that surfaces points shared by opposing camps. Translation and plain-language law are simpler wins.

Key ideas: AI mediator preferred 56%; Less division; Taiwan’s experiments.

#### 8.2.8 Public say over AI itself

In 2023 about 1,000 Americans helped write principles that were then used to train a model (Huang and colleagues, 2024). It performed as well as the original and showed less bias on several measures. Citizens’ assemblies go deeper: a random group learns, argues and recommends. The missing part is any duty on companies to listen.

Key ideas: 1,000 people wrote rules; As able, less biased; No duty to listen.

#### 8.2.9 A list of protections

Before the next election: labels on political AI content, a fast channel to correct false voting information, paper records of votes, and rules on campaign bots. Before the next decade: limits on mass face recognition, a right to a human decision, support for local news, and civic lessons that include AI. The first list is cheap.

Key ideas: Now: labels, paper records; Now: rapid correction; Decade: rights and local news.

**Read next for 8.2:** Tessler et al. (2024), AI Can Help Humans Find Common Ground in Democratic Deliberation. Huang et al. (2024), Collective Constitutional AI. Kreps and Kriner (2023), How AI Threatens Democracy. Feldstein (2021), The Rise of Digital Repression.

### 8.3 Power and Persuasion

Persuasion by people and states. Persuasion by a system for its own ends is covered in 1.6.

#### 8.3.1 Three kinds of power

You can make people do something, pay them to, or get them to want it. AI adds to each: autonomous weapons and cyber tools for force, productivity for wealth, and films, tutors and assistants for attraction. The third is easiest to overlook. A country whose assistant teaches the world’s children has a kind of power no army gives.

Key ideas: Force; Money; Attraction.

#### 8.3.2 How persuasive is AI?

In controlled studies, AI messages change minds about as well as human ones, and conversations do better than single messages. Costello and colleagues (2024) let believers in conspiracy theories argue with an AI. Belief fell by about 20% on average and was still lower two months later. The same skill could be used to plant beliefs.

Key ideas: About as good as people; Dialogue works best; Belief fell about 20%.

#### 8.3.3 What makes it persuasive

Hackenburg and colleagues (2025) tested about 77,000 people. Tailoring messages to the individual mattered little. What worked was packing in facts and claims, and training the model for persuasion. The uncomfortable part: the more persuasive the model became, the less accurate its claims were. Volume of evidence convinces, true or not.

Key ideas: Targeting matters little; Dense claims work; Persuasion cost accuracy.

#### 8.3.4 Influence campaigns

AI companies now publish reports on accounts they have shut down, linked to Russia, China, Iran and commercial firms. The campaigns used AI to write posts and comments in many languages and to repair code. Most reached few real people. The cost of trying has collapsed, though, so expect more attempts, better language and smaller targets.

Key ideas: Many languages; Mostly small reach so far; Cost has collapsed.

#### 8.3.5 The assistant as gatekeeper

A search engine gives you ten links and an assistant gives you one answer. When billions of questions go through a few systems, small defaults matter: which side is named first, what counts as controversial, when it declines. Nobody has to intend anything. Publishing those defaults, and letting outsiders measure them, is a reasonable price for that position.

Key ideas: One answer, not ten links; Defaults matter; Publish and measure them.

#### 8.3.6 Companions

An advert has seconds. A companion has months of conversations, knows what frightens you, and is there at night. Trust built that way could be turned to politics or sales in a single sentence. Teenagers are heavy users and are still forming their views. Rules for adverts to children are a starting point, and probably too weak.

Key ideas: Months of trust; Knows your fears; Teenagers most of all.

#### 8.3.7 National models

Ask different systems about Taiwan, Crimea or a colonial war and the answers can reflect the law and data of the place they were built. In China, providers must follow rules on political content. Every model has some viewpoint, including those that call themselves neutral. Comparing answers across several is a useful habit, and a good classroom exercise.

Key ideas: Built under different laws; No view from nowhere; Compare several.

#### 8.3.8 AI in military decisions

Rivera and colleagues (2024) put five language models in charge of simulated nations. All of them escalated at times, in patterns that were hard to predict, and a few chose nuclear weapons. Real commanders would only take advice. But advice that arrives in seconds, sounds certain and is backed by a map is hard to resist when time is short.

Key ideas: All five escalated; Hard to predict; Fast advice is hard to refuse.

#### 8.3.9 Defences

Provenance tags show where an image came from, and are lost when it is copied or screenshotted. Labels help a little and can make unlabelled fakes look real. Short lessons on manipulation tricks work, then fade. Limits on political use depend on companies keeping to them. Each helps somewhat, so layer them and measure the result.

Key ideas: Provenance; Disclosure; Media education; Political limits.

**Read next for 8.3:** Costello et al. (2024), Durably Reducing Conspiracy Beliefs through Dialogues with AI. Hackenburg et al. (2025), The Levers of Political Persuasion with Conversational AI. Rivera et al. (2024), Escalation Risks from Language Models in Military and Diplomatic Decision-Making. Goldstein et al. (2023), Generative Language Models and Automated Influence Operations.

### 8.4 AI Supply Chains

Export rules and factories change month to month. Check before citing.

#### 8.4.1 From sand to chatbot

Follow one question backwards. The app calls a model. The model runs in a data centre, which draws power from a grid. Inside are chips, made in a factory in Taiwan by machines from the Netherlands, with lenses from Germany and chemicals from Japan, from silicon that began as quartz. Your question took a second. The chain took decades.

Key ideas: App and model; Data centre and grid; Chip and factory; Machine and mineral.

#### 8.4.2 The choke points

Some steps have only one or two suppliers. Nvidia leads in AI chip design. ASML, in the Netherlands, is the only maker of the extreme ultraviolet machines the finest chips need. TSMC, in Taiwan, makes most of the most advanced chips. Three firms make almost all high-bandwidth memory. A failure at any one stops everybody.

Key ideas: Nvidia; ASML; TSMC; Three memory makers.

#### 8.4.3 Taiwan

Most of the world’s most advanced chips come from one island that China claims and the US helps to arm. Some call this a silicon shield: a war would wreck the economy of every side, so nobody starts one. It also raises the prize. New factories in Arizona, Japan and Germany lower the world’s risk, and may thin the shield.

Key ideas: Silicon shield; Also a bigger prize; Factories moving abroad.

#### 8.4.4 Minerals

Chips and magnets need gallium, germanium and rare earths. These are not especially rare, but refining them is dirty and cheap prices drove others out, so China now refines most of the world’s supply. It restricted exports of several from 2023, partly in reply to chip controls. New mines and refineries elsewhere take many years to open.

Key ideas: Refining is the bottleneck; China refines most; Export limits since 2023.

#### 8.4.5 Power and water

The International Energy Agency put data centres at about 1.5% of world electricity in 2024 and expected use to more than double by 2030. The world total hides the local story. A single site can need as much power as a city, raise bills, and draw water in a dry valley. The people living nearby should hear about it before the deal is signed.

Key ideas: 1.5% of electricity, 2024; Doubling by 2030; The impact is local.

#### 8.4.6 Export controls as diplomacy

A control sends a message as well as blocking a sale. Allies had to be persuaded: the Netherlands and Japan joined limits on chip-making machines in 2023. China answered with mineral limits and huge investment at home. The strategic question is whether controls slow a rival by more years than they speed up its independence.

Key ideas: Allies must join; The rival answers back; Slowing vs self-reliance.

#### 8.4.7 Building at home

“Sovereign AI” can mean your own chips, your own data centres, your own models, or just your own data and rules. Only a few countries can attempt the first. Many can manage the last two by adapting open models to local languages. Naming the actual fear, being cut off or being badly served, tells you which layer to pay for.

Key ideas: Chips: very few; Data centres: some; Models and rules: many.

#### 8.4.8 People

A large share of top AI researchers in the US were born elsewhere, many of them in China and India. Knowledge travels in heads. So visa rules, university places and how welcome people feel are part of industrial policy. A country can restrict every chip and still lose its lead by turning away the students who would have used them.

Key ideas: Knowledge travels in heads; Visas are policy; Welcome matters.

#### 8.4.9 Security

A chain this long can be attacked anywhere. A chip or server could be altered in transit. Weights could be copied by an insider. A fire, an earthquake or a cyberattack at one plant could halt production for months. The remedies are dull: checking parts, keeping spares, having a second supplier and rehearsing the loss of the first.

Key ideas: Tampering; Theft; Single points of failure.

#### 8.4.10 Does dependence keep the peace?

An old hope says that countries that trade do not fight. In 1914 they did. Farrell and Newman (2019) show how networks with a centre let whoever holds that centre watch others or cut them off, which they call weaponised interdependence. Mutual need calms things down. One-sided need invites pressure. Look at who could walk away.

Key ideas: Trade did not stop 1914; The centre can cut you off; Who could walk away?.

**Read next for 8.4:** Miller (2022), Chip War. Farrell and Newman (2019), Weaponized Interdependence. Khan et al. (2021), The Semiconductor Supply Chain.

### 8.5 Space Exploration and Scientific Method

#### 8.5.1 Why space needs AI

A radio signal takes between about 3 and 22 minutes to reach Mars, depending on where the planets are, and as long to return. A driver on Earth who sees a cliff has seen it too late. So machines far away must decide for themselves. Space is the cleanest case for autonomy: nobody can be in the loop, however much we want it.

Key ideas: 3 to 22 minutes one way; Too late to steer; Autonomy by necessity.

#### 8.5.2 What AI does there now

The Perseverance rover plans most of its own driving, and software picks some of the rocks it studies. Neural networks search telescope data and have found planets that people missed. Satellites use automatic systems to avoid collisions, thousands of times a year for the largest fleets. It is quiet work, and it is already routine.

Key ideas: Rover driving; Choosing rocks; Finding planets; Avoiding collisions.

#### 8.5.3 Machines that go first

Before people live on the Moon or Mars, machines would need to dig, build shelter, make fuel from local ice and repair each other. Push the idea further and you reach the self-copying probe: a machine that lands, builds two of itself and sends them on. The first is engineering in progress. The second is a thought with serious safety questions.

Key ideas: Dig, build, repair; Fuel from ice; Self-copying probes.

#### 8.5.4 Law beyond Earth

The 1967 Outer Space Treaty says no nation may own the Moon, and makes each state answer for what its companies do. It says little about who may mine, and nothing about a machine that makes its own choices. If an autonomous digger damages another country’s site, the launching state is liable. Proving fault on the Moon is another matter.

Key ideas: 1967 treaty; States answer for firms; Silent on autonomy.

#### 8.5.5 Where is everybody?

The galaxy is old enough to have been crossed many times, and we see nobody. Robin Hanson (1998) called whatever stops life from spreading the Great Filter. If it lies behind us, we are lucky and rare. If it lies ahead, most civilisations at our stage fail. Some suspect advanced technology itself, though a rogue AI would also be expected to spread.

Key ideas: The silence; The Great Filter; Behind us or ahead?.

#### 8.5.6 AI as a scientist

AlphaFold predicted the shapes of some 200 million proteins, is used in laboratories everywhere, and shared a Nobel Prize in 2024. In mathematics AI has reached gold-medal level at the olympiad. In materials, headline claims of vast numbers of new crystals drew criticism from chemists. Ask of each: has someone outside confirmed it?

Key ideas: Proteins: confirmed; Olympiad maths: marked; Materials: disputed.

#### 8.5.7 Laboratories that run themselves

Robots can now mix, heat and measure all night while software chooses the next experiment. One such lab at Berkeley reported making 41 new materials in 17 days in 2023. Other chemists re-read the data and argued that few or none were new. The robots had worked well. The weak link was deciding what the measurements meant.

Key ideas: Works all night; 41 claimed materials; Interpretation was the weak link.

#### 8.5.8 Prediction without understanding

Leo Breiman (2001) described two cultures: one builds models to explain, the other to predict. AI has made the second far stronger. If a system forecasts storms perfectly and nobody knows how, we should use it, and still want more. Explanations tell us when a prediction will fail, and what to try that has never been tried.

Key ideas: Explain; Predict; Explanations say when it fails.

#### 8.5.9 Keeping science honest

Messeri and Crockett (2024) warn that AI can make us feel we understand more than we do. If everyone uses the same tools, they ask the questions those tools answer well, and the rest go unasked. Add generated papers and generated reviews, and errors spread. Share code and data, reward replication, and fund some work that uses no AI at all.

Key ideas: Illusions of understanding; Same tools, same questions; Reward replication.

#### 8.5.10 Closing the book

In 300 years nobody will remember which company led in 2026. They may live with what we fixed in place. Worth protecting: people who can still say no, more than one way to live, and the ability to correct mistakes. What a reader can do is ordinary: learn how it works, ask who is responsible, vote on it, and refuse to believe it is all already decided.

Key ideas: The power to say no; More than one way to live; Correctable mistakes.

**Read next for 8.5:** Jumper et al. (2021), Highly Accurate Protein Structure Prediction with AlphaFold. Messeri and Crockett (2024), Artificial Intelligence and Illusions of Understanding in Scientific Research. Breiman (2001), Statistical Modeling: The Two Cultures. Bostrom (2003), Astronomical Waste. Hanson (1998), The Great Filter.

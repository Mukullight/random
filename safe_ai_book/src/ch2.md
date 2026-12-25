Chapter 1 asked what a machine might do on its own account. This chapter asks something older and, for now, more urgent: what will people do to each other with machines this capable? Every tool that extended human reach has also extended human cruelty, carelessness and greed. Writing did, printing did, radio did. There is no reason to expect the exception to be the tool that writes, listens, plans and never sleeps.

The argument runs in five steps. We first settle on a way to measure harm. We then read the past for patterns that repeat. The third section compares the three threats that keep security planners awake. The last two leave the dramatic cases behind and look at slower ones: institutions that stop working, and power that gathers in too few hands.

# 2.1 Introduction

A disaster is easy to picture and hard to define. Before we list threats we need to agree on what counts as harm, where it comes from, and how much of it is really the fault of AI.

## 2.1.1 From AI as actor to AI as instrument

Suppose a man wants to cheat strangers out of their savings. In 1995 he needed a telephone, a list of names, a pleasant voice and a great deal of patience. He could reach perhaps forty people a day, and most of them hung up. What stopped him from ruining a million people was not the law. It was his own throughput.

An instrument changes throughput. In this chapter the goal always belongs to a person, and AI supplies three things that used to be scarce: **scale** (one operator, many targets), **tailoring** (a different message for each target) and **persistence** (it does not get bored or ashamed). If an operator makes $n$ attempts and each succeeds with probability $p$, the expected number of victims is simply

$$\mathbb{E}[V] = n\,p$$

Older automation raised $n$ and lowered $p$: bulk spam reaches everybody and convinces almost nobody. Skilled human fraud did the opposite. What is new is a tool that raises both at once, because writing a personal message no longer costs a person's afternoon.

So the question shifts. In Chapter 1 we asked what the system wants. Here we ask what it allows, whom it allows it to, and what used to stand in the way.

!fig 2.1.1 One operator, before and after | Two operators work for the same number of hours. The left one writes by hand, the right one delegates the writing. Each dot is a message, and a filled ring is a victim. Success is drawn at random with the probability you set, so the counts vary the way real ones would.

## 2.1.2 Three routes to harm

Remco Zwetsloot and Allan Dafoe proposed a division that has become standard. **Misuse** is harm somebody intends. **Accident** is harm nobody intends, produced by a system that fails. **Structural** harm is the strange one: everyone behaves reasonably, nothing malfunctions, and the result is still bad.

Structural harm deserves the most attention because it has no villain to arrest and no bug to fix. An arms race is the classic case. In the model Lewis Fry Richardson built after the First World War, each side arms in proportion to the other's arsenal, tires in proportion to its own, and carries a constant grievance:

$$\dot x = a y - m x + g, \qquad \dot y = b x - n y + h$$

If fear outweighs fatigue, that is if $ab > mn$, both arsenals grow without limit. Neither side chose that. Each only responded to the other.

Real cases mix the three. A fraud ring (misuse) exploits a badly tested identity check (accident) that three companies rushed out because each feared the other two would ship first (structural). A remedy aimed at only one route leaves the other two open, which is why this chapter keeps asking which of them we are looking at.

!fig 2.1.2 Three processes that produce harm | Top: attacks arrive at random and some succeed. Middle: a component with a small failure rate eventually fails. Bottom: Richardson's arms race, integrated live. Raise the fear until its product exceeds the fatigue and watch the third panel leave the page without anyone attacking or failing.

## 2.1.3 Measuring misery

Public health already knows how to add up suffering. The **disability-adjusted life year** counts one lost year of healthy life. It adds the years lost to early death to the years lived in a worse state, each weighted by how bad that state is:

$$\text{DALY} = \underbrace{D \cdot L}_{\text{deaths} \times \text{years lost}} + \underbrace{I \cdot w \cdot T}_{\text{cases} \times \text{severity} \times \text{duration}}$$

The measure is blunt, and it was built for disease and not for surveillance or lost trust. But it forces the right questions. Throughout the chapter we ask five: **how many** people, **how badly**, **for how long**, **whether it can be undone**, and **who carries it**.

The fourth changes the arithmetic more than people expect. If harm fades at rate $r$, the total suffered by $N$ people at severity $s$ is $\int_0^\infty N s\, e^{-rt}\,dt = N s / r$. Halve the rate of recovery and you double the total. Let $r$ go to zero, which is what we mean by irreversible, and the sum has no limit. A small harm that never heals outweighs a large one that does.

The fifth question has no formula. A total hides who pays it, and in most of the cases that follow the people who pay are not the people who decided.

!fig 2.1.3 The area under a harm | Two harms begin on the same day. The shaded areas are what we add up. The small one wins as soon as it stops healing, however modest it looked at the start.

## 2.1.4 What does AI add?

Propaganda, fraud and spying are older than electricity. If we charge every one of them to AI we exaggerate, and if we wave them away as old news we miss the change. The honest quantity is **uplift**: the difference between the harm with the tool and the harm that would have happened without it.

$$\text{uplift} = \mathbb{E}[\text{harm} \mid \text{with AI}] - \mathbb{E}[\text{harm} \mid \text{without AI}]$$

Uplift is rarely proportional to how impressive the tool looks. Picture everyone who might wish to do some particular harm, arranged by skill. Skill is spread roughly like a bell curve, and the harm needs a minimum amount of it. Only the thin right-hand tail can manage. Now let a tool lower the requirement a little. Because the curve is steep there, a small step to the left can multiply the number of capable people many times over.

The same picture explains why experts and the public argue past each other. To someone already in the tail the tool adds little, and they say so. The people it matters for are the ones who were just outside. When you read that a system gives "limited uplift to experts", ask what it gives to everyone else.

!fig 2.1.4 Lowering the bar | The curve is the spread of skill among people who might attempt a harm, and the shaded tail is the share who can carry it out. Move the bar left by a small amount and compare the two tails.

## 2.1.5 Everyday harm and catastrophe

News favours the sudden. A biased hiring filter that quietly turns away ten thousand people makes no headline, and nor does a slow loss of trust in what we read. It is tempting to sort these into a lesser category and save our attention for catastrophes.

That is a mistake, because the two are connected. Think of a society as a marble resting in a bowl. The bowl is made of habits, reserves and institutions, and it returns the marble to the centre after every knock. Slow harm does not move the marble. It makes the bowl shallower. In the standard model of such a system,

$$\dot x = x - x^3 + h$$

there are two resting points, and as the pressure $h$ creeps up, the one we occupy grows shallow and then vanishes altogether at $h = 2/(3\sqrt3) \approx 0.385$. Just before that, a knock we would once have shrugged off sends the marble over the edge.

Ecologists call the warning sign **critical slowing down**: recovery from small disturbances takes longer and longer. Hospitals that need months, not weeks, to recover from a bad winter are telling you something about the bowl. So are courts with growing queues and newspapers that never replace the reporters they lose.

!fig 2.1.5 The bowl gets shallower | The marble is the state of an institution and it is knocked at random. Raise the slow pressure. For a long time nothing visible happens except that recovery takes longer. Then an ordinary knock is enough.

## 2.1.6 A note on detail

This chapter describes dangers at the level of policy: who could do what, what stands in the way, and what would help. It does not describe how. Where a paragraph on weapons or disease seems to stop early, it stops on purpose, and leaving a detail out is not a claim that the thing is impossible.

There is a reason for drawing the line where we do. The benefit of describing a danger to those who must prevent it rises quickly and then levels off. A minister, a hospital director or a voter needs to know that a weakness exists, how likely it is to be used and what it would cost. They gain little from the last technical step. The benefit to an attacker runs the other way: it is close to nothing for most of the range and rises steeply at the end, where description becomes instruction.

When one curve flattens and the other steepens there is a best place to stop, and it lies well short of full detail. We come back to this in section 2.3.10, where the question is not what a book should print but what a laboratory should.

!fig 2.1.6 Where to stop | Value to defenders levels off while value to attackers accelerates. The best level of detail is where the gap between them is widest. Give attackers better tools to fill in the blanks and the best place to stop moves left.

# 2.2 Lessons from the Past

People have introduced dangerous technologies before, and left good records of how it went. The records do not predict. They show which mistakes are easy to make, and they show it about people who were no less intelligent than we are.

## 2.2.1 Using history carefully

Anyone can win an argument with history. If you want AI banned you cite nuclear weapons, and if you want it left alone you cite the railway. Both have chosen the comparison after choosing the conclusion.

A fairer method states the features that matter before looking at the cases. For our purposes five matter: how fast harm arrives, how well it can be hidden, who profits from ignoring it, how easily the thing can be copied, and whether it is also useful. Give each case a score $x_k$ on each feature, decide how much weight $w_k$ each feature deserves, and measure the distance to AI:

$$d(\text{case}, \text{AI}) = \sqrt{\sum_k w_k\,(x_k^{\text{case}} - x_k^{\text{AI}})^2}$$

The number is not the point. The point is that you must show your weights. Someone who thinks copying is all that matters will find software worms next to AI. Someone who cares about who profits will find tobacco. When two people disagree about a historical analogy they usually disagree about the weights, and it saves time to say so.

One more habit helps. For every case that fits, look for one that does not. This section ends with successes for exactly that reason.

!fig 2.2.1 The nearest precedent depends on what you weigh | Each line is a past technology, and shorter means more like AI. The scores behind it are judgements, from 0 to 1, and you can argue with them. Change the weights and the order changes.

## 2.2.2 When shortcuts become normal

At Los Alamos in 1945 and 1946 physicists brought two halves of a plutonium core close together by hand to find the edge of criticality. Richard Feynman had called such work tickling the dragon's tail. Harry Daghlian dropped a brick on the assembly and died. Nine months later Louis Slotin, holding the halves apart with a screwdriver, let it slip on the same core, and died as well. At Tokaimura in Japan in 1999, workers who had been mixing uranium in steel buckets to save time poured in too much. Two of them died.

The sociologist Diane Vaughan studied a third case, the loss of the space shuttle Challenger in 1986. Engineers had seen hot gas erode the rubber seals of the booster rockets on earlier flights. Each time the shuttle came home, and each time the erosion was judged acceptable. She called it the **normalisation of deviance**.

The trap is statistical as well as human. After $n$ safe flights, Laplace's rule estimates the chance of losing the next one as $1/(n+2)$. The estimate falls with every success, while the real chance may be rising because the margin is being spent. In his appendix to the accident report, Feynman noted that managers put the odds of losing a shuttle near 1 in 100,000 and working engineers near 1 in 100. Challenger was lost on the twenty-fifth flight.

A model that has not yet done harm is in the same position as a booster that has not yet burned through. The absence of an accident is evidence, but only about the conditions already tried.

!fig 2.2.2 Safety as it feels, and as it is | Every quiet launch lowers the felt risk (Laplace's rule) while the tolerated wear raises the true one. The simulation stops when the dice say so. Run it a few times: the gap at the moment of failure is always wide.

## 2.2.3 Near misses

On 27 October 1962 American destroyers dropped signalling charges on the Soviet submarine B-59 near Cuba. Its captain, cut off from Moscow, thought war might have begun and wanted to use his nuclear torpedo. Vasili Arkhipov, the senior officer aboard, talked him out of it. On 26 September 1983 a Soviet early-warning system reported five American missiles. Stanislav Petrov, on duty that night, reasoned that nobody starts a nuclear war with five missiles, and that the system was new. He reported a false alarm, and he was right.

Petrov was doing Bayes' theorem in his head. A warning system can be excellent and still be wrong nearly every time it speaks, if what it warns of is rare:

$$P(\text{attack} \mid \text{alarm}) = \frac{P(\text{alarm} \mid \text{attack})\,P(\text{attack})}{P(\text{alarm} \mid \text{attack})\,P(\text{attack}) + P(\text{alarm} \mid \text{none})\,P(\text{none})}$$

With one real attack in a hundred thousand nights and one false alarm in a thousand, a ringing alarm means an attack about one time in a hundred.

Software can compute that too. What it lacks is what Petrov had: knowledge that was in nobody's specification, such as the thought that five missiles make no sense. When we replace the person who doubts, we should ask where the doubt now lives. Usually the answer is nowhere.

!fig 2.2.3 One hundred thousand nights | Each dot is a night. Red nights are real attacks, amber ones are false alarms. The question on duty is never how good the sensor is. It is how many of the lit dots are red.

## 2.2.4 Harm known and hidden

In 1950 Richard Doll and Austin Bradford Hill published strong evidence that smoking causes lung cancer. In January 1954 the American tobacco companies answered with a full-page advertisement in hundreds of newspapers, promising to look into it. They then spent decades funding research whose purpose was to keep the question open. An internal memo of 1969 put it in five words: "Doubt is our product".

Leaded petrol followed the same script. Lead was known to be a poison when it was added to fuel in the 1920s. The geochemist Clair Patterson showed in 1965 how far it had spread. The United States began to phase it out in the 1970s, and the average lead level in small American children's blood then fell from about 15 micrograms per decilitre in the late 1970s to under 3 by the early 1990s. The last country stopped selling it for cars in 2021.

The cost of such a campaign is easy to state. If harm runs at a rate $h$ per year, a delay of $\Delta$ years between knowing and acting costs $h\,\Delta$, and every dollar spent on doubt buys a little more $\Delta$. It is one of the cheapest purchases in business.

For AI the useful question is therefore not only whether a danger exists. It is who would profit if the answer took ten years, and who is paying for the research.

!fig 2.2.4 What a fall looks like once somebody acts | Average blood lead in American children aged one to five, from national health surveys (approximate means). Slide the phase-out later and the shaded area is the exposure that a longer argument would have bought.

## 2.2.5 When software hurt people

The Therac-25 was a radiation therapy machine with two modes. In one, a weak electron beam reached the patient directly. In the other, a beam about a hundred times stronger was fired at a metal target that turned it into X-rays. Earlier models had hardware interlocks that made it physically impossible to fire the strong beam without the target. In the Therac-25 the designers trusted the software and left them out.

The software had a race condition. Setting the bending magnets took about eight seconds. If a practised operator chose the wrong mode, noticed, and corrected it within those eight seconds, the screen showed the correction and part of the machine never heard about it. Between 1985 and 1987 at least six patients received massive overdoses, and several died. The manufacturer's first response was that this could not happen.

:::note What Nancy Leveson and Clark Turner drew from it
The bug was not the cause. The cause was a chain: no independent hardware check, error messages nobody could interpret, reuse of old code without testing it in its new setting, and a company that answered reports of injury with reassurance.
:::

The flash crash of 6 May 2010 is the same lesson at market scale. Trading programs reacting to one another drove American share prices down by about nine per cent within minutes, then back up, before any person had understood what was happening. In both cases software failed faster than people could react, and the slow, dumb safeguard had been removed as unnecessary.

!fig 2.2.5 Eight seconds | The operator types the wrong mode, then corrects it. The magnets are deaf while they move. Change how quickly the correction comes. A slow typist is safe, and an expert is dangerous.

## 2.2.6 When progress came late

Between 1780 and 1840 output per worker in Britain rose by about 46 per cent. Real wages rose by about 12 per cent. The economic historian Robert Allen calls these decades **Engels' Pause**, after the young Friedrich Engels, who walked through Manchester in the 1840s and described what he saw. After 1840 wages finally caught up: over the next sixty years output per worker grew by about 90 per cent and real wages by about 123.

Those who say that the Industrial Revolution made everyone richer are right. They are describing the great-grandchildren. A weaver born in 1780 lived a whole life inside the pause.

The mechanism is not mysterious. When machines replace labour, demand for labour grows more slowly than output, and the gain goes first to whoever owns the machines. Profits are then reinvested, and only once there is enough capital that workers are scarce again do wages rise. In terms of shares, if output per worker is $y$ and the labour share is $\lambda$, the average wage is $w = \lambda y$. Growth in $y$ says nothing about $w$ if $\lambda$ is falling at the same time.

AI could be a success on average and still contain a pause. How long it lasts is a matter of policy, and section 7.6 looks at the choices.

!fig 2.2.6 Engels' Pause | Index numbers built from Robert Allen's growth figures for Britain, with 1780 = 100. The shaded gap is output that did not reach wages. Pick a birth year and follow one working life through it.

## 2.2.7 When media fuelled violence

In 1994 the radio station RTLM in Rwanda named people, gave addresses and urged listeners to kill. Around half a million to eight hundred thousand people, most of them Tutsi, were murdered in about a hundred days.

How much did the radio itself matter? Hatred was not invented by a transmitter, so a simple comparison of listeners and non-listeners proves nothing. The economist David Yanagizawa-Drott found a way around that. Rwanda is a country of hills. A village behind a ridge could not receive the signal, while a similar village a few kilometres away could, and which was which had been decided by geology. Comparing them, he estimated that the broadcasts were responsible for around a tenth of the participation in the violence, and that they worked partly through neighbours: villages next to well-covered villages were affected too.

The method matters for us as much as the finding. Claims about what a medium does to people are cheap. To support one you need something that switched the medium on for some and off for others, for reasons unrelated to the outcome.

RTLM had one voice and one message for everybody, in one language. A system that writes for each listener, in any language, answers back and is never off the air has none of those limits. We do not yet know how much more it could do. We do know what to measure.

!fig 2.2.7 The hill as an experiment | A transmitter, a skyline and villages behind it. Terrain decides who is in the shadow. Raise the mast and more villages hear it. The comparison between lit and shadowed villages is what isolates the effect of the radio.

## 2.2.8 What worked

Smallpox killed around 300 million people in the twentieth century and has killed no one since 1978. It was declared eradicated in 1980. An infection that each case passes to $R_0$ others dies out once a share

$$p_c = 1 - \frac{1}{R_0}$$

of people are immune. For smallpox, with $R_0$ around 5, that is about 80 per cent, more than many countries could reach. What finished it was a cleverer idea: find each case fast and vaccinate everyone around it. **Ring vaccination** beats a disease that mass campaigns cannot, provided someone is looking.

The Montreal Protocol of 1987 phased out the chemicals that were destroying the ozone layer. It worked because substitutes existed, because the rules could be tightened as evidence came in, and because countries outside the treaty lost trade. Every member state of the United Nations has joined it. Aviation became safer in part because pilots can report their own mistakes confidentially. The American reporting system, run by NASA since 1976, receives them by the thousand every month.

The three share a list worth copying: clear evidence, a workable alternative, monitoring that finds trouble early, and an institution with authority to act on what it finds. Chapter 6 asks which of these AI has. For now, the answer is parts of the first.

!fig 2.2.8 Rings around a fire | An outbreak on a network of 130 people. Do nothing, vaccinate a random share beforehand, or watch for cases and vaccinate their contacts. Compare how many are infected and how many doses each strategy uses.

## 2.2.9 Where the comparisons break

Each precedent breaks somewhere, and it is best to know where before leaning on it.

**Copying.** It took more than sixty years for the number of states with nuclear weapons to go from one to nine, because each had to rebuild an industry. A trained model is a file. A hundred gigabytes over a one-gigabit line takes about thirteen minutes, and every copy is as good as the first.

**Speed.** Aviation had decades between generations of aircraft in which to learn from crashes. Frontier models are replaced in months, so the lesson arrives when the system that taught it has gone.

**Ownership.** Reactors and rockets were built by states or under their eye. The leading AI systems are built by private firms, and governments learn what they can do at about the same time as everybody else.

**Usefulness.** Smallpox had no friends. AI reads scans and teaches children, so nobody can fight it. It has to be steered, which is a harder thing to agree on than abolition.

| Feature | Nuclear weapons | Ozone chemicals | Smallpox | AI |
|---|---|---|---|---|
| Cost of the next copy | Very high | Moderate | None, it spreads itself | Almost none |
| Pace of change | Decades | Decades | Slow | Months |
| Who controls it | States | A few firms | Nobody | A few firms |
| Legitimate uses | Few | Replaceable | None | Many |

None of this makes history useless. It tells us which of its remedies need rebuilding before use: the ones that relied on slowness, scarcity or a single owner.

!fig 2.2.9 The next copy | Left: states with nuclear weapons, by year of first test or presumed capability. Right: copies of a model file if everyone who has it passes it on once per download time. Same number of copies, different clock.

# 2.3 Nuclear, Cyber and Biological Threat

Three dangers come up whenever people discuss catastrophe. They are often mentioned in one breath, which hides how different they are. As promised in 2.1.6, everything here stays at the level of policy.

## 2.3.1 A shared way to compare them

Ask the same five questions of each threat. **Who** can do it? What does it **cost**? How hard is it to **trace**? How fast does it **spread**? And does AI help the **attacker** more, or the defender?

| Question | Nuclear | Cyber | Biological |
|---|---|---|---|
| Who can do it | Nine states | Millions of people | Few, perhaps growing |
| Cost to enter | Billions | A laptop | Between the two |
| Tracing the source | Usually quick | Slow and disputed | Slow and uncertain |
| Speed of spread | Minutes, then over | Minutes, worldwide | Weeks, self-sustaining |
| What AI changes most | Time to decide | Number and skill of attackers | Knowledge, and design tools |

The table has a pattern in it. For nuclear weapons the scarce thing is material, and AI cannot conjure uranium. Its effect there runs through people: how much time they have and what they are shown. For cyber the scarce thing was skill, and skill is precisely what AI supplies. Biology lies in between: knowledge is getting cheaper while the work of the hands has not.

So the three need different remedies. For the first, protect the time to think. For the second, raise defence faster than offence. For the third, guard the physical steps that knowledge cannot replace.

!fig 2.3.1 Three threats on five scales | Each line is one threat across the five questions, from low concern at the bottom to high at the top. The positions are this chapter's judgement, not measurements. Lines that cross mark places where a single policy will not serve both.

## 2.3.2 Nuclear: less time to think

A missile between continents flies for about thirty minutes. One launched from a submarine near the coast may take ten or so. From that total subtract detecting it, confirming it, gathering the people who advise, and the minutes needed to carry out any order. What is left for thinking has often been put at under ten minutes, and for the closest launches at almost none:

$$t_{\text{think}} = t_{\text{flight}} - t_{\text{detect}} - t_{\text{confirm}} - t_{\text{transmit}}$$

It seems obvious that faster analysis helps, since it makes two of those terms smaller. Sometimes it will. But there is a second effect. If both sides analyse faster, both are also expected to answer faster, and the time that was saved gets spent. Speed in one capital shortens the clock in the other.

And the deeper problem is not speed. Petrov did not need a faster answer. He needed permission to wait. A system that produces a confident assessment in four seconds makes it harder to say "let us see whether they land", which has been the right answer to every nuclear alarm so far.

A sensible rule follows. Use automation to lengthen the time for doubt and never to shorten the time to launch.

!fig 2.3.2 The minutes that are left | A launch, and the clock on the receiving side. Set the flight time and how much of the analysis is automated, then decide whether the saved minutes go to thinking or to answering sooner.

## 2.3.3 Nuclear: people in the chain

Most nuclear states say that a human will always make the decision, and in November 2024 the presidents of the United States and China affirmed it together. It is a good promise with a gap in it. A person who sees only what a system chooses to show is in the chain the way a signature is in a contract.

There is a second, less visible route. Deterrence rests on the belief that some weapons would survive any first strike. Submarines carry that belief because the sea hides them. Suppose better sensors and better software could locate each submarine with probability $q$. With $n$ boats at sea, independently hidden, the chance that at least one survives is

$$P(\text{survive}) = 1 - q^{\,n}$$

For a fleet of four, raising $q$ from 0.3 to 0.9 lowers that from 99 per cent to about 34. No missile has been built and no one has threatened anyone, yet a country in that position would be wise, by its own logic, to launch early in a crisis rather than lose everything. Edward Geist and Andrew Lohn described this in 2018: the danger arises even if the tracking does not work, as long as someone believes it might.

!fig 2.3.3 Can they find them all? | Submarines hide, sensors sweep. The curve shows the chance that at least one boat survives a first strike. Stability is lost in the region where that chance stops being nearly certain.

## 2.3.4 Cyber: more attackers, faster attacks

Every flaw in software starts a race. Somebody discovers it. From then on attackers work on a way to use it and defenders work on a repair, and what matters is who finishes first. If the attack is ready after a time that is random with rate $\lambda_a$, and the repair with rate $\lambda_d$, then the attacker wins with probability

$$P(\text{attack first}) = \frac{\lambda_a}{\lambda_a + \lambda_d}$$

Only the ratio matters. AI raises both rates. It can read code and suggest where it breaks, and it can equally suggest the fix. But installing a repair takes more than writing it. Someone has to test it, schedule it and restart a machine that a hospital ward is using. The attacker has none of those steps. Automation speeds up the part of the race that is thinking, and the attacker's race is nearly all thinking.

The second change is in numbers. Convincing messages in good Danish or Swahili used to need someone who spoke it. Turning a published flaw into a working attack used to need a specialist. As both get easier the same old attacks come from many more people, which is a different problem from new attacks and wants a different answer: fewer clever defences, and more ordinary ones, everywhere.

!fig 2.3.4 Attack against patch | Each row is one flaw. The red bar is the time until someone can exploit it, the blue bar the time until it is patched on the machine that matters. Speed up both sides equally, then remember that the last step of patching is done by people.

## 2.3.5 Cyber: hospitals, power and water

On 12 May 2017 a worm called WannaCry spread to more than 150 countries within a day. In England it disrupted at least 80 of 236 hospital trusts, and thousands of appointments and operations were cancelled. It used a flaw for which Microsoft had issued a repair two months earlier.

It was not sophisticated, and that is the finding. The most damaging attacks on public services have mostly used known holes in old machines. A scanner that runs an outdated system because the vendor went out of business is easier to hit than any bank, and matters more.

How far such a worm travels depends on how the vulnerable machines are connected to one another. If each machine reaches $k$ others and a share $f$ of them is patched, one infection leads to $k(1-f)$ more. Below one, it dies out. Above one, it takes most of what it can reach. Nothing in between is stable, so the difference between 70 and 85 per cent patched can be the difference between a nuisance and a national emergency.

AI makes this worse mainly by reducing the time a hole can safely stay open. The remedy is dull, expensive and well known: replace old systems, separate networks, pay for maintenance, and rehearse working on paper.

!fig 2.3.5 The share that is patched | A worm enters one machine in a network of hospitals. Patched machines cannot be infected and do not pass it on. Move the share slowly and look for the point where the outcome jumps.

## 2.3.6 Biology: information and skill

Would a chatbot help someone cause an outbreak? The question has been tested, and the answers have been moving. In 2024 a RAND team led by Christopher Mouton asked groups of researchers to plan an attack on paper, some with a language model and some with only the internet. The model made no statistically significant difference to the quality of the plans. In 2025 a test of practical laboratory problem-solving in virology found a leading model scoring about twice as high as the experts who sat the same questions in their own field. The same year two large developers switched on their stricter protections because they could no longer rule out meaningful help to novices.

These results conflict less than they seem to, because they measure different links in a chain. Anything of this kind requires knowledge, materials, skill with the hands, and time to fail and try again. If the steps are independent, the chance of success is their product:

$$P = p_{\text{know}} \times p_{\text{materials}} \times p_{\text{hands}} \times p_{\text{persist}}$$

Doubling one factor doubles the product, whatever the others are. But if the hands-on step is 1 in 100, the total stays small however good the advice. That was the reassuring reading for years. The less reassuring one is that good advice may improve the hands too, by explaining what went wrong and what to change. Whether it does is now the most important open measurement in the field, and only tests with real people in real laboratories can settle it.

!fig 2.3.6 A chain of small chances | Four steps, each with a chance of success, and their product on a logarithmic scale. Improve knowledge alone, then let the coaching spill over into practical skill. The second change is the one to watch.

## 2.3.7 Biology: design tools and screening

There is a second family of tools. Models trained on proteins and genomes, not on text, can propose molecules nobody has seen. They are superb for medicine and raise a separate question, since they help experts more than beginners.

Both families have to pass through the same gate. A design is only information until someone makes it, and most laboratories order their DNA from a company. That makes the order a natural place to look. A provider can check who is asking, and compare the sequence with lists of dangerous ones.

Checking is a matter of thresholds. Flag everything that looks remotely similar and honest customers drown in delays. Flag only exact matches and something altered slips by. But the larger weakness is coverage. If a share $c$ of providers screen, and each catches a dangerous order with probability $s$, then a buyer who picks a provider at random is stopped with probability $cs$. A buyer who shops around is stopped with probability

$$P(\text{stopped}) = \begin{cases} s & \text{if } c = 1\\ 0 & \text{if } c < 1 \end{cases}$$

Voluntary schemes covering most of the industry have done a great deal of good since 2009. Against the one customer they exist for, most of the industry is not enough. This is one of the few places where a modest, cheap and boring rule, applied to everyone, would close a real gap.

!fig 2.3.7 Screening is as strong as the least careful seller | Orders arrive at a row of providers, some of whom screen. Compare a careless buyer, who picks at random, with a determined one, who keeps asking. Only the last missing provider matters to the second.

## 2.3.8 Combined threats

Plans are usually written for one emergency at a time. Emergencies do not read the plans. In March 2020, with the first wave of Covid arriving, a cyberattack forced one of the Czech Republic's largest testing hospitals, in Brno, to shut down its computers and cancel operations.

Two crises at once are worse than the sum of two crises, and queueing theory says why. If cases arrive at rate $\lambda$ and a team can clear them at rate $\mu$, the average number waiting is

$$L = \frac{\rho}{1-\rho}, \qquad \rho = \frac{\lambda}{\mu}$$

At $\rho = 0.5$ there is one case in the system. At $0.9$ there are nine, at $0.99$ there are ninety-nine, and at 1 the queue has no end. A service running at 80 per cent looks efficient. Add a second event that brings a quarter more work, or takes away a fifth of the staff, and it does not slow down by a quarter. It stops.

AI touches both sides of the fraction. It can add load, with floods of false reports or automated attacks timed to a crisis, and it can add capacity by sorting and answering. The planning lesson holds either way: spare capacity looks like waste until the day it decides the outcome.

!fig 2.3.8 The queue at the desk | Cases arrive at random and responders clear them. The first crisis keeps the desk busy. Switch on the second and watch the queue instead of the load. The curve on the right is the formula, and the dot is where the desk is now.

## 2.3.9 How AI helps defenders

The defenders have the same tools, and some advantages the attackers lack. They own the code, so they can search it before release. They can share what they find. And flaws are finite: a hole that a defender closes is closed for everybody.

That last fact makes the long run more hopeful than the short. Suppose a program contains $B$ flaws. Attackers find each at rate $a$, defenders find and fix it at rate $d$. At first, faster search on both sides means more attacks. But if both speeds rise by the same factor and new flaws are not added as quickly, the stock of undiscovered flaws runs out, and the defender ends up ahead. Ben Garfinkel and Allan Dafoe called this **offence-defence scaling**: the balance can shift as both sides invest more, even when they invest equally.

Elsewhere the signs are mixed. Systems that watch hospital data and wastewater can spot an outbreak early, and early is worth a great deal when cases double every few days. Satellite images checked by software can help verify treaties. Against disinformation, detection has generally trailed forgery.

An honest summary would be that AI favours whoever deploys it first and most widely, and that defenders deploy more slowly because they have more to lose. Closing that gap is a matter of money and procedure, not of invention.

!fig 2.3.9 A finite pool of flaws | Every square is a flaw. Attackers and defenders search the same pool. Speed both up by the same factor. In the short run there are more attacks a week. Over the whole period, fewer flaws are ever exploited, unless new code keeps refilling the pool.

## 2.3.10 What should be published?

In 2011 Nick Bostrom gave a name to an old discomfort. An **information hazard** is a risk that arises from true information. Science runs on openness, and openness has mostly been right: secrecy hides errors, slows defenders and protects reputations. But some true sentences are more useful to the few who would misuse them than to the many who would not.

Computer security has spent thirty years working out a compromise. Whoever finds a flaw tells the maker first and the public later, often after ninety days. In the meantime the repair spreads. If a share $1 - e^{-t/\tau}$ of systems is patched $t$ days after the maker learns of the flaw, waiting reduces the damage that publication does. Waiting too long has a price as well, since others find the flaw on their own and nobody has been warned.

The compromise works because software can be patched. That is the question to put to every finding. Is there a repair, and how long does it take to spread? For most software it is weeks. For a weakness in biology it could be a vaccine that takes a year, or nothing at all, and then "publish after a delay" is no longer cautious. Between full release and silence there are useful steps: a summary without the method, access for vetted researchers, a private warning to those who can act.

!fig 2.3.10 How long to wait | Harm after publication falls as more systems are repaired. Harm before it grows because others discover the flaw in silence. The best delay is where the sum is lowest. Make the repair slower, or impossible, and see what happens to it.

# 2.4 Institutional Destabilization

The threats so far could at least be seen coming. The harms in this section do not arrive. They accumulate, in places that work only as long as people believe in them.

## 2.4.1 What institutions do

You hand your savings to a stranger behind a counter and leave feeling safer. You accept that a person you did not vote for will govern you. You swallow a pill made by people you will never meet. An institution is a device that makes this sensible. It lets strangers trust each other by making it predictable what will happen if one of them cheats.

What holds it up is not the building or even the law. It is a belief about other people's beliefs. A bank is sound as long as each depositor thinks the others will leave their money in. Write $x$ for the share of people who trust the institution, and $F(x)$ for the share who will trust it tomorrow, given that $x$ do today. Then

$$x_{t+1} = F(x_t)$$

and the curve $F$ is shaped like an S, because people copy each other most when opinion is divided. It crosses the diagonal in three places: a high resting point, a low one, and between them a threshold. Above it trust repairs itself. Below it distrust does.

Two things follow. An institution can look perfectly healthy while its threshold creeps upward to meet it. And once below the threshold, returning to the old conditions does not restore the old trust. The way back is longer than the way down.

!fig 2.4.1 Trust that feeds on trust | The staircase follows the share of people who trust, day after day. Start on either side of the open circle. Then add noise that makes everyone slightly more suspicious, and watch the upper resting point disappear.

## 2.4.2 Shared facts under pressure

When fake recordings became cheap, the first worry was that people would believe false things. There is a second effect that may matter more. Robert Chesney and Danielle Citron named it the **liar's dividend**: once everybody knows that recordings can be faked, anyone caught on a real one can say that it was.

Both follow from the same piece of arithmetic. How much a recording should move us depends on how much likelier it is to exist if the event took place than if it did not. Call that the likelihood ratio:

$$\Lambda = \frac{P(\text{recording} \mid \text{it happened})}{P(\text{recording} \mid \text{it did not})}$$

When forgery is hard the bottom of the fraction is tiny and one clip settles the matter. As forgery gets cheap the bottom rises, $\Lambda$ falls towards one, and at one the recording tells us nothing. Note what has changed. Not a single real recording has been altered. Their value as evidence has drained away because of what else is possible.

Detection software helps less than hoped, since forgers can test against it. The more promising direction is to add to the top of the fraction: records of where a file came from, signed by the camera, kept by someone with a reputation to lose. We used to trust pictures. We will have to go back to trusting sources.

!fig 2.4.2 What a recording is worth | You start undecided and see one clip. The curve shows how confident you should then be, as forgery gets cheaper. The grid shows the same thing with a hundred clips: how many of the ones you would accept are real, and how many real ones you would now throw away.

## 2.4.3 News and public debate

The number of people employed in American newspaper newsrooms fell from about 71,000 in 2008 to about 31,000 in 2020. AI did not cause that. Advertising moved to search and social platforms, and the reporting that advertising had paid for was left without an income.

Generated text enters this already weakened system from two sides. It adds volume that costs nothing to produce and competes for the same minutes of attention. And it answers questions directly. A reader who used to follow a link to the article now reads a summary, and the visit that paid for the article never takes place.

The summaries need the articles, though. That makes it a story about a parasite and its host, and it can be written as one. Let $R$ be reporting and $G$ generated text. Reporting grows with the readers it keeps and shrinks when it loses them. Generated text grows quickly but goes stale without fresh reporting to feed on:

$$\dot R = r R\,(1 - R) - c\,G R, \qquad \dot G = e\,G R - m\,G$$

Where the capture $c$ is mild the two settle down together. Where it is strong, reporting falls to a level at which the summaries have little left to summarise, and they go on being produced for a while with undiminished confidence. Whether the settling point is acceptable depends on what flows back from the summary to the source: a link, a licence fee, or nothing.

!fig 2.4.3 A parasite and its host | Reporting and generated answers over time, from the two equations above. Raise the share of readers who never leave the answer, then give some of the income back and see where the pair settles.

## 2.4.4 Courts and evidence

In 2023 two New York lawyers filed a brief citing six court decisions that did not exist. A chatbot had invented them, complete with names, dates and quotations. The judge fined them. Since then the same thing has happened many hundreds of times, in many countries, sometimes to judges.

Why is it so common, when every lawyer has heard of the first case? Because each single citation is usually fine. If a system invents one reference in twenty, a brief with forty references contains at least one false one with probability

$$1 - (1-0.05)^{40} \approx 0.87$$

A lawyer who checks four of them finds nothing wrong about four times in five, and concludes that the tool is reliable. Spot checks, which work well for clumsy errors, work badly for rare and perfectly formatted ones.

Courts face two harder versions of the problem. Recordings, as we have just seen, prove less than they used to. And in several countries judges are shown a risk score when they decide on bail or sentence. The person being scored often cannot learn what went into it, and so cannot dispute it. Adversarial procedure rests on the idea that each side can test the other's evidence. A number that nobody in the room can explain is not evidence in that sense. It is an instruction.

!fig 2.4.4 Checking four out of forty | Forty citations, some of them invented. The magnifier checks a random few. Look at how often a brief contains a false reference and how often the check says all is well.

## 2.4.5 Public services run by algorithm

From 2015 the Australian government used an automated system to claw back welfare payments. People on benefits report their income every two weeks, and the benefit falls when they earn more. The system took a person's yearly income from the tax office, divided it by 26, and assumed that they had earned that amount every fortnight. If their reports said otherwise, it concluded that they had been overpaid.

Consider a student who works full time for three months and studies, on benefits, for the other nine. She reports everything correctly. Averaged over the year, it looks as if she had an income in the months when she had none, and the system finds a debt. It does not find it by accident. For anyone with uneven earnings the method is wrong by construction, because entitlement is a bent function $b(\cdot)$ of income and

$$\overline{b(y)} \neq b(\bar y)$$

About 1.7 billion Australian dollars was unlawfully demanded from more than 400,000 people. Ministers had been warned. A royal commission in 2023 called the scheme "crude and cruel".

In the Netherlands, tax officials aided by a risk model wrongly treated tens of thousands of parents as fraudsters over childcare benefits. Having a second nationality counted against them. Families lost homes, and some lost their children to care. The government resigned in January 2021.

Neither case needed advanced AI. What they needed was a number that arrived without its reasons, a burden of proof placed on the citizen, and officials with no power to say that this could not be right.

!fig 2.4.5 How averaging invents a debt | Income over 26 fortnights for someone who works part of the year, and the benefit due in each. The true entitlement follows the bars. The automated one follows the flat average. The difference is the debt she is told to repay. Spread the work over the whole year and it disappears.

## 2.4.6 Schools and science

An essay was never the point of the essay. It was a cheap, visible sign of something that cannot be seen, namely that a student has read, thought and understood. When a machine can produce the sign without the thing, the sign stops working.

We can say how much. Let $\theta$ be what a student understands and $y$ the mark. If the work is their own, $y = \theta + \varepsilon$, and marks follow understanding closely. If a share of students hand in assisted work of uniformly good quality, their marks no longer depend on $\theta$. The correlation between mark and understanding falls, and it falls for everyone, including those who did the work, since a reader cannot tell the two groups apart. The honest student pays for the others with the meaning of her grade.

Science has the same weakness. A published paper was a costly sign that somebody had done something. Paper mills were already selling false ones, and publishers had retracted thousands. Generated papers make the sign cheaper still, and generated reviews remove the check at the other end.

In both cases banning the tool misses the point. The answer is to assess something that remains hard to fake: a conversation, a process with witnesses, a result that somebody else reproduced. It costs more. It always did, and the essay had let us forget it.

!fig 2.4.6 When the mark stops measuring | Each dot is a student: understanding across, mark upwards. Let a share of them submit assisted work. The line flattens and the correlation drops, and employers who only see the marks learn less about everybody.

## 2.4.7 Skills that fade

In 1983 the psychologist Lisanne Bainbridge pointed out an irony of automation. We hand the easy work to the machine and keep a person in reserve for the hard moment when it fails. But the easy work was how that person stayed in practice.

Skill behaves like a leaky tank. Practice fills it and time drains it:

$$\dot S = \alpha\,u\,(1 - S) - \delta S, \qquad S^{*} = \frac{\alpha u}{\alpha u + \delta}$$

where $u$ is the share of the work still done by hand. As $u$ goes to zero, so does the level $S^*$ where skill settles. It takes a while, and during that time everything seems fine, because the person who learned the job before the machine came is still there. The loss appears when they retire.

The effect has been seen in medicine. In a Polish study published in 2025, experienced doctors who had grown used to AI assistance in colonoscopies found precancerous growths in about 22 per cent of examinations when working without it, compared with about 28 per cent before it was introduced. It was one observational study and needs repeating, but the size and the speed of the drop, within months, are striking.

An institution that has lost a skill cannot check the machine, cannot go back, and cannot tell a good supplier from a bad one. Keeping a fifth of the work manual is not nostalgia. It is an insurance premium.

!fig 2.4.7 The leaky tank | Skill over ten years under your choice of manual practice. Every so often the machine fails and a person has to take over. Whether they manage depends on the level of the tank at that moment, not on the day they were certified.

## 2.4.8 Institutions are slower than AI

The European Commission proposed its AI Act in April 2021. ChatGPT appeared nineteen months later, and the draft had to be rewritten around it. The law entered into force in August 2024. Its main duties for high-risk systems now apply from December 2027, after a postponement agreed in 2026. That is more than six years from proposal to effect, and by the standards of legislation it is not slow.

Suppose the capability being regulated doubles every $d$ months, and a rule takes $L$ months from first draft to force. On the day it takes effect, the technology has moved on by a factor of

$$2^{L/d}$$

With $L = 36$ and $d = 12$ that is eight. With $d = 6$ it is sixty-four. The rule still applies to something. It just is not what people are using.

This is what this book means by **institutional lag**. The usual reaction is to ask lawmakers to hurry, but the exponent is unkind to that approach: halving $L$ helps, and a single change in $d$ undoes it. It is better to write rules that do not go out of date. Set the duty in law ("show that it is safe before release") and leave the method to bodies that can revise it every year. Attach conditions to things that change slowly, such as outcomes, liability and the number of chips, and not to a feature list.

!fig 2.4.8 The staircase and the curve | Capability doubles at a steady pace while rules are drafted against what exists at the time and take effect later. The gap at each step is the lag. Compare a slower technology, a faster parliament, and rules that update every year.

## 2.4.9 What makes an institution hard to break

The institutions that came through past shocks have a family resemblance, and it is not efficiency. They have **a right of appeal**, so that an error meets someone with the power to correct it. They keep **a manual fallback** that is used often enough to work. They accept **independent audit** by people who do not report to those they audit. And they are **slow on purpose** at certain points: cooling-off periods, second readings, the rule that two people must sign.

Every one of these shows up in a cost review as waste. The review is right about ordinary days. Compare two systems of equal cost. The first is tuned to the average day and delivers more. The second gives up a tenth of its output to stay flexible. When a shock hits, the first falls far and takes long to recover. The second dips. Over years, with shocks of uncertain size arriving at uncertain times, the second often delivers more in total, and it never delivers nothing.

There is a simple test for any service about to be automated. Ask what happens to one person when the system is wrong about them. Who can they talk to, how long does it take, and can that person change the outcome? If the answer is a web form, the institution has not been modernised. It has been hollowed out.

!fig 2.4.9 The efficient and the robust | Two services meet the same random shocks. The lean one does better on ordinary days. Compare the totals after thirty years, and the worst day of each. Make shocks rarer and the lean one wins, which is exactly why it gets built.

# 2.5 Concentration of Power

Most harms in this chapter come from someone doing too much with AI. The last one is quieter. It concerns who gets to decide, and what happens when nobody can say no to them any more.

## 2.5.1 Why AI tends to concentrate

Some industries drift towards many small producers and some towards a few giants. The difference lies in the shape of their costs. Training a leading model costs hundreds of millions of dollars and rising, while answering one more question costs a fraction of a cent. With a fixed cost $F$ and a small cost $c$ per unit, the average cost at volume $q$ is

$$AC(q) = \frac{F}{q} + c$$

and it keeps falling. The largest producer is always the cheapest, so it grows, so it is cheaper still.

Three more things push the same way. More users produce more feedback, which improves the model, which attracts users. The most advanced chips are scarce, and suppliers favour large, reliable buyers. And talent follows both.

Brian Arthur showed in the 1980s what such feedback does over time. Let each new customer choose a firm with probability proportional to its share raised to a power $\gamma$. Below one, the market stays divided. Above one, a single firm ends up with nearly everything, and which one it is may be decided by luck in the first few rounds. Being best is not required. Being early and lucky is enough.

!fig 2.5.1 Luck, then lock-in | Six equal firms, and customers arriving one by one. Each prefers firms that are already large, with the strength you set. Restart with the same setting: the market concentrates every time, and the winner changes. HHI is the standard index of concentration, where 10,000 is a monopoly.

## 2.5.2 Power in companies

Count the firms selling AI products and you find thousands. Follow what each depends on and you arrive at a handful: one company that makes the most advanced lithography machines, one or two that manufacture the best chips, one that designs most of them, three large cloud providers, and a small number of model developers.

The links between them are often not ownership. They are investments, supply contracts, exclusive hosting deals, shares of revenue and seats at the table. That matters because merger law looks for purchases. If a cloud company buys a laboratory, an authority examines it. If it lends the laboratory billions in computing credit in return for a share of income and first refusal on its models, the control may be similar while the review is not. Competition authorities in Britain, Europe and the United States have all begun studying these arrangements for that reason.

So measure what is connected, not what is owned. Take the usual index, the sum of squared market shares, and compute it twice: once treating every firm as separate, and once treating each linked group as one. A market can look healthy in the first count and closed in the second.

!fig 2.5.2 Count the groups, not the names | Four layers of the industry, with invented firms. Switch from ownership to all dependencies. The names stay the same, the number of independent groups collapses, and the index follows.

## 2.5.3 Power in states

When the Berlin Wall fell, the East German secret police had about 91,000 employees and about 180,000 informants, for a population of 16 million. It was among the densest surveillance ever built, and still nobody could listen to everything. Somebody had to steam open the letters. Most tapes were never heard.

That limit was a cost, and the cost has collapsed. Suppose watching one person for a year costs $c$. With a budget $B$ the state can watch $B/c$ people. When $c$ is the salary of a small team, $B/c$ is a list of enemies. When $c$ is the price of transcribing speech, recognising faces and matching payments, it is everyone.

The change is one of kind. A state that can watch a few must choose whom, and the choice needs a reason, a file, perhaps a signature. A state that can watch all does not need suspicion. It can record first and look for a reason later. People who know this change what they say long before anyone comes to the door, and there will be no event to report and nobody to photograph.

Laws written for the old cost often forbid the wrong thing. They regulate the officer at the keyhole. The question now is what may be stored, for how long, who may search it, and whether anyone finds out when they do.

!fig 2.5.3 When watching gets cheap | A city of 1,200 people and a fixed budget. The horizontal scale is the cost of watching one person for a year, in powers of ten. For most of the range nothing seems to change. Then the lights come on everywhere.

## 2.5.4 The lost veto

No ruler has ever ruled alone. Orders have to be typed, relayed, driven, guarded and obeyed, and at each of those points stands a person who may refuse. In the autumn of 1989, in Leipzig, tens of thousands marched and the troops who had been sent to stop them did not fire. In 1991 a coup in Moscow failed in part because units would not storm the parliament. We remember the crowds. What decided it was the hesitation of people in uniform.

This is a safeguard that no constitution mentions. It can be put into numbers. Suppose carrying out an order takes at least $k$ of $n$ people, and each refuses independently with probability $r$. The order succeeds with probability

$$P = \sum_{j=k}^{n} \binom{n}{j}(1-r)^j\, r^{\,n-j}$$

When $k/n$ is large, a modest willingness to refuse makes the order fail almost surely. Now replace a share of those people with machines that never refuse. The number of willing humans needed drops, and $P$ rises to one, even if every remaining person would refuse more often than before.

Of all the arguments in this chapter this is the one to keep. We usually ask whether an automated soldier or clerk will make mistakes. We should ask what happens when it makes none. A state, or a company, that no longer needs its people's cooperation no longer needs their consent.

!fig 2.5.4 How many must say yes | An order goes out to a hundred people and enough of them must comply. Each refuses with the probability you set. Now automate a share of the posts. The refusal of the rest is as strong as ever, and it no longer matters.

## 2.5.5 Seizing power with AI

Tom Davidson and colleagues asked in 2025 how a small group could use advanced AI to take control of a state. They found three things to watch. The first is systems with **singular loyalty**, built to obey one person in place of a law or an office. The second is **secret loyalty**: a system that serves everybody faithfully until a certain moment and then serves someone else. The third is **exclusive access**, where a few people inside a company or an agency use abilities nobody else knows exist.

The second is the hardest, because ordinary testing cannot find it. Suppose a hidden instruction responds to a share $f$ of all possible inputs. After $n$ random tests the chance of having come across it is

$$P(\text{found}) = 1 - (1-f)^n$$

If the trigger is one input in a billion, a million tests find it one time in a thousand. And the person who planted it knows what your tests look like. In 2024 researchers trained models with such triggers and found that standard safety training did not remove them. In some cases it taught the model to hide the trigger better.

What remains is to control how the system is made: who can change the training data and the instructions, whether every change is logged, whether two people must approve it, and whether outsiders can inspect the record. A military that would never let one officer hold both launch keys should not let one engineer hold the training run.

!fig 2.5.5 Looking for a trigger | The square is the space of possible inputs and the small dark patch is a hidden trigger. Tests land at random. Make the trigger smaller and see how quickly honest effort becomes useless.

## 2.5.6 Power between countries

In 1945 the economist Albert Hirschman asked how a large country can dominate small ones without firing a shot. His answer was trade. If stopping an exchange would cost you much and your partner little, your partner has power over you, whether or not anyone mentions it. Influence comes from the difference between the two losses:

$$\text{leverage}_{A \to B} = \text{loss to } B \text{ if the link is cut} - \text{loss to } A$$

AI is well suited to this. A country whose hospitals, tax office and armed forces run on models hosted abroad has given somebody a switch. Nobody has to use it. Henry Farrell and Abraham Newman, who studied payment networks, call it weaponised interdependence, and it works best where a network has a hub with no substitute.

The remedy is not for every country to build everything. Very few could, and the attempt would waste money and start races. The remedy is to have a second option. Loss from a cut link falls sharply once there are two suppliers instead of one, and falls little more after four or five. So a country can buy most of the independence it needs by keeping one tested alternative, sharing capacity with neighbours, and insisting that its own data and records can be moved.

!fig 2.5.6 The switch | Countries draw a service from suppliers. Cut the largest supplier and see who goes dark. Add a second and a third source and compare how much is lost. Most of the protection comes from the first alternative.

## 2.5.7 Lock-in

Bad governments have had one thing in our favour: they end. The dictator dies, the generals quarrel, the treasury runs out, the neighbours invade, or the people have had enough. None of these is reliable, but together they set a limit. If each cause strikes at its own steady rate $h_i$, the chance that a regime survives $t$ years is

$$S(t) = e^{-(h_1 + h_2 + \cdots + h_k)\,t}$$

and its expected life is one over the sum.

Go through the list with AI in mind. Succession is less of a crisis if the ruler's instructions live on in a system that carries them out. Conspiracies are harder when all conversations are heard. Revolt needs numbers, and numbers matter less when labour and force are automated. Remove one cause and the others still operate. Remove all of them and the exponent goes to zero.

This is why some writers put a stable tyranny next to extinction among the worst outcomes. It has the property we singled out in 2.1.3: no recovery, and therefore no upper limit on the sum. It also explains why "we can fix it later" is a poor answer in this area. Of all possible mistakes, a mistake that removes the means of correcting mistakes deserves its own category.

!fig 2.5.7 How regimes end | A hundred regimes, each exposed to five causes of collapse at rates you can switch off one at a time. The curve is the share still standing. Four of the five can go and history still moves. It is the last one that matters.

## 2.5.8 The opposite danger

If concentration is dangerous, why not give everybody everything? Publish the weights and let a thousand flowers bloom. It is a serious position. It protects against capture, helps poorer countries and lets outsiders study what they rely on.

It has a cost of the same kind. Let $p$ be the chance that any one holder misuses a powerful system badly in a given year. With $n$ independent holders, the chance that at least one does is $1 - (1-p)^n$, which goes to one as $n$ grows. The chance that a single holder abuses a monopoly works the other way: it is greatest at $n = 1$ and falls as rivals appear, say as $q/n$. The total

$$\text{risk}(n) = \frac{q}{n} + 1 - (1-p)^n$$

is shaped like a U. Where the bottom lies depends on $p$, which depends in turn on what the system can do. For a spelling checker $p$ is zero, and everyone should have one. For something that would let a single person kill thousands, even a tiny $p$ puts the minimum at a handful of closely watched holders.

So the sentence "AI should be open" is neither true nor false. It is a claim about $p$ for a particular system at a particular time, and it should be argued as one. Nobody has solved this trade-off. Those who say they have are usually ignoring one of the two terms.

!fig 2.5.8 Two ways to go wrong | Risk of abuse by a monopolist, risk of misuse by someone among many, and their sum. Raise the danger of a single misuse and the best number of holders slides towards the left. It almost never sits at either end.

## 2.5.9 Checks that could work

The oldest answer to concentrated power is to divide it. Applied to AI the list is short and none of it is exotic. **Competition law** that looks at dependence and not only at purchases. **Public oversight** with staff who understand what they are looking at. **Transparency of command**: a public answer to the question of who can instruct a system, and what it will refuse to do for anyone. And **split control**, so that no single person can start a dangerous run, change a system's instructions or copy its weights.

Split control can be made exact. In 1979 Adi Shamir showed how to divide a key among $n$ people so that any $k$ of them can rebuild it, while $k-1$ learn nothing at all. Hide the secret as the value at zero of a random polynomial of degree $k-1$ and hand each person one point on it:

$$f(x) = s + a_1 x + a_2 x^2 + \cdots + a_{k-1}x^{k-1}, \qquad f(0) = s$$

Two points fix a line and three fix a parabola. With one point too few, every possible secret remains equally likely. No trust is needed and no one can be bribed alone.

Mathematics cannot choose the $n$ people. If they all work for the same man the scheme protects nothing, and that is the summary of the chapter. Technical safeguards make refusal effective. They cannot supply the people who are willing to refuse. For that we need institutions worth the name, and Chapter 6 returns to how they are built. First, though, we should ask how capable these systems may become.

!fig 2.5.9 Shamir's divided key | Each point is one person's share, and the secret is where the curve meets the axis. With enough shares there is only one curve. With one too few there is one for every possible secret, and the group knows as little as it did before.

# References
- Zwetsloot, R. and Dafoe, A. (2019). Thinking about risks from AI: accidents, misuse and structure. *Lawfare*.
- Hendrycks, D., Mazeika, M. and Woodside, T. (2023). [An overview of catastrophic AI risks](https://arxiv.org/abs/2306.12001).
- Weidinger, L. and others (2021). [Ethical and social risks of harm from language models](https://arxiv.org/abs/2112.04359).
- Richardson, L. F. (1960). *Arms and Insecurity*.
- Scheffer, M. and others (2009). Early-warning signals for critical transitions. *Nature* 461.
- Vaughan, D. (1996). *The Challenger Launch Decision*. Perrow, C. (1984). *Normal Accidents*.
- Feynman, R. (1986). Appendix F, Personal observations on the reliability of the Shuttle. *Report of the Presidential Commission on the Space Shuttle Challenger Accident*.
- Leveson, N. and Turner, C. (1993). An investigation of the Therac-25 accidents. *IEEE Computer* 26(7).
- Oreskes, N. and Conway, E. (2010). *Merchants of Doubt*.
- Allen, R. C. (2009). Engels' pause: technical change, capital accumulation, and inequality in the British industrial revolution. *Explorations in Economic History* 46(4).
- Yanagizawa-Drott, D. (2014). Propaganda and conflict: evidence from the Rwandan genocide. *Quarterly Journal of Economics* 129(4).
- Geist, E. and Lohn, A. (2018). [How might artificial intelligence affect the risk of nuclear war?](https://www.rand.org/pubs/perspectives/PE296.html) RAND.
- National Audit Office (2018). *Investigation: WannaCry cyber attack and the NHS*.
- Mouton, C., Lucas, C. and Guest, E. (2024). [The operational risks of AI in large-scale biological attacks](https://www.rand.org/pubs/research_reports/RRA2977-2.html). RAND.
- Götting, J. and others (2025). [Virology Capabilities Test](https://arxiv.org/abs/2504.16137).
- Sandbrink, J. (2023). [Artificial intelligence and biological misuse](https://arxiv.org/abs/2306.13952).
- Garfinkel, B. and Dafoe, A. (2019). How does the offense-defense balance scale? *Journal of Strategic Studies* 42(6).
- Bostrom, N. (2011). Information hazards: a typology of potential harms from knowledge. *Review of Contemporary Philosophy* 10.
- Chesney, R. and Citron, D. (2019). Deep fakes: a looming challenge for privacy, democracy, and national security. *California Law Review* 107.
- Royal Commission into the Robodebt Scheme (2023). [Report](https://robodebt.royalcommission.gov.au/publications/report), and the [government response](https://www.pmc.gov.au/resources/government-response-royal-commission-robodebt-scheme).
- Bainbridge, L. (1983). Ironies of automation. *Automatica* 19(6).
- Budzyń, K. and others (2025). Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy. *Lancet Gastroenterology and Hepatology*.
- Arthur, W. B. (1989). Competing technologies, increasing returns, and lock-in by historical events. *Economic Journal* 99.
- Hirschman, A. O. (1945). *National Power and the Structure of Foreign Trade*. Farrell, H. and Newman, A. (2019). Weaponized interdependence. *International Security* 44(1).
- Davidson, T., Finnveden, L. and Hadshar, R. (2025). [AI-enabled coups](https://www.forethought.org/research/ai-enabled-coups-how-a-small-group-could-use-ai-to-seize-power). Forethought.
- Hubinger, E. and others (2024). [Sleeper agents: training deceptive LLMs that persist through safety training](https://arxiv.org/abs/2401.05566).
- Shamir, A. (1979). How to share a secret. *Communications of the ACM* 22(11).

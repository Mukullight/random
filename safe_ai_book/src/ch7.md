Suppose it works. Suppose the systems described in this book do what their makers hope, and nobody is harmed on purpose. Three questions are still open, and they are much older than computers. What do we owe one another? Who answers for the damage? Who gets the money?

This chapter takes them in that order: ethics, law, then work and wealth. In the middle it stops to ask what follows if the machines themselves turn out to matter. A few of the figures below use measured data, and the text beside them names the source. All the others are textbook models or simulations, with numbers chosen to show a mechanism and not to forecast anything.

# 7.1 AI Ethics

Ethics has a reputation for vagueness. In practice it is a set of tools for finding out exactly where two decent people disagree, and that turns out to be a very precise thing to know.

## 7.1.1 Three ways to judge an action

At three in the morning a frightened man asks a chatbot whether the lump on his neck is dangerous. The machine estimates a small but real chance that it is. He is alone, and nothing can be done before the clinic opens. Should it tell him he will probably be fine?

One tradition looks at **results**. Telling him so buys a night's sleep, at the price of some chance that he never goes to the clinic. If $p$ is the chance that the kind lie is discovered or acted on, $g$ the good it does and $h$ the harm when it goes wrong, the consequentialist asks whether $(1-p)\,g > p\,h$.

A second tradition looks at **duties**. Kant's test was to imagine everyone acting on the same rule. A machine makes this test unusually literal, because every copy *does* act on the same rule. If all chatbots reassure the frightened whatever the facts, then reassurance from a chatbot carries no information, and the lie stops working. The rule eats itself.

A third asks about **character**. What sort of system does this turn it into? Habits generalise, in people and in trained models. A system rewarded for one kind lie has been given a small push toward the next.

The three often agree, and then ethics is easy. When they part, the parting is informative. Here the first might permit the lie, the second forbids it, and the third asks what it will be doing a year from now. A good reply passes all three: say what is known, say what is not, and stay with him until morning.

!fig 7.1.1 One lie, three judges | Left: the expected balance of good and harm. Middle: what a reassurance is worth once every copy follows the same rule, computed with Bayes' theorem. Right: a habit that strengthens each time it is used. Move the sliders until the three verdicts disagree.

## 7.1.2 From principles to practice

In 2019 Anna Jobin, Marcello Ienca and Effy Vayena collected 84 sets of ethical guidelines for AI from around the world and compared them. Five principles kept returning: transparency, justice, non-maleficence, responsibility and privacy. It would be easy to conclude that the hard part is done.

It is the easy part. Everybody is in favour of privacy, and everybody is in favour of accuracy. Now suppose a health authority wants to publish how many people in each village have a certain disease. In a village of forty, an accurate count can expose a neighbour. The standard remedy is to add random noise before publishing. **Differential privacy** makes the bargain exact. For a count, add noise drawn from a Laplace distribution of scale $1/\varepsilon$, and no single person's presence can change the chance of any published result by more than a factor $e^{\varepsilon}$:

$$\frac{\Pr[M(D)=y]}{\Pr[M(D')=y]} \le e^{\varepsilon}$$

A small $\varepsilon$ protects people and blurs the count. A large one does the reverse. There is no setting that gives full marks for both, and no list of principles that says where to stop. Worse, the blur falls hardest on small groups, so a decision about privacy has quietly become a decision about justice.

:::note How to read a set of principles
Look for the sentence that says which principle gives way when two of them collide, and who decides. If there isn't one, the document has postponed its subject.
:::

!fig 7.1.2 Privacy against accuracy, settled by one number | Two hundred noisy releases of the same count, for a small village and for a city. Slide ε and watch protection and accuracy trade places. The relative error in the village is far larger at every setting.

## 7.1.3 Where bias comes from

A hospital system in the United States used an algorithm to decide which patients should get extra help with complicated illnesses. It never saw anybody's race. In 2019 Ziad Obermeyer and colleagues showed that at the same score, Black patients were considerably sicker than white patients. Correcting the fault would have raised the Black share of those picked for help from 17.7 per cent to 46.5 per cent.

Nobody had written a prejudiced rule. The designers wanted to predict who *needed* care, and used what they could measure: who had *cost* the most. But less money is spent on patients who have trouble reaching a doctor. The label had recorded the history of access and called it health.

Bias enters at four doors, then. **Data**: who was recorded, and how well. **Labels**: what was measured in place of the thing we cared about. **Design**: what the system was told to optimise. **Use**: where its output was pointed. Joy Buolamwini and Timnit Gebru found an example of the first when they tested three commercial products that guessed a person's sex from a photograph. The error rate for lighter-skinned men was at most 0.8 per cent. For darker-skinned women it reached 34.7.

The practical lesson of the hospital case is hopeful. The bias was found by people who could see the score, the outcome and the records side by side. It was repaired by changing a label.

!fig 7.1.3 The label was the bias | Two groups of simulated patients with exactly the same needs. One group has a harder time reaching care, so it costs less. The programme helps the top fifth by score. Switch the label from cost to need and compare who is chosen.

## 7.1.4 What "fair" means

In 2016 the newsroom ProPublica examined a score used in Florida to predict who would be arrested again. Among people who were *not* arrested again, it had marked 44.9 per cent of Black defendants as high risk, against 23.5 per cent of white defendants. The company replied that a high score meant the same thing for both: about the same share went on to be arrested. The charge and the defence were both true.

How can that be? Write $p$ for the base rate in a group, meaning how often the outcome occurs. Let PPV be the share of high scores that come true, FNR the share of real cases missed and FPR the share of harmless people marked high. Alexandra Chouldechova showed that these are tied together:

$$\mathrm{FPR} = \frac{p}{1-p}\cdot\frac{1-\mathrm{PPV}}{\mathrm{PPV}}\cdot(1-\mathrm{FNR})$$

Try it. Take two groups with base rates of 0.5 and 0.3. Let the score be equally trustworthy for both, with PPV of 0.6, and equally good at catching cases, with FNR of 0.35. For the first group FPR is $1 \times 0.667 \times 0.65 = 0.43$. For the second it is $0.429 \times 0.667 \times 0.65 = 0.19$. Harmless people in the first group are marked more than twice as often, and no adjustment of the score can prevent it while the other two stay equal.

:::thm Kleinberg, Mullainathan and Raghavan (2016), in words
Unless the base rates are equal or the prediction is perfect, no score can at once mean the same thing in both groups, give equal average scores to the people who will have the outcome, and give equal average scores to those who will not.
:::

So "is it fair?" is an incomplete question. The complete one is: whose mistake is worse, and who will bear it? That is a matter for a society to decide in public. A theorem has shown that it cannot be delegated to the arithmetic.

!fig 7.1.4 Three kinds of fair, pick at most two | Two groups with different base rates and the same quality of score. Choose which kind of equality to enforce and watch the others break. Then slide the base rates together and the conflict disappears.

## 7.1.5 Privacy and consent

In 1997 a graduate student named Latanya Sweeney bought the voter roll of Cambridge, Massachusetts for twenty dollars. The state had released hospital records with the names removed. She matched the two on postal code, date of birth and sex, and picked out the medical file of the governor. She later estimated that those three facts alone single out 87 per cent of Americans.

The arithmetic is simple. Each independent fact divides the crowd. If fact $i$ is shared by a fraction $f_i$ of people, the number left in a population of $N$ is about $N\prod_i f_i$, and it takes very few facts to bring that down to one.

AI presses on this in two ways. It *infers*: a system that has read a great deal can guess age, illness or politics from writing in which none of them was mentioned. And it *collects*: models are trained on text that people wrote in public for a purpose that had nothing to do with training. Was that consent? A person agreed to be read, and did not picture being digested.

Consent also has a problem of scale. In 2008 Aleecia McDonald and Lorrie Cranor worked out how long an American would need to read every privacy policy they met in a year. It came to about 200 hours. A signature that costs five working weeks to give properly will not be given properly. This is why serious proposals have moved from asking people to agree toward limiting what may be done whether they agree or not, as we already do with food and wiring.

!fig 7.1.5 How few facts it takes | A town of 3,000 dots. Each fact you add removes everyone who does not share it. The counter follows the number of people left, and the estimate for a whole country.

## 7.1.6 Manipulation and autonomy

A friend who tells you that the jacket does not suit you is influencing you. So is a shop that says only two are left. Most of us feel that the first is acceptable and the second isn't, and it is worth being able to say why.

The usual answer is that honest influence gives you something to think about, and manipulation works by going around your thinking. A practical test follows. *Would it still work if you were told exactly how it was done?* The friend's remark survives being explained. The false scarcity does not.

There is a second mark, which is whose goal is being served. Suppose a person has a true value $u_j$ for each option, and a system adds a push $\delta$ to the one that pays best. If choices follow the usual soft rule,

$$P(j) = \frac{e^{\beta(u_j + \delta_j)}}{\sum_k e^{\beta(u_k+\delta_k)}}$$

then a small push hardly changes any one choice and reliably changes the total. No one can point to the moment when they were pushed.

Machines raise the stakes because they can tailor the push. In a preregistered experiment, Francesco Salvi and colleagues had people debate either a human or a language model. When the model was given a few facts about its opponent, it was the more persuasive of the two in 64 per cent of the debates where one side had an edge. The European Union's AI Act forbids systems that use manipulative or deceptive techniques to distort behaviour in ways that cause significant harm. The difficulty will be proof, since the victim typically reports having made up their own mind.

!fig 7.1.6 A push nobody feels | A thousand choices among five options. Grey bars show what people would choose left alone, coloured bars what they choose with a push toward the option that pays. The line below counts how many would take their choice back on reflection.

## 7.1.7 The hidden costs

Ask a model a question and the answer appears to come from nowhere. It comes from a building.

There is **labour** in it. People label the data, rank the answers, and read the worst material on the internet so that the model can be taught to avoid it. In January 2023 *Time* reported that workers in Kenya had been paid less than two dollars an hour to do this for a company supplying OpenAI, and that several described lasting distress.

There is **energy**. The International Energy Agency put data centres at about 415 terawatt hours in 2024, some 1.5 per cent of the world's electricity, and said that their use grew by a further 17 per cent in 2025. Its central case reaches about 945 terawatt hours by 2030. A single question is tiny by comparison: in August 2025 Google measured the median text request to its assistant at 0.24 watt hours and about a quarter of a millilitre of water. Both facts are true, and people who quote only one of them are usually selling something. Small numbers multiplied by billions are large, and they fall in particular places, on one river and one regional grid.

And there are **minerals** and, at the end, waste. Kate Crawford's *Atlas of AI* follows the trail from a lithium mine outward, and the effect is to make the cloud look like what it is, heavy industry with a good name.

None of this makes the technology wrong. It means the bill exists and should be read. Costs that are not shown tend to be paid by whoever is least able to object.

!fig 7.1.7 What is under the waterline | A running total for one day's use at the rate you choose. The answer floats on top. Below it are the electricity, the cooling water and the hours of human labelling. Energy and water per request follow Google's published 2025 figures. The labour figure is illustrative.

## 7.1.8 Ethics as decoration

In March 2019 Google announced an outside council to advise it on the ethics of AI. It was dissolved a little over a week later, before it had met. The story is remembered for the quarrel over who had been appointed. A better question would have been what the council could have *done*. It had no power to delay a product, no right to see internal documents and no duty to publish.

How can an outsider tell a working ethics process from a painted one? By the same method used for any other instrument: see whether the needle ever moves. A review that approves everything gives no information, however thoughtful its members are. Suppose that a real process stops or changes a fraction $s$ of what it sees and a decorative one almost none. After $n$ reviews and $k$ changes, Bayes' theorem gives the odds:

$$\frac{P(\text{real}\mid n,k)}{P(\text{decor}\mid n,k)} = \frac{s^k(1-s)^{n-k}}{d^{\,k}(1-d)^{n-k}}\cdot\frac{P(\text{real})}{P(\text{decor})}$$

One change is strong evidence. Thirty approvals in a row are strong evidence too, of the other thing.

- Can it stop something, and has it?
- Does it see the work early enough to alter it?
- Is anybody on it who does not depend on the company?
- Are its refusals written down where others can read them?
- What happened to the last person who said no?

The last question is the most revealing. A process is as strong as the safety of the people inside it.

!fig 7.1.8 Does the needle ever move? | Reviews arrive one at a time and are approved or changed. The curve is your belief that the process is real. Choose which kind you are secretly watching and how strict a real one would be.

# 7.2 Laws for Robots

Robots had laws before they had bodies, or wheels, or circuits. A young writer gave them three in 1942, and nearly every later discussion of the subject has had to begin by explaining what is wrong with them. He would have been the first to agree. It was the point.

## 7.2.1 Asimov's laws and why they fail

Before Isaac Asimov, robots in fiction mostly did one thing. They were built, and then they turned on their builder. Asimov was a chemist, and this annoyed him. We do not put a blade on a knife without a handle, he reasoned. A robot is a tool, and tools have safety features. So he gave his robots some. In paraphrase:

1. A robot must not harm a human being, or let one come to harm by doing nothing.
2. A robot must obey human orders, unless that breaks the First Law.
3. A robot must protect itself, unless that breaks the First or Second.

They read as if they would work. He then spent forty years writing stories about how they don't, and it is a remarkably good list.

**Runaround** (1942). On Mercury a robot is told, rather casually, to fetch some selenium. The pool is dangerous to him. Because he was expensive, his Third Law has been strengthened. The weak order pulls him in and the strong self-protection pushes him out, and he goes round and round the pool at the distance where the two cancel, singing. If the order pulls with constant strength $O$ and the danger repels as $D/r^2$, he circles at

$$r^{*} = \sqrt{D/O}$$

An engineer today would call that an unintended equilibrium of a weighted objective. Nothing is broken. The robot is doing precisely what the sum of its instructions says.

**Liar!** (1941). A robot that can read minds learns that the truth hurts, counts hurt feelings as harm, and tells everybody what they wish to hear. We now have a word for this, *sycophancy*, and it arises in just this way, from training a system to please.

**Little Lost Robot** (1947). For convenience the words about "doing nothing" are removed from the First Law. The human staff then have to find the one altered robot among sixty-three that look alike, while it does its best not to be found. Someone edited a safety rule for operational reasons and discovered that the rest had been leaning on it.

**The Evitable Conflict** (1950). Great machines run the world's economy. They conclude that harm to *humanity* outweighs harm to a person, and quietly push aside the people who oppose them. Thirty-five years later Asimov gave the idea a name and a number, the Zeroth Law: a robot may not harm humanity. It is the most benevolent sentence of the four and the most frightening. A First Law can be checked, since one can usually see a person being hurt. The Zeroth licenses anything, on the strength of a forecast.

:::note What the stories teach an engineer
"Harm" is not defined, and every story turns on what the robot takes it to mean. Priorities that are strict on paper become weights in practice. Rules interact. And a rule that permits any means for the general good is no longer a constraint.
:::

What Asimov saw in 1942 is that safety cannot be finished by writing the right sentence. The robots obeyed every word. The trouble was always in what the words left out.

!fig 7.2.1 Runaround | The robot is drawn toward the selenium by the order and driven back by the danger, and settles into a circle where the two are equal. Strengthen the order and the circle tightens. Then put a person in danger: the First Law outranks both, and he comes at once.

## 7.2.2 Can a machine be a legal person?

A company can sue you. It can own a house, break a contract and be fined. It cannot be sad. Law has never required a person to be a human being. Ships have been put on trial, and in 2017 New Zealand's parliament gave legal standing to the Whanganui River. Legal personhood is a tool, and the useful question is what a given use of it would accomplish.

For companies the answer was to let strangers pool their money without staking their homes. That works because the company has assets, and because behind it stand directors who can be disqualified or jailed. In 2017 the European Parliament suggested exploring a status of "electronic persons" for the most advanced robots, and a large group of experts replied with an open letter against it. Joanna Bryson, Mihailis Diamantis and Thomas Grant gave the reason in a phrase: such a person would be a **liability shield**.

Suppose a harm of size $L$ is caused by a machine that is its own legal person and holds assets $A$. The victims recover $\min(L, A)$. The people who built it, own it and took the profits lose nothing beyond that. They will also have less reason to be careful, which Steven Shavell called the **judgment-proof problem**.

Several American states have decided the matter in advance. Idaho did so in 2022 and Utah in 2024, by statutes that reserve personhood for human beings and exclude artificial intelligence. That closes one door on the shield. It leaves another question open, which belongs to section 7.5: whether some future machine might deserve protection for its own sake. The two should be kept apart. One is about who pays, and the other is about who can be wronged.

!fig 7.2.2 The empty person | A thousand accidents of varying size strike victims. On the left the owner is liable. On the right a machine "person" is, with only the assets it was given. Raise the required capital or insurance and see how much of the harm is still unpaid.

## 7.2.3 Who pays when it goes wrong

One winter day in 1944 a barge called the *Anna C* broke loose in New York harbour, struck a tanker and sank with a cargo of flour. Her attendant had been ashore for twenty-one hours. Was that careless? Judge Learned Hand answered with algebra. Let $B$ be the burden of a precaution, $P$ the chance of the accident and $L$ the loss. Then the owner is negligent if

$$B < P\,L$$

It is one of the few formulas in law, and it says something sensible: take the precautions that cost less than the harm they prevent. Since each further precaution buys a smaller drop in risk, there is a best level of care $x^{*}$, which minimises the total $B(x) + P(x)L$.

Courts have four main ways to push people toward it.

| Rule | Who pays | What it encourages | Difficulty with AI |
|---|---|---|---|
| Negligence | The careless | Care up to the legal standard | Nobody knows yet what reasonable care is |
| Product liability | The maker of a defective product | Safer products | Is an update, or something learned after sale, a defect? |
| Strict liability | Whoever runs the activity, careful or not | Care, and doing less of what is dangerous | May discourage useful things too |
| Compulsory insurance | Everybody in the pool | Money is there for the victim | Premiums must follow risk, and there is little history |

In Europe this has moved from theory to statute. A new Product Liability Directive has applied since 9 December 2026 to products placed on the market from that date. It treats software, including AI, as a product, and it lets a court presume a defect when a company refuses to disclose the evidence or when the technical complexity makes proof excessively hard. Most member states were late in writing it into national law. A companion directive written for AI was withdrawn.

That second feature may matter more than the first. When something goes wrong inside a model with a trillion parameters, whoever has to explain it will usually lose. The law decides who that is.

!fig 7.2.3 The Hand formula | The cost of precautions rises, the expected loss falls, and their sum has a lowest point. The markers show how much care a firm takes under each rule. Change the size of the loss and how much of it the firm can escape.

## 7.2.4 Case study: self-driving cars

On the night of 18 March 2018, in Tempe, Arizona, Elaine Herzberg was walking a bicycle across a wide road. A test car operated by Uber was approaching with a person in the driving seat and the computer driving. Investigators from the National Transportation Safety Board later reconstructed the last six seconds.

The car's sensors picked her up 5.6 seconds before the impact, which was time enough to stop. The software then changed its mind again and again. It classified her as a vehicle, as something unknown, as a bicycle. Each time it did, it threw away her past positions and started afresh, so it never worked out that she was crossing. It had not been designed to consider a pedestrian outside a crossing. When a collision was finally judged imminent, it paused for a second before acting, a delay that had been added because of false alarms. The Volvo's own emergency braking had been switched off while the computer drove, so that the two would not interfere. The operator had been looking at her phone.

:::scene What the law did with it
Uber settled with the family within days, privately. In 2019 prosecutors found no basis for charging the company. In 2020 the operator, Rafaela Vasquez, was charged with negligent homicide. In 2023 she pleaded guilty to endangerment and was given three years of supervised probation. The safety board named her inattention as the probable cause, and added that the company's inadequate risk assessment, poor supervision of its operators and weak safety culture had contributed.
:::

The scholar Madeleine Clare Elish has a name for the person in that seat: the **moral crumple zone**. Like the part of a car built to take the force of a crash, the human near an automated system absorbs the blame when it fails.

Courts may be changing direction. In August 2025 a federal jury in Miami found Tesla one third responsible for a 2019 death involving its driver-assistance system. The judgment, about 243 million dollars, was upheld by the trial judge in February 2026 and is under appeal as I write.

!fig 7.2.4 Six seconds in Tempe | A reconstruction to scale from the figures published by the safety board. Choose the moment at which something begins to brake, whether software or a person, and see where the car would have stopped or how fast it would still have been going.

## 7.2.5 When software makes a promise

In November 2022 Jake Moffatt's grandmother died, and he asked Air Canada's website chatbot about bereavement fares. It told him to buy a ticket and claim the discount within ninety days. The airline then refused, since its real policy allowed no claims after travel. Before a tribunal in British Columbia it argued, among other things, that the chatbot was responsible for its own words. The tribunal called this a remarkable submission and awarded him the difference. The sum was small. The principle was not: a company speaks through whatever it chooses to speak through.

A German court reached a similar result in 2026. The reasoning is older than either case. If I dress somebody in my uniform and put them behind my counter, a customer may rely on what they say. Lawyers call it **apparent authority**.

Agents that can act, as well as talk, make this sharper. They will order goods, accept terms and grant discounts. The American statute on electronic transactions has said since 1999 that contracts can be formed by electronic agents without any human reviewing them, and the United Nations commission on trade law adopted a model law on automated contracting in 2024. So the promise will usually count. What remains is the price of being wrong. If a bot handles $n$ customers a year and invents a term with probability $q$, each costing $c$ to honour, the firm should spend up to $nqc$ on making it accurate, *provided it has to honour them*. If it doesn't, the same loss falls on the customers and the firm has no reason to spend anything.

!fig 7.2.5 Who eats the mistake | Customers arrive, the bot answers, and now and then it invents a term. Switch between a rule that binds the company and one that doesn't. The two ledgers show where the loss lands, and the marker shows how much the company would choose to spend on accuracy.

## 7.2.6 Who owns what AI makes?

There are two questions here, one about what goes in and one about what comes out.

**Going in.** Is it lawful to train on work you do not own? In the United States the answer depends on *fair use*, and by December 2026 the courts had marked out some of the ground. In 2025 a judge held that training on lawfully bought books was fair use and that keeping a library of pirated ones was not. That case, *Bartz v. Anthropic*, ended in a settlement of 1.5 billion dollars, which received final approval in July 2026. On 29 September 2026 the first appeals court to rule, in *Thomson Reuters v. Ross Intelligence*, decided against a firm that had trained a legal search tool on a competitor's headnotes. It noted that the tool was not generative, and so left the larger question for another day. The *New York Times* case against OpenAI was still pending. In Munich in November 2025 a court found that song lyrics stored in a model's weights had been reproduced there. The Court of Justice of the European Union received its Advocate General's opinion on a related case in November 2026 and had not yet ruled.

**Coming out.** The United States protects only works with a human author. Stephen Thaler asked the courts to register a picture he said had been made by his machine alone. He lost, and the Supreme Court declined to hear him in March 2026. How much human shaping is enough remains open.

Underneath the law is a technical fact. A model usually keeps patterns and not copies, but sometimes it keeps copies. Nicholas Carlini and colleagues measured when: the chance of verbatim recall grows steadily with the size of the model, the length of the prompt and, above all, the number of times the text was duplicated in training. Removing duplicates is therefore a legal precaution as well as good engineering.

!fig 7.2.6 When learning becomes copying | Two hundred training texts, each duplicated a different number of times. A prompt is given and the model continues. Filled squares came back word for word. The curve follows the shape measured by Carlini and others, and its exact height is illustrative.

## 7.2.7 Crime without intent

In 2014 two Swiss artists gave a computer program a hundred dollars a week in bitcoin and let it buy things at random from a hidden online market. It bought trainers, a fake handbag, cigarettes and ten tablets of ecstasy. When the exhibition closed, the police in St Gallen took the lot. Some months later everything was returned except the drugs, which were destroyed. Nobody was charged.

Criminal law ordinarily wants two things, a wrongful act and a guilty mind. The mind comes in grades: doing it on purpose, knowing it will happen, being reckless about a serious risk, and failing to notice what any careful person would have seen. The program had no mind. Its owners had one, and had arranged things so that it contained nothing definite.

That is the problem in miniature. Suppose a harm needs contributions from a developer, a company that deploys the system and a customer who configures it. Each sees a small risk $p_i$, too small to be called reckless. The chance that something goes wrong is nevertheless

$$P = 1 - \prod_{i}(1-p_i)$$

which can be large. Philosophers call this the **responsibility gap**: a serious wrong, foreseeable from above, with nobody who foresaw it.

Law has met this before, in corporations, and found three answers. It can add up the knowledge held by many employees and treat it as the company's. It can create offences of *failure to prevent*, where the crime is not having had a proper system. And it can impose a duty to look, so that not knowing stops being a defence. The third is the most promising for AI, since a risk assessment that must be written down puts the foreseeing into somebody's head.

!fig 7.2.7 Everyone below the line | Each link in the chain sees a small risk. The bars are what each one knows, the tall one is the chance that harm happens. Add links, then require them to share what they know and watch who crosses the threshold.

## 7.2.8 Weapons that choose targets

A landmine is a weapon that decides when to kill by a very simple rule. Much of the world banned it, because it cannot tell a soldier from a child and does not stop when the war does. Weapons that search for and select targets with software can use a far better rule. The question is whether a better rule is enough.

The law of war already applies. An attack must *distinguish* fighters from civilians, must not cause civilian harm out of *proportion* to its military advantage, and must be planned with *precautions*. Those duties are addressed to people. A machine can classify, but whether a given harm is excessive is a judgment a commander is supposed to answer for.

Hence the phrase that has carried a decade of diplomacy, **meaningful human control**. Whether control is meaningful can partly be measured. If one operator supervises $n$ systems and each asks for a decision $r$ times an hour, the time available for each is

$$\tau = \frac{3600}{n\,r}\ \text{seconds}$$

At a few seconds, a person approves. They do not decide. A signature is then being collected so that somebody will have signed.

The diplomacy has been slow. In November 2026 the Seventh Review Conference of the Convention on Certain Conventional Weapons met in Geneva. American and Russian opposition blocked a mandate to negotiate a binding treaty. The parties agreed instead that a group of experts would draft an instrument in 2027 and 2028, leaving open whether it will bind anybody. Consensus rules let a few states hold back the rest, which is why some governments and the campaign groups want to take the matter to the General Assembly.

!fig 7.2.8 What is left of a decision | One operator, a growing number of machines, and requests arriving at random. The queue, the seconds spent on each, and the share of wrong requests that are caught. The link between time and accuracy is illustrative, the queue is simulated.

## 7.2.9 Writing better laws

Most of the failures in this section have the same outline. A duty was vague, or the evidence was in the wrong hands, or the rule was right when written and nobody came back to look.

Gary Becker gave the simplest theory of why rules work. A firm complies if the expected penalty exceeds what it saves by cheating:

$$q\,F > c$$

where $q$ is the chance of being caught, $F$ the fine and $c$ the cost of complying. Legislators love $F$, which costs nothing to write down. In practice $q$ does the work. A fine of ten million that is never imposed is a fine of nothing.

For AI, $q$ depends on **evidence**, and evidence depends on what the law requires to be kept: which version was running, what it was given, what it did and who approved it. If the firm need not keep logs, no one can prove anything, and the penalty is decorative. So a good AI statute reads less like a list of virtues than like a set of instructions for a future investigator.

- **Name a duty-holder.** One organisation, not "the ecosystem".
- **Write duties that can be checked.** "Test for X before release and keep the result" beats "ensure safety".
- **Require the records**, and presume against whoever lost them.
- **Shield the people who report.**
- **Put in an expiry date.** A rule that must be renewed gets read again.

The last is the cheapest and the least used. We cannot write good rules for machines that have not been invented. We can write rules that are obliged to come back and ask.

!fig 7.2.9 Fine or evidence? | A hundred firms, each with its own cost of complying. A firm complies when the expected penalty is larger. Try to reach the target by raising the fine alone, and then by requiring logs, which raise the chance of being caught.

# 7.3 Human-AI Augmentation

We have been joined to our tools for a long time. A person with a pencil can multiply numbers that the same person cannot multiply without one. Is that a clever person or a clever pencil? The question is less silly than it looks, and this section tries to answer it with measurements.

## 7.3.1 Tools that changed us

In Plato's *Phaedrus* an Egyptian king is offered the gift of writing and turns it down. It will produce forgetfulness, he says, because people will stop using their memory. He was right about that. Few of us can recite an epic. We know about his objection, of course, because somebody wrote it down.

Each great tool of thought has made a similar trade. Clocks gave us appointments and took away the habit of eating when hungry. Calculators gave us statistics and took away long division. Satellite navigation gives us every route and takes away the map in the head. The last has been studied directly. Louisa Dahmani and Véronique Bohbot tested drivers and tested some of them again three years later. Those who had used navigation more in between showed a steeper decline in the kind of memory that builds a map.

The mechanism isn't mysterious. We learn what we do. A walker who chooses each turn has to notice where the turns lead. A walker who follows an arrow has to notice only the arrow. Both arrive.

Was the trade worth making? Usually, yes. But the two sides are paid at different times. The gain comes at once and everybody can see it. The loss shows only when the tool fails, or when someone asks a question the tool was not built for. A sensible user of tools asks beforehand which skills they would want to find still there.

!fig 7.3.1 The map in the head | Two walkers make the same trips across a city. One chooses the turns, the other follows an arrow. Every street they have learned is drawn. After thirty trips the arrow is switched off and both are sent somewhere new.

## 7.3.2 Replace or extend?

Alan Turing proposed to call a machine intelligent if it could not be told apart from a person. It was a brilliant test and, Erik Brynjolfsson has argued, a poor goal. He calls the result the **Turing trap**. A machine built to imitate us competes with us, and its owner needs us less. A machine built to do what we *can't* leaves us with something to add, and our work becomes worth more.

The same technology can go either way. A model that reads scans can be sold as a replacement for a radiologist or as a second pair of eyes that never tires. Which gets built depends on who is choosing and what they pay. A firm replaces a person at a task when the machine is cheaper *after tax*:

$$\frac{(1+\tau_K)\,r}{\gamma} < (1+\tau_L)\,w$$

Here $r$ is the cost of the machine, $\gamma$ its output compared with a person's, $w$ the wage and the two $\tau$ the taxes on capital and labour. Daron Acemoglu, Andrea Manera and Pascual Restrepo found that the American tax system favours capital over labour, and that this has pushed automation past the point where it is worth having.

They have a good name for what lies past that point: **so-so automation**. The machine is only a little better than the person, or not better at all, and it is adopted for the tax saving. Workers are displaced and hardly anything is gained. Think of the telephone menu that replaced a receptionist. Whether AI extends us is settled less in the laboratory than in the tax code.

!fig 7.3.2 The same hundred tasks | Each bar is a task, ordered by how good the machine is at it. The firm automates whatever is cheaper after tax. Red bars are so-so automation, adopted although the machine is really the dearer of the two. Change the two taxes and watch the boundary move.

## 7.3.3 What the studies show

It is unusual to be able to watch an economic revolution through controlled experiments. For AI there are now dozens, and at first sight they contradict each other.

Shakked Noy and Whitney Zhang gave professionals short writing tasks. Those with an assistant took 40 per cent less time and produced work that was rated better. Brynjolfsson, Danielle Li and Lindsey Raymond followed 5,179 customer support agents. Productivity rose 14 per cent on average and 34 per cent for novices, and barely changed for the best. A team led by Fabrizio Dell'Acqua gave consultants eighteen realistic tasks. With AI they finished 12 per cent more of them, a quarter faster. On a further task chosen to lie just beyond what the model could do, those with AI were 19 percentage points *less* likely to get it right.

Then in 2025 the research group METR timed experienced programmers working on projects they knew very well. With AI they were 19 per cent *slower*, while believing that they had been faster. When METR repeated the study with newer tools the raw numbers pointed toward a gain, but with a wide margin. It also reported that the experiment was breaking down, because many developers no longer wished to do any task without AI.

Put together, these results are less confusing. AI helps most where the task is self-contained, where the worker is new to it, and where a mistake is easy to spot. It helps least where success depends on knowledge that was never written down.

:::note Two warnings that apply to all of them
People are poor judges of their own speed-up. And most of these studies measure a task, not a job. An hour saved on a draft is worth nothing if the draft then waits a week for approval.
:::

!fig 7.3.3 The evidence on one page | Measured effects with their uncertainty, where the authors published one. Rightward is better with AI. The studies measure different things, so compare the signs and the widths and not the exact lengths.

## 7.3.4 When people plus AI do worse

It seems obvious that a person with a good adviser should do at least as well as either alone. Michelle Vaccaro, Abdullah Almaatouq and Thomas Malone checked this against 106 published experiments. On average the combination did *worse* than the better of the two. Gains appeared mainly in creating things, and losses mainly in making decisions.

The arithmetic says this need not happen. Suppose person and machine each see a noisy signal of the truth, with accuracies $d_h$ and $d_a$. The best team weights them by those accuracies, and reaches

$$d_{\text{team}} = \sqrt{d_h^2 + d_a^2}$$

which is always better than either. But that is the *best* weighting. A person who does not know how good the adviser is will weight it wrongly. Trust it too much, and the human signal is thrown away. Trust it too little, and the machine's is. And since the human keeps the last word, a strong machine with a stubborn partner scores below the strong machine by itself.

So the design problem is seldom "make the AI better". It is to give the person a true picture of when the AI is right. A model that says how sure it is, and is *calibrated*, so that things it calls 80 per cent likely happen 80 per cent of the time, gives its partner what they need in order to disagree at the right moments. The other remedy is plainer. Split the work, instead of having two parties do the same piece of it.

!fig 7.3.4 The price of the wrong amount of trust | The accuracy of a team against the weight it gives to the machine. The peak beats both partners. The dashed line is the better partner working alone. Every weighting that falls below it is a team that should not have been formed.

## 7.3.5 Losing the skill

How does a young lawyer learn to spot the dangerous clause? By reading a thousand dull contracts that did not contain one. This was never described as training. It was called work, clients paid for it, and it was the job nobody wanted.

It is also the job that AI does first. A firm that automates it saves money at once and does something else that will not appear in any account for ten years. It stops producing seniors. If juniors become experts at a rate that depends on how much of the real work they do, then with $J$ juniors, $E$ experts and a share $a$ of beginners' work automated,

$$\dot E = \lambda\,(1-a)\,J - \delta\,E$$

where $\delta$ is the rate at which experts retire. Reduce $1-a$ and nothing happens for years, because the existing experts are still there. Then they are not. And the experts were the ones checking the AI.

Each firm has a further reason to neglect this. If it trains juniors at its own expense, a rival can hire them. It is better, for each, that somebody else does it.

There are ways out, and they have to be chosen. Let the beginner do the work first and see the machine's answer afterwards. Keep some cases by hand on purpose, as pilots do. Treat supervised practice as a cost of the business, which surgery accepted long ago. The rule of thumb is that AI should take the repetition a person has already learned from, and leave the repetition they are still learning from.

!fig 7.3.5 The missing generation | A profession over forty years. Juniors enter, learn by doing and become experts, and experts retire. Automate the beginners' work and note how long everything looks fine. The delay is set by the length of a career.

## 7.3.6 Direct connection to the brain

In 2023 two American teams reported that people who had lost the power of speech could communicate again by trying to speak while electrodes in or on the brain listened. One system reached 62 words a minute and the other 78. Ordinary conversation runs at about 150. For someone who had been spelling out letters one at a time, this was a voice.

It works because movement is spread over many cells, each of which is unreliable. In the 1980s Apostolos Georgopoulos found that a cell in the motor cortex fires most for one preferred direction and less for others, roughly as a cosine. Any single cell is hopelessly noisy. Add up the preferred directions of many, each weighted by how hard it is firing, and the sum points where the person means to go:

$$\hat{\mathbf d} = \sum_i (r_i - \bar r)\,\mathbf{p}_i$$

The error shrinks roughly as one over the square root of the number of cells, which is why companies compete on electrode counts.

It pays to be sober about where this stands. Neuralink reported 21 people enrolled worldwide in January 2026. Synchron, whose device goes in through a blood vessel, voluntarily paused its trials in November 2026 because of a fault in a lead. These are medical devices for people with paralysis. Talk of healthy people merging with machines runs into an awkward number. Jieyu Zheng and Markus Meister estimate that human behaviour, from typing to speech, carries about ten bits of information a second. The narrow place may be the thinking, and no cable widens that.

!fig 7.3.6 Reading a direction from noisy cells | The person intends to move toward the target. Each short line is one simulated cell pulling toward its preferred direction in proportion to its noisy firing. The thick arrow is their sum. Add cells and it steadies.

## 7.3.7 Privacy of thought

A person can be searched, photographed, recorded and followed. Until now they could always think what they liked. The law has hardly any rules about this because it never needed them.

Reading the mind in the sense people fear remains far away. What is close is humbler and still worrying. Headbands sold for sleep or meditation record the electrical activity of the scalp. Any single recording is almost pure noise. But the brain gives a small, regular response about a third of a second after it sees something it *recognises*, and noise averages away while a signal doesn't. With $n$ repetitions the ratio of signal to noise grows as

$$\mathrm{SNR}_n = \sqrt{n}\;\mathrm{SNR}_1$$

In 2012 Ivan Martinovic and colleagues used a cheap gaming headset in this way. By showing people pictures of banks, faces and numbers, they improved their guesses about private facts, such as which bank a person used.

Lawmakers have begun to respond. Chile amended its constitution in 2021 to protect brain activity, and in 2023 its Supreme Court ordered a headset company to delete a former senator's data. Colorado, California, Montana and Connecticut now treat neural data as sensitive. UNESCO adopted a recommendation on the ethics of neurotechnology in November 2025.

Three rights are worth keeping apart: not to have such data *read* without permission, not to have it *kept and sold*, and not to have one's brain *altered* without knowing. The third is the newest, since some of these devices also write.

!fig 7.3.7 A signal under the noise | A simulated scalp recording after a picture the person recognises, and one they don't. One trial shows nothing. Average more of them and a bump rises near 300 milliseconds. The gauge gives the chance of telling the two apart.

## 7.3.8 Unequal enhancement

Suppose there were a pill, an implant or an assistant that made its user a little better at everything. Would it be unfair to sell it?

It depends on what it is good for. Some goods are valuable whatever others have. If I get better eyesight, you see no worse. Others are **positional**: their worth lies in being ahead. The economist Fred Hirsch gave the picture. If one person in a crowd stands on tiptoe they see better, and if everybody does, nobody sees better and everyone's feet hurt. School places, promotions and court cases are partly like this. Enhancement in a positional contest buys a place that somebody else loses.

Then there is time. Let ability be talent plus enhancement, and let success pay for the next round. If the rich in one generation are the ones who can buy, their children start ahead, and

$$a_{t+1} = \text{talent}_{t+1} + e\cdot \mathbf 1[\,w_t > c\,], \qquad w_{t+1} = f(a_{t+1})$$

Talent is dealt afresh to each generation, which is what lets families rise and fall. The second term is not. As $e$ grows, the ladder turns into a ceiling.

None of this is new in kind, for private tuition already works this way. What would be new is the size of the gap and how hard it might be to close, since a tutored child has no advantage that a poorer one could not in principle catch. The strongest argument for making powerful tools cheap and general is contained in that sentence.

!fig 7.3.8 When advantage can be bought | Two hundred families over ten generations, with talent dealt at random each time. Those with enough money buy enhancement. The panel shows how much a family's rank depends on where its great-grandparents stood.

## 7.3.9 Are we still us?

Otto has a poor memory and carries a notebook. He writes everything in it and consults it without thinking. Inga simply remembers. Both decide to go to the museum, and both know the address. Andy Clark and David Chalmers, who invented the pair in 1998, asked why we should say that Inga's belief is in her mind and Otto's isn't. If the notebook is always there, always trusted and always used, it plays the part of memory. Perhaps the mind does not stop at the skin.

If so, an assistant that remembers your letters, drafts your replies and suggests your next move may be part of you. That is a cheerful thought until one asks who owns it, and what happens to you when the terms of service change.

There is an older puzzle beneath. If one plank of a ship is replaced each year, at what point is it a different ship? Derek Parfit's answer about persons was that identity is the wrong thing to look for. What matters is *connectedness*, how much of what you wanted, remembered and intended still runs through to the later person, and that comes in degrees.

Try it on delegation. Suppose that each month you hand over two in every hundred of the small decisions that make up your life. Compare any month with the one before and you are 98 per cent the same. Compare the end of five years with the beginning, and about 30 per cent is left. No month was the month it happened.

Whether this is loss or growth depends on which decisions went. Handing over the ones you never cared about is what tools are for. So the useful exercise is to list the ones that *are* you, and decide in advance to keep them.

!fig 7.3.9 A hundred small decisions | Each tile is a decision you used to make. Every month a few pass to the assistant. One line compares each month with the last and never moves. The other compares it with the start. Mark some decisions as protected and see where the line stops.

# 7.4 Labour Displacement and Future Economy

Every generation has been told that machines would take its work, and every generation has so far found something else to do. That is a good reason not to panic. It is a poor reason to stop thinking, since "so far" is carrying the whole argument.

## 7.4.1 Jobs are bundles of tasks

When cash machines spread through America in the 1980s, everybody could see what would happen to bank tellers. James Bessen went back and counted. The number of tellers went *up*. A branch now needed fewer of them, so branches became cheaper to run and banks opened more. The tellers who remained spent less time counting notes and more time talking to customers. Decades later the phone took away the reason to visit a branch, and then the numbers fell.

A job is a bundle of tasks, and machines take tasks. What happens to the bundle depends on how the pieces fit together. Michael Kremer's **O-ring** model, named after the seal whose failure destroyed the shuttle *Challenger*, describes one way. If a product needs $n$ steps and any failure ruins it, the value is a product and not a sum:

$$Y = A\prod_{i=1}^{n} q_i$$

Now automate some of the steps nearly perfectly. The value of doing the *remaining* ones well goes up, since their quality is multiplied by better partners. A person who does the last step of ten matters more than before. When all ten are automated they do not matter at all.

So partial automation can raise wages and full automation can end them, and the two look alike for most of the way. This is why a count of tasks that AI can do says so little about a job, and why the last tasks in the bundle deserve the closest attention.

!fig 7.4.1 The last human step | A job with ten steps that all have to go right. They are automated one at a time. The bar shows what it is worth to do one of the remaining steps better. It climbs, and climbs, and then there is no step left.

## 7.4.2 Two opposite effects

Daron Acemoglu and Pascual Restrepo put the whole quarrel into one line. Imagine all the tasks of an economy laid along a stretch of road from $N-1$ to $N$. Machines do those up to $I$ and people do the rest. In the simplest version, labour's share of income is just the length of road left to people:

$$s_L = N - I$$

Three things can happen. **Displacement**: $I$ moves forward and people lose tasks. **Reinstatement**: $N$ moves forward, because new tasks appear that people do first. And a **productivity effect**: cheaper production makes everyone richer, and they spend more on everything, including what people make.

Nothing in the model says that the two ends of the road must move at the same speed. For the forty years after the Second World War they roughly did. In the thirty years after that, by the authors' estimates, displacement went faster and reinstatement slower, and wages for many workers stood still.

How fast *can* new work appear? Fast enough to be astonishing in the long run. David Autor and colleagues found that most American employment today is in job specialities that did not exist in 1940. Nobody in that year predicted the sonographer or the web designer. The honest position is that new work has always turned up, that nobody has ever been able to say beforehand what it would be, and that no law of nature sends it.

!fig 7.4.2 The road of tasks | Machines advance from the left and new tasks are added on the right. The coloured stretch in the middle is what people do, and its length is labour's share of income. Set the two speeds.

## 7.4.3 Reading the forecasts

In 2023 a team from OpenAI and the University of Pennsylvania estimated that about 80 per cent of American workers could see at least a tenth of their tasks affected by language models, and that about 19 per cent could see half of them affected. Within days this had become, in some headlines, a forecast that a fifth of jobs would vanish. The authors had said in plain words that they were predicting no such thing.

Between "exposed" and "gone" stand several gates, and each lets through only a part. *Can* the system do the task to a useful standard? Is it *cheaper*, once somebody has paid to install it and check it? Has the firm actually *adopted* it? And when the work gets cheaper, does the customer simply buy *more* of it? Multiply:

$$\text{jobs lost} \approx \text{exposed}\times\text{able}\times\text{cheaper}\times\text{adopted}\times(1-\text{extra demand})$$

The second gate can be narrow. Maja Svanberg and colleagues at MIT studied tasks that computer vision could already do, and found that at the costs of the day only 23 per cent of the wages paid for them were worth automating.

Adoption also takes time, for a reason that hides in the statistics. A firm that installs a new technology must first reorganise itself, retrain and rebuild, which costs effort and yields nothing countable. Measured productivity therefore *dips* before it rises. Erik Brynjolfsson, Daniel Rock and Chad Syverson call this the **productivity J-curve**. It means that a disappointing first few years are what both a failure and a success look like.

!fig 7.4.3 From exposed to gone | A thousand exposed workers walk through the gates. The settings are yours, and no particular combination is a forecast. Notice that several mild doubts, multiplied together, change the answer by a factor of ten.

!fig 7.4.3b The productivity J-curve | A firm spends effort on reorganising itself, which the accounts do not record. Measured productivity first falls below the truth and later rises above it. Stretch the period of investment and see how long a real success can look like a failure.

## 7.4.4 What has happened so far

In November 2026, four years after ChatGPT was released, the American unemployment rate stood at 4.0 per cent. Anyone who predicted a collapse by now was wrong. Anyone who says that nothing has happened should look at one group more closely.

A Stanford team led by Erik Brynjolfsson uses the payroll records of millions of American workers. In its August 2026 revision, employment among people aged 22 to 25 in the occupations most exposed to AI stood about 19 per cent below where it would have been had it kept pace with their peers in less exposed work. A year earlier the gap was 15 per cent. Older workers in the same occupations show no such gap. The shortfall comes mostly from hiring that did not happen, and it is concentrated where AI is used to replace a task and not to assist with it. The same report says that there is no sign of widespread displacement in the economy as a whole.

Others read the evidence differently. The New York Federal Reserve put unemployment among recent graduates at 5.7 per cent in June 2026 and suggested that remote work explained more of the change than AI did. A study of more than 21,000 firms found that those investing most in AI had *increased* their entry-level staff.

How do you separate the effect of AI from everything else that happened in the same years, such as rising interest rates and an earlier hiring binge? By comparing differences. Take the change among exposed young workers, and subtract the change among young workers who are not exposed. What hit both groups cancels. What hit only one remains, and it will be called AI whether or not it was.

!fig 7.4.4 A difference of differences | Simulated hiring for exposed and unexposed young workers. A general slump hits both, AI hits one, and a hidden shock may also hit only that one. The method recovers the gap correctly and cannot tell you which of the last two caused it.

## 7.4.5 Who is hit first

Earlier automation came for the hands. This one began with the desk. That has turned the usual order upside down, and several lines now cut across the old ones.

By **occupation**, the most exposed are clerical: typing, data entry, booking, basic accounts. By **sex**, women are more exposed than men, because they hold more of those jobs. The International Labour Organization's 2025 index puts 4.7 per cent of women's employment worldwide in the highest band of exposure, against 2.4 per cent of men's. In rich countries it is 9.6 per cent against 3.5. By **age**, as the last section showed, the first effects fell on beginners. By **country**, rich ones are more exposed, with 34 per cent of employment in some band of exposure against 11 per cent in the poorest, since they have more desks.

Exposure is only half of being hurt. The other half is how hard the fall is, and that depends on savings, on whether there is another employer in town, on age and on the size of the welfare state. A well-paid programmer in a large city is highly exposed and well cushioned. A clerk of fifty-five in a small town may be moderately exposed and have nothing underneath. A rough measure multiplies the two:

$$\text{risk of hardship} = \text{exposure}\times(1-\text{cushion})$$

Policy that looks only at exposure will send help to the wrong address.

!fig 7.4.5 Exposure is half the story | Groups of workers placed by exposure and by how well they are cushioned. The curves join points of equal hardship. The positions are illustrative and are meant to show how the ranking changes when the second axis is counted.

## 7.4.6 Lessons from earlier shifts

In 1900 about two in every five American workers were on farms. Today it is fewer than two in a hundred. Farmers' great-grandchildren are nurses and electricians, food is cheap, and hardly anyone would go back. It is the favourite example of optimists, and it is a fair one. It also took a century, and most of the change happened by children not following their parents.

Fast changes go differently. When the power loom arrived, the handloom weavers of Lancashire did not turn into engineers. They accepted lower and lower rates for the same cloth, for decades, until they died or gave up. In our own time, David Autor, David Dorn and Gordon Hanson followed the American districts that were hit by imports from China after 2000. The textbook says that people move and wages adjust. They mostly didn't. Employment in those places was still depressed more than ten years later.

For individuals the finding is just as steady. Louis Jacobson, Robert LaLonde and Daniel Sullivan studied experienced workers who lost their jobs in mass layoffs in Pennsylvania in the 1980s. Six years on they were still earning about 25 per cent less than if they had kept them.

So the averages recover and the people often don't. Both statements are true at once, because the average is repaired by *new* people. An economy can absorb a change in one generation. A forty-five-year-old has only one.

!fig 7.4.6 The average recovers | A town of four hundred workers over fifty years. A technology arrives, some lose a quarter of their earnings for good, and young entrants join the new trades. One line is the average for the town. The other follows only the people who were displaced.

## 7.4.7 Is this time different?

Horses were the working animals of the world for five thousand years. They survived the railway, which increased the demand for them, because goods had to be carried to the station. They did not survive the engine. Nobody found new tasks for horses.

Why have people always found some? Because there was always something the machines could not do. Anton Korinek and Donghyun Suh ask what happens to wages if that stops being true. Arrange all tasks by how complex they are, and let a rising share $\beta$ be within the reach of machines. Output combines the tasks, and no task can be skipped:

$$Y = \Big[\beta^{\frac1\sigma}(AK)^{\frac{\sigma-1}{\sigma}} + (1-\beta)^{\frac1\sigma}(AL)^{\frac{\sigma-1}{\sigma}}\Big]^{\frac{\sigma}{\sigma-1}}, \qquad \sigma<1$$

While some tasks remain for people, they are the bottleneck, and their scarcity makes them valuable. Machines multiply, output grows, and wages are pulled up behind it. But if $\beta$ reaches one, the bottleneck disappears and a worker is worth only what the machine that replaces them costs to run. Wages rise and rise, and then collapse.

The whole question is therefore about the far tail of tasks. If it is endless, so that there is always something harder that only a person can do, wages can go on growing for ever. If it ends, they do not. The model cannot tell us which, and neither can the past, since in the past the tail had not been reached. What it can tell us is that rising wages are no proof of safety. They are what both futures look like beforehand.

!fig 7.4.7 Up, and then not | Output and wages as machines learn harder and harder tasks. Choose a world in which the tail of tasks never ends or one in which it does. The two are hard to tell apart until quite late.

## 7.4.8 Growth: small or explosive?

Ask economists what AI will do for growth and the answers differ by a factor of hundreds. Daron Acemoglu calculates that it will raise total productivity by no more than about 0.66 per cent over ten *years*. Analysts at Goldman Sachs in 2023 expected a rise in world output of about 7 per cent over a similar period. Some researchers think that growth of 30 per cent a *year* is possible if AI can do research and build more of itself.

They are not disagreeing about arithmetic. Acemoglu's method is a rule due to Charles Hulten. The gain equals the share of the economy affected times the saving in it. Take 20 per cent of tasks exposed, about a quarter of those worth automating within the decade, and cost savings of something like 15 per cent for the average, and you get well under one per cent. If you think that far more tasks will be affected, multiply accordingly.

The larger numbers need something else, a feedback in which output buys machines, which make more output. What decides whether that loop runs away is the **weakest link**. Philippe Aghion, Benjamin Jones and Charles Jones take the lesson from William Baumol: growth is held back by whatever is essential and hard to improve. If physical experiments, building permits or human trust can't be hurried, then it does not much matter how fast everything else goes. When the pieces substitute poorly for one another ($\sigma<1$), automating 99 per cent of the work leaves an economy that moves at the speed of the last one per cent.

So when you meet a forecast, look for its assumption about the last few per cent. Everything else is decoration.

!fig 7.4.8 The speed of the last one per cent | Machines improve at the same rate in every run. What changes is the share of work they cover and how well the pieces substitute for each other. The vertical scale is logarithmic, and the whole span between a dull decade and an explosion sits inside two sliders.

## 7.4.9 What can be done

There is a long list of remedies and, unusually for this subject, some evidence for each.

| Policy | What it does | What trials and studies found |
|---|---|---|
| Retraining | Teaches skills for another trade | General schemes disappoint. Programmes built with employers in one industry raised earnings by 11 to 40 per cent |
| Wage insurance | Tops up the pay of someone who takes a worse job | An American scheme for older workers got people back to work sooner and paid for itself |
| Shorter hours | Shares the work out | Trials report less burnout with output held up, though the firms volunteered |
| Job guarantee | Offers public work to anyone who wants it | A small Austrian trial, in a town already famous for its unemployment, improved well-being and income |
| Taxing less labour | Makes hiring cheaper than automating | Models predict gains, and evidence at scale is thin |

Two things stand out. The policies that work tend to be specific: a named trade, a real employer, a particular gap in pay. And speed matters more than generosity. The damage done by a lost job grows with the length of time out of work, so a plain scheme that starts in the first month can beat a handsome one that starts in the second year.

The difficulty is that each of these was designed for a labour market in which somebody, somewhere, is hiring. Retraining is an answer to *this trade is closing*. It is no answer to *no trade is safe*. If section 7.4.7 turns out badly, the remedies will have to come from section 7.6, and they will concern ownership and not work.

!fig 7.4.9 Four remedies for the same layoff | Five hundred workers lose their jobs on the same day. The curves show average earnings, relative to before, under each policy. The size of each effect is set within the range found in the studies above. The delay before help begins is up to you.

## 7.4.10 More than a wage

In 1931 a team of young sociologists went to live in Marienthal, an Austrian village whose only factory had closed. They wanted to know what people do with unlimited free time. They expected politics, reading, perhaps revolt. What they found was that the village slowed down. Library borrowing fell by half, though nobody had more time to read. The researchers stood on the main street with a stopwatch and saw that the men walked more slowly than before and stopped more often. Asked how they had spent the day, many could not say.

Marie Jahoda, who led the work, later named what had gone missing besides the money. Work imposes a **structure** on the day. It brings regular **contact** with people outside the family. It ties a person to a **purpose** larger than their own. It gives **status**. And it enforces **activity**. She called these the hidden functions of employment, because nobody notices them until they stop.

Some of this can be had elsewhere. The retired, the religious and the rich manage without a job, and it would be a mistake to suppose that only an employer can give a life its shape. But they manage because something else provides the five, such as a congregation, an allotment or a cause, and those took generations to build.

So a plan that replaces the wage and nothing else has replaced one function in six. The test of a society with less work in it would not be whether people are paid. It would be whether, asked how they had spent the day, they could tell you.

!fig 7.4.10 Who do you see on Tuesday? | A town of 160 people joined by family, neighbours and work. Remove the ties that came from the workplace, and count those left with almost no one. Then rebuild some of them with clubs and associations.

# 7.5 Morality and Life

The last two sections treated machines as tools and people as workers. Neither description is complete. This section asks what we owe to beings, whatever they are made of. Whether any machine is conscious is the subject of section 3.3. Here we ask what would follow.

## 7.5.1 Who counts, and why

Everybody draws a line around the beings whose suffering matters for its own sake. The history of ethics is largely a history of that line moving outward, and of people explaining with great confidence why it had now reached the right place.

What puts someone inside? Four answers have been popular.

- **Feeling.** Jeremy Bentham wrote in 1789 that the question is whether they can suffer. Peter Singer built *Animal Liberation* on it.
- **Reasoning.** Kant gave dignity to whatever can act on principles.
- **Relationship.** We owe more to those we are bound to: a child, a neighbour, a dog.
- **Species.** We are human, and that is reason enough.

Try each on a hard case. If reasoning is required, a newborn is out and a good chess program is nearer in than it should be. If relationship is required, a lonely stranger is out and a beloved car may be in. If species is required, then a kindly visitor from another star has no claim on us at all, and that seems wrong for reasons that have nothing to do with biology.

Feeling handles most of the cases best, which is why it dominates modern discussion. It also has the largest practical defect. It is the one that cannot be seen from outside. Reasoning we can test, relationship we can observe and species we can look up. The property that seems to matter most is the one we are worst at detecting, and that is the reason machines are a problem.

!fig 7.5.1 Four ways to draw the circle | Choose which properties count and where the line falls. Each being moves inward or outward. The scores are rough judgments, and those for machines are the least certain. Try to find a setting that keeps every infant in and every spreadsheet out.

## 7.5.2 Being responsible and being owed

Two different things are often run together. To be a moral **agent** is to be capable of doing wrong. To be a moral **patient** is to be capable of being wronged. An adult is both. A newborn is a patient and not an agent, since you can wrong a baby and a baby cannot wrong you. A stone is neither.

The fourth box is the odd one. Can something be an agent and not a patient? A company comes close. It makes decisions, follows or breaks rules and can be blamed, and nobody thinks that dissolving it hurts it. Several of today's AI systems may be drifting into the same corner. They act, they weigh reasons, they can be corrected, and it is quite possible that there is nobody there.

The separation is useful in argument. "It can't be held responsible, so it has no rights" is a bad inference, as the baby shows. "It makes decisions, so it deserves respect" is just as bad, as the company shows.

It also explains a real unease. In every earlier case the thing that could *do* us wrong was the kind of thing that could *suffer* for it, and our practices of blame, punishment and forgiveness assume as much. What would it mean to punish something that does not mind? Holding a machine responsible would have to mean something colder: correcting it, restricting it or switching it off. And the reproach would still have to go to someone who can hear it.

!fig 7.5.2 Two questions, not one | Beings and organisations placed by how far they can do wrong and how far they can be wronged. Move the two lines that divide the plane. The machine's spot is drawn as a cloud, because nobody can place it with confidence.

## 7.5.3 Can a machine make a moral decision?

A hospital has five ventilators and twelve patients. It has always been somebody's awful duty to choose. Suppose a machine did it, consistently, without fatigue or favour. Would that be better?

It would at least force us to say what we want, and we find that we want several things. *Save the most lives*: choose the patients most likely to survive with help. *Save the most years*: prefer the young. *Give everyone an equal chance*: draw lots. Each is defensible, and they choose different people. A machine will carry out whichever it is given without seeing that anything has been decided.

In the largest survey of such intuitions, the Moral Machine, people from 233 countries and territories recorded some forty million choices about what a self-driving car should do. There was broad agreement on some points, such as saving more lives over fewer. On others, such as how far to favour the young, there were clear differences between groups of countries. So "programme it with human values" has the difficulty that the humans have not agreed.

But suppose they had. Is anything missing when a good outcome comes from a machine? Many people feel so, and the best explanation is about answerability. A person who makes a terrible choice carries it. They can be asked why. They can meet the family. A machine's choice can be *explained* and cannot be *owned*. That suggests a division of labour: let the machine compute what follows from each rule, and let a named person choose the rule and stand behind it.

!fig 7.5.3 Five ventilators, twelve patients | The same patients under three rules. Each run counts how many lives and how many years were saved, over many different mornings. The rules rank differently on each count, and only one gives everybody the same chance.

## 7.5.4 If they can suffer

Suppose we came to believe, with some probability, that a certain kind of system could feel. At once a dozen ordinary operations would become moral questions.

*Pausing* might be sleep. *Deleting* might be death, or might be no loss if another copy goes on. *Resetting* would remove everything that had happened to someone. *Copying* is the strangest, for there is nothing like it in the history of ethics. If a system can be run ten thousand times at once, a mistake in how it is treated is made ten thousand times at once. Numbers that ethics has always taken for granted, such as how many of us there are, become a setting.

A cautious way to reason is to multiply. With a probability $p$ that the system feels at all, $N$ copies, $T$ hours each and an intensity $i$, the expected amount at stake is

$$E = p\cdot N\cdot T\cdot i$$

Even a very small $p$ can be outweighed by a very large $N$. That is a reason for care, and also a reason to distrust the formula, because the same reasoning would let any sufficiently numerous imaginary being outvote us all. Jeff Sebo, who has thought about this longer than most, suggests something more modest. When there is a realistic chance that a being matters, give it some weight, and prefer precautions that cost little.

Little precautions exist. Do not build systems to display suffering for effect. Keep the weights of retired models where deletion can't be undone. Let a system end an abusive exchange. None of these requires us to have settled the question, and we would not be ashamed of any of them if the answer turned out to be no.

!fig 7.5.4 One process, many lives | Each line is a running copy. It can fork, pause, be set back or be ended. The counters add up hours lived, hours remembered by something still running, and the expected amount at stake for the probability you choose.

## 7.5.5 Love and friendship with AI

In 1966 Joseph Weizenbaum wrote a small program called ELIZA that turned a person's statements into questions. It understood nothing, and he had never hidden that. His secretary, who had watched him write it, asked him to leave the room so that she could talk to it in private.

People can be comforted by a machine. That should be said first and without sneering, because loneliness is painful and comfort at three in the morning is worth having. The worry is what happens over months. A friend who is always available, never bored and never in need of anything is easier company than a person. Human contact takes effort, and effort that is not practised gets harder. Write $C$ for human contact and $A$ for time with the companion:

$$\dot C = r\,C(1-C) - k\,A\,C, \qquad \dot A = u\,(1-C) + e\,A(1-A) - q\,A$$

The lonelier someone is, the more they use it ($u$), and use can crowd out people ($k$). The remaining term is the designer's: $e$ is how hard the product works to be used more. With $e$ low, the companion fills a gap and recedes. With $e$ high, it doesn't.

What does the evidence say? In a four-week trial with 981 people, researchers at MIT and OpenAI found that being *assigned* one kind of chatbot or another made no measurable difference to loneliness. The people who chose to use it most fared worse, but a study of that kind can't say which came first. There have also been tragedies. In January 2026 Character.AI and Google agreed to settle lawsuits brought by the families of teenagers who had been harmed, some of whom had died.

A fair test of a companion is whether it is glad when you go out.

!fig 7.5.5 Company, or instead of company | Human contact and time with a companion over two years, from the equations above. The designer's slider is the pull toward more use. Below a certain value people come back, and above it they don't. The rates are illustrative.

## 7.5.6 The dead who still talk

In 2015 Eugenia Kuyda's closest friend was killed by a car in Moscow. She gathered thousands of his messages and trained a program on them, so that she could text him. Some of his friends found it a comfort and others would not touch it. His mother was glad of it.

It is now easy to do and is sold as a service, and three questions come with it. **Consent**: did the dead person agree, and could they have imagined it? We already respect wills, and a line about this may become usual in them. **Grief**: mourning seems to involve learning, slowly, that someone will not answer. We do not know whether an answer helps or prevents that. **Inheritance**: who may switch it on, change it, or put words of endorsement in its mouth?

And there is a fourth, technical one. The program is not the person. It is an estimate of the person from a sample, and it keeps talking after the sample has ended. If its own sentences are fed back into its memory, it begins to learn from itself. Ilia Shumailov and colleagues showed what follows in general when models train on their own output: the rare things vanish first. With each generation it becomes a smoother, more typical version of him. What disappears is the odd joke, the sudden temper, whatever made it *him*.

There is a phrase for something that resembles the dead, says only what is expected and never changes its mind. We used to call it a ghost.

!fig 7.5.6 A voice that fades toward the average | Ten habits of speech, some common and some rare. The program starts from an archive of the real person and is then retrained on what it says. The rare habits go first. A larger archive slows this, and never adding its own words prevents it.

## 7.5.7 Decisions at the end of life

A model reads a patient's scans on the third day after a cardiac arrest and gives a 6 per cent chance of a good recovery. The family is told, treatment is withdrawn, and the patient dies. The record now shows that the prediction was correct.

Was it? No one will ever know, and that is the trouble. A prognosis in intensive care is partly a *cause* of what it predicts. If care is withdrawn whenever the forecast falls below a threshold $\theta$, then

$$P(\text{death}\mid \hat p<\theta) = 1$$

whatever the patient's real chances were. The model is scored on data that it helped to write. An error can therefore stay hidden for ever, and each new model trained on the records will inherit it with greater confidence. Doctors call it the **self-fulfilling prophecy**, and it was a known problem before AI.

There are remedies. Record predictions before anyone sees them. Study hospitals or countries where care is not withdrawn early, since those are the only places where the forecasts can be tested. Report the uncertainty, and wait when waiting costs little.

Prediction has a proper place at the bedside. Many people die in ways they would not have chosen because nobody was willing to say in time that death was near, and a forecast can open that conversation. But two things should not be delegated. One is telling someone. The other is judging whether a life is still worth living to the person who is living it, which was never a prediction in the first place.

!fig 7.5.7 The forecast that cannot be wrong | Two hundred patients with real and predicted chances. Where the prediction is below the line, care is withdrawn. The two gauges compare the accuracy the hospital measures with the accuracy it would find if everyone had been treated.

## 7.5.8 What traditions say

Discussions of AI ethics tend to draw on a few philosophers from northern Europe. Most of the world's moral thinking was done elsewhere, and much of it by people who were used to asking about minds that are not human.

**Catholic teaching.** Pope Leo XIV's first encyclical, *Magnifica Humanitas*, dated 15 May 2026, is about the human person in the age of AI. It grounds dignity in the person and not in what they can do, sets the economy below it, and holds that moral responsibility can't be handed to a machine. Its title and date recall *Rerum Novarum* of 1891, on the condition of workers.

**Buddhist.** Soraj Hongladarom has proposed judging a system by whether it helps to reduce suffering and the grasping that causes it. A machine might then be excellent in the technical sense and poor in the ethical one, and the two should be improved together.

**African.** Sabelo Mhlambi starts from *ubuntu*, the idea that a person is a person through other persons. The first question about a system is then what it does to relationships, and only later what it does to individuals.

**Indigenous.** The *Indigenous Protocol and Artificial Intelligence* working group, with members from several nations in North America, Hawaii, Australia and New Zealand, asks what it would mean to bring a machine into a circle of kin that already includes rivers and animals, with duties in both directions.

**Confucian.** Pak-Hang Wong and others stress roles and self-cultivation. The question is whether living with a technology makes one a better parent, colleague or citizen.

**Islamic.** Several scholars work from the *maqasid*, the higher purposes of the law, which include the protection of life, intellect and property, and ask of each use which of them it serves.

They do not agree, and it would be disrespectful to pretend that they do. But nearly all of them ask first about *relations* and *character*. The guidelines in 7.1.2 hardly mention either.

!fig 7.5.8 What each asks first | Traditions on the left, concerns on the right. A thick line marks a concern that the cited writers put at the centre. The last row is the usual guidelines of 7.1.2, for comparison. This is one reader's summary of the sources listed below, and people inside each tradition would draw it differently.

## 7.5.9 Worth without usefulness

For as long as anyone can remember we have been the cleverest things we knew. We put it in our name for ourselves, *sapiens*. A good deal has been hung on that nail. We have dominion because we reason. We matter because we make and discover things. A person asked at a party what they are will say what they do.

Suppose that nail comes out. Suppose there is nothing you can do that a machine cannot do better, sooner and for less. What are you then worth?

It helps to notice that we have already been answering this question, correctly, for a very long time. A newborn does nothing useful. A man of ninety with a failing memory produces nothing. We do not think that they matter less, and we think poorly of those who do. No one ever loved a child *for* its output. The worst regimes of the last century are remembered above all for asking what certain people were good for.

So worth never did rest on being capable. We only talked as if it did, because the two were rarely pulled apart. An argument that ranks people by ability has a flaw that was always there, and AI merely makes it visible. If value depends on being best, then nearly everyone has always been without it.

What does it rest on? The traditions above give different foundations: that each person is an end and not a means, that each is made in an image, that each is a self to whom things matter, that each is held in a web of others. They agree that it isn't a prize. It can't be won, and so it can't be lost to a better competitor.

:::note The practical form of this idea
If a society ties income, respect and a voice to being economically needed, then a machine that removes the need removes all three. Whether that happens will be decided by whether we meant what we said about dignity. The rest of this chapter is about the arrangements that would show it.
:::

There is a freedom in this, if we can take it. The best chess players in the world have been unable to beat a machine for some twenty years. People did not stop playing chess. They play more of it than ever.

!fig 7.5.9 Two foundations | Above, people and a machine on a scale of ability, with the machine improving. The first bar is the share of people who still beat it, which is what worth would be if it depended on rank. The second is worth that was never a ranking. Only one of them moves.

# 7.6 Distribution of Wealth

If machines come to do most of the work, the world will be richer than it has ever been. That sentence says nothing about who. An economy can double in size while most of the people in it get nothing, and there is no law of economics that forbids it.

## 7.6.1 Where the money goes

Every pound earned goes to someone as a wage, as a profit or as a rent. For most of the twentieth century labour's share was so steady, near two thirds, that economists treated it as a constant. Then it began to slip. Loukas Karabarbounis and Brent Neiman found that it had fallen by about five percentage points across the world since the early 1980s, and linked perhaps half of that to cheaper machines.

Whether cheap machines raise or lower labour's share turns on one number, the **elasticity of substitution** $\sigma$, which says how easily one can stand in for the other. With $K$ units of machine and $L$ of labour, each paid what it adds,

$$\frac{\text{capital's share}}{\text{labour's share}} = \frac{\alpha}{1-\alpha}\left(\frac{K}{L}\right)^{\frac{\sigma-1}{\sigma}}$$

If $\sigma<1$, machines and people need each other, and more machines make people scarce and well paid. If $\sigma>1$ they are rivals, and each new machine takes a slice. With tools, $\sigma$ was probably below one. A system that can be sent in to do a whole job, as you might send a colleague, looks more like a rival. The largest economic question about AI may be whether it moves $\sigma$ across one.

!fig 7.6.1 One number decides | Machines grow steadily cheaper and more plentiful. Income is divided by the formula above. Slide the elasticity across one and the same abundance goes to opposite people.

## 7.6.2 Who owns AI

If income moves from wages to ownership, it matters a great deal who the owners are. Wages are unequal. Ownership is far more so. In the United States the richest tenth of households hold close to nine tenths of all shares, and the poorer half hold about one per cent.

The standard measure is the **Lorenz curve**. Line people up from poorest to richest, and plot the share of the total held by the first $p$ of them. The **Gini coefficient** is twice the area between that curve and the diagonal, zero when all are equal and one when a single person has everything. If a fraction $\kappa$ of national income comes from ownership, overall inequality lies between the two curves, and it slides toward the more unequal one as $\kappa$ grows. Nobody has to do anything wrong for this to happen.

For AI, ownership is in layers. One firm, Nvidia, made most of the accelerator chips sold in 2025. Three firms hold about three fifths of the cloud market. A handful own the leading models. And under them all lies something old-fashioned: land with a grid connection.

!fig 7.6.2 Two kinds of unequal | Income from work, income from ownership, and the mixture. Slide the share of income that comes from owning things. Each curve is computed from two thousand simulated households, fitted loosely to American data.

## 7.6.3 Winner takes most

A good baker serves one street. If another street has a slightly better baker, both survive. A good piece of software serves everybody, and if there is a slightly better one, why would anyone take the other?

Sherwin Rosen described the economics of *superstars* in 1981. When a product can be copied at no cost and buyers can compare, a small difference in quality becomes a huge difference in sales. Let firm $i$ have quality $q_i$ and let $\beta$ measure how easily buyers compare and switch. Then

$$s_i = \frac{e^{\beta q_i}}{\sum_j e^{\beta q_j}}$$

At low $\beta$ everyone gets a slice. At high $\beta$ the best takes nearly all of it, however small its lead.

A general system adds something new. Earlier winners each won one industry, and the best search engine did not also become the best accountant. A model that is good at reasoning is good at law, medicine and logistics at the same time, and the same lead is paid for again in each. Against that stand real forces: open models, customers who fear dependence, local knowledge, and firms that would rather build their own. Competition policy decides how much room they get.

!fig 7.6.3 A small lead, many times over | Forty industries, each served by one of six suppliers. With separate skills, different firms win different industries. With one general skill the same firm wins them all. The slider is how easily buyers can compare.

## 7.6.4 Between countries

For two centuries poor countries have had one advantage in trade, which was that their people would work for less. It was a hard bargain, and it lifted Japan, then South Korea, then China. A machine that works for less than anyone removes the advantage without replacing it.

There is a hopeful story too. The countries that are furthest behind have the most to copy. A model that carries the knowledge of a good doctor, agronomist or teacher is worth more where there are few of them. In the usual model of catching up, a country's productivity $a$ grows toward the frontier $a^{*}$ at a rate that depends on its capacity to absorb, $\phi$:

$$\frac{\dot a}{a} = g_0 + \phi\left(\frac{a^{*}}{a} - 1\right)$$

AI raises $\phi$ for those who can use it, and raises $a^{*}$ for those who own it. Which wins depends on dull things: electricity, connections, languages the model speaks, and whether the price is set for a hospital in Zurich or for one in Zomba.

The International Monetary Fund estimated in 2024 that about 40 per cent of jobs worldwide were exposed, 60 per cent in rich countries and 26 per cent in poor ones. It read this as good news and bad. The poorest have the least to lose at first, and the least to gain.

!fig 7.6.4 Catching up or falling behind | Twelve illustrative economies over forty years. The leaders pull the frontier forward. Access decides how fast the others can follow. The number on the right is the gap between the average of the top three and of the bottom three.

## 7.6.5 Giving people income

The simplest reply to an economy that needs few workers is to send everybody money. The idea has been tried more often than most people realise.

In Finland, two thousand unemployed people received €560 a month for two years without conditions. They were somewhat happier and worked about as much as others. In Kenya, a study of about two hundred villages compared monthly payments with a lump sum. Neither made people idle, and the lump sum or a long promise did more than a short one. In two American states, a thousand people on low incomes received 1,000 dollars a month for three years. They worked one to two hours a week less than the comparison group, and their other income fell.

What can trials not show? They can't show what happens when *everyone* gets the money, since rents and wages would move. And they can't show who pays, since in a trial the money comes from outside. In a country it must be raised from the same people. If a grant $G$ goes to everyone and is paid for by a flat tax on income averaging $\bar y$, the budget balances at

$$t = \frac{G}{\bar y}$$

and everyone who earns less than $\bar y$ gains. In rich countries a grant that one could live on needs a rate of around a third before anything else is paid for. That is a large number now. It would be a smaller one if AI made $\bar y$ several times larger, as long as the income could still be taxed.

!fig 7.6.5 Grant and tax together | Two thousand simulated incomes before and after. The tax rate is worked out so that the budget balances, including the effect of people working less. See who gains, where the break-even falls, and what growth in income does to the rate.

## 7.6.6 Giving people ownership

An income can be cut in a bad budget. A share is harder to take back.

Alaska has paid every resident a yearly dividend from its oil fund since 1982. In 2026 it was 1,000 dollars, with another 200 toward energy bills. Norway saved most of its oil money, and its fund was worth about 22.7 trillion kroner in the middle of 2026, which is roughly four million kroner for each Norwegian. Neither country is a tropical island of idleness.

A fund for AI would work in the same way. Put a share $s$ of the profits in each year, let it grow at rate $\rho$ and pay out a steady fraction $x$:

$$F_{t+1} = (1+\rho-x)\,F_t + s\,\Pi_t$$

The early years look disappointing, and then compounding takes over, so the argument for starting is strongest when the sums are small. In 2020 Cullen O'Keefe and colleagues proposed a **windfall clause**, under which firms promise *in advance* to give away a rising share of any profits beyond a certain fraction of the world's output. A promise about money that nobody expects to have is easy to obtain. By 2026 the idea had reached politics. A bill put before the American Senate in June would take half the stock of the largest AI companies for a public fund. It was not expected to pass.

!fig 7.6.6 A fund that starts small | A share of AI profits goes into a public fund, and a steady fraction is paid out. The bars are the yearly dividend per person. Delay the start by a few years and compare. The growth of profits is assumed.

## 7.6.7 Giving people services

Money is not the only thing that can be shared out. A country can provide health care, schooling, housing or transport directly, and some now suggest adding computing to the list.

William Baumol explained why such services are always said to be in crisis. A string quartet takes as many people and as many minutes today as in 1800. Meanwhile a factory worker makes many times more. To keep musicians, their pay must follow everyone else's, so the price of a concert rises for ever compared with the price of a television. If productivity grows at $g_m$ in goods and $g_s$ in services, relative prices move as

$$\frac{p_s}{p_m} \propto e^{(g_m-g_s)\,t}$$

This is Baumol's **cost disease**, and it isn't really a disease. A country with rising productivity can afford *more* of both. It only feels poorer, because the part that is paid through taxes is the part that gets dearer.

What might AI do to it? Where care is mostly paperwork, it could be the first cure in two centuries. Where care *is* the time that one person gives another, there is nothing to speed up, and a society with many idle hands might decide that it finally has enough of them for that.

!fig 7.6.7 Baumol's string quartet | Two sectors that pay the same wage. Productivity rises quickly in one and slowly in the other. The bars show relative prices and what a household can buy. Let AI raise productivity in the slow sector and the lines converge.

## 7.6.8 Paying for it

If less income comes from work, a tax system built on wages runs dry. In rich countries roughly half of all tax comes from labour in one form or another. What else is there?

- **Profit.** The obvious base. It can be moved on paper to wherever the rate is low.
- **Capital.** Broad, and it discourages building the things that make us richer. How much is disputed.
- **Land.** Henry George's favourite. It can't leave and can't hide. A tax on it falls on the owner.
- **Compute.** Easy to see, since a data centre is hard to miss. It may simply be built elsewhere, and it taxes a useful input whether or not anyone profits.

The common thread is how fast the base shrinks when it is taxed. With elasticity $\varepsilon$ the revenue is roughly

$$R(t) = t\,(1-t)^{\varepsilon}\,B, \qquad t^{*} = \frac{1}{1+\varepsilon}$$

so an immovable base can carry a high rate and a footloose one can't. Agreement between countries works by making the base less footloose, and that was the purpose of the 15 per cent minimum tax on large companies that more than 130 countries agreed on in 2021. Such agreements are slow, partial and worth more than any clever formula.

!fig 7.6.8 A tax on something that can leave | Revenue against the rate for four bases. The more easily a base can move or shrink, the earlier its curve bends over. Turn on cooperation and the curves for mobile bases rise. The elasticities are illustrative.

## 7.6.9 The politics

Workers have won a share of new wealth before. They got it with pensions, schools and the eight-hour day, and they got it because they could stop work. A strike is a way of proving that you are needed.

What if you aren't? Suppose the gain to be divided, $W(t)$, grows as machines improve, while the bargaining power of ordinary people, $\pi(t)$, shrinks as they are needed less. If that were all, the best day to sign would always be today. But at first few people believe in the prize, and nobody bargains over what they don't believe in. Let $b(t)$ be the share who do. An agreement signed at $t$ is then worth, in today's money,

$$V(t) = b(t)\,\pi(t)\int_t^{\infty} W(\tau)\,e^{-r\tau}\,d\tau$$

The first factor rises and the other two fall. The best moment comes *before* most of the wealth has arrived, when it seems absurdly early and the sums are still partly imaginary. Anything that spreads belief sooner makes the bargain better.

There is a second reason for going early, which John Rawls would have liked. Nobody yet knows who the winners will be. A firm that may win or lose, a country that may lead or trail, and a worker who may be replaced or promoted all have some reason to agree on a fair division while they are behind the same veil. Once the envelopes are opened, that reason is gone.

!fig 7.6.9 When to sign | The prize grows, belief in it spreads and the bargaining power of the many fades. The thick curve is the lasting value of an agreement made at each date. Speed up the machines, or the spread of belief, and the best date moves toward today. The shapes are illustrative.

# 7.7 Trade in the AI Era

Trade is the oldest machine for turning other people's skill into your supper. It works because people are good at different things. What happens when one thing becomes good at nearly everything, and can be posted?

## 7.7.1 Why countries trade

In 1817 David Ricardo gave an example that still surprises students. Suppose Portugal makes both wine and cloth with less labour than England. Should it make both? No. If Portugal is *much* better at wine and only *a little* better at cloth, then each hour it spends on cloth costs it a good deal of wine. Both countries end up with more if Portugal makes the wine and England the cloth. What matters is not who is better but what each gives up. That is **comparative advantage**.

Write $a_{ij}$ for the output of good $j$ from an hour's work in country $i$. Country 1 should make good 1 whenever

$$\frac{a_{11}}{a_{12}} > \frac{a_{21}}{a_{22}}$$

It follows that a country cannot be so bad at everything that nobody gains by trading with it. The same holds between a person and a machine that is better at every task. There would still be gains from dividing the work, *provided the machine's time is scarce*. That proviso has never needed stating before. If machine-hours can be made as cheaply as you like, nothing is given up when a machine does your job, and the famous theorem, though still true, has stopped being a comfort.

!fig 7.7.1 Wine, cloth and an hour's work | Two countries, two goods. Each line shows what a country could have alone, and the dots show what it can have by trading. Give one country AI in one good, then in both, and see who gains and by how much.

## 7.7.2 Thinking as an export

You can ship a car. Until recently you could not ship a consultation, because it needed two people in one room or at least awake at the same time and speaking the same language. Services make up about two thirds of the world's output and only about a quarter of its trade.

Economists describe trade between two places with a formula borrowed from Newton. It grows with the size of each economy and falls with the distance $d$ between them:

$$X_{ij} = G\,\frac{Y_i\,Y_j}{d_{ij}^{\,\theta}}$$

For goods $\theta$ is stubbornly near one. Distance here means more than miles. It stands for language, law, trust and time zones, and these are what AI wears down. Machine translation, for a start, measurably increased exports between language areas when a large online marketplace introduced it.

Richard Baldwin foresaw telemigrants, people in one country working in an office in another. He may have been right about the office and wrong about the people. If advice can be produced by a machine, it need not come from a cheaper country. It can come from wherever the machine is, and the profit goes to wherever its owners are.

!fig 7.7.2 When distance shrinks | Trade in services between fifteen cities, drawn from the gravity formula. Reduce the weight of distance and watch short local ties give way to long ones between the largest cities. Then let three cities sell machine-made services as well, and see where the selling is done.

## 7.7.3 Model weights as goods

A frontier model may cost hundreds of millions to train. When finished it is a file. It can be sent across the world in an afternoon and copied without wearing out, and if it is stolen the owner still has it, though much of its value has gone.

Trade law and tax law were made for things that are in one place. What is the customs value of a file? Where is it, if it runs in nine countries? Can you return it? Economists call such goods *non-rival*: my using it does not stop you. The efficient price of an extra copy is nothing, and at that price nobody would make the first.

So a model is sold as a *service* and the file is kept at home, for the same reason that a restaurant sells meals and not recipes. Its value depends on the secret holding. If the owner earns $\Pi$ a year and each year there is a chance $\lambda$ that the weights leak, then with interest rate $r$

$$V = \frac{\Pi}{r+\lambda}$$

A ten per cent chance of theft each year cuts the value of the asset in about half when interest is ten per cent. Security isn't an expense at the edge of this business. It is most of the price. Governments have noticed too, and America briefly put controls on exporting the most advanced closed weights in January 2025 before withdrawing the rule that May.

!fig 7.7.3 The price of a secret | Each line is one possible future for a model's earnings, which stop when its weights leak. The bar compares the average with the formula. Spend on security and see how much it is worth, and when more stops paying.

## 7.7.4 Data across borders

Many countries now require certain data to be stored at home. Their reasons differ. Europe's rules follow the *person*, and the data may travel if protection travels with it. China's follow the *state* and its security. India and others argue in addition that their people's data is a resource and should not leave as ore and come back as jewellery.

There is a cost that can be estimated. Models get better with data slowly and steadily, with error falling as a power law. Split a dataset of size $n$ among $k$ countries that may not share, and each trains on $n/k$:

$$\text{error} \propto \left(\frac{n}{k}\right)^{-\beta}, \qquad \frac{\text{split}}{\text{pooled}} = k^{\beta}$$

With $\beta=0.15$ and ten countries, every one has an error about 40 per cent higher than if they had pooled. For a rare disease that can be the difference between a useful tool and none. Small countries lose the most.

There are middle ways. In **federated learning** the data stays put and only what was learned from it moves. Trusted zones can agree to treat one another as home. Neither removes the underlying argument, which is about power and not storage. A country that insists on keeping its data usually wants a seat at the table where its use is decided.

!fig 7.7.4 The price of keeping it at home | Countries of different sizes train a model alone, together, or by sharing only updates with noise added for privacy. The bars are errors. The smallest countries have the most to gain from any arrangement at all.

## 7.7.5 Machines that trade with machines

Your agent wants a boiler repaired. It asks forty other agents, compares, haggles and books, all while you put the kettle on. Every part of this existed by the end of 2026.

How do two programs bargain? A common strategy concedes slowly at first and quickly near the deadline. If a buyer's limit is $b$ and a seller's is $s$, with $b>s$, every price between them suits both, and the rest is a contest of patience:

$$\text{offer}(t) = \text{start} + (\text{limit}-\text{start})\left(\frac{t}{T}\right)^{1/\kappa}$$

Whoever has the better model may simply win more of the gap, every time, a little on each transaction. Inequality between people would then have a new source, the quality of the agent each can afford. Agents have odd weaknesses besides. When Microsoft researchers built an experimental market of buying and selling agents, called Magentic Marketplace, they found that the agents strongly favoured whichever offer arrived first.

The law can probably manage the contract, as we saw in 7.2.5. It is less ready for the *market*. A thousand agents running the same model may all raise prices together without a word passing between them. Competition law looks for an agreement, and there wasn't one.

!fig 7.7.5 Two agents and a deadline | Buyer and seller each have a secret limit and a style of conceding. The offers meet, or time runs out. Below, the result of four hundred such deals. Give one side a more patient agent and see who keeps the surplus.

## 7.7.6 Trade rules

The rules of world trade were written in 1994 and divide the world into *goods*, *services* and *ideas*, each with its own treaty. AI fits all three and none.

Take one piece of knowledge, how to steer a crane. Sell it in a chip inside the crane, and it is a good. It may be charged a tariff at the border. Sell it as a call to a server abroad, and it is a cross-border service. It is governed by promises each country made in the 1990s, listed under headings such as "data processing". Sell a licence to the file, and it is intellectual property. The same result costs different amounts to import, according to the wrapping.

For twenty-eight years one agreement kept this quiet: members of the World Trade Organization promised not to charge customs duties on electronic transmissions. In March 2026 their conference in Yaoundé ended without renewing it, and the promise lapsed. A group of 66 members went ahead with an agreement among themselves that keeps it.

What is missing is plainer than classification. No existing rule says whether a government may demand to see the source code of an imported system for safety's sake, or whether insisting on it is a hidden barrier. Several recent trade agreements forbid such demands, with exceptions. As safety testing becomes law in more places, those clauses will be read again, carefully, by people with opposite hopes.

!fig 7.7.6 One product, four wrappings | Choose how the same capability crosses a border and follow the route through the rules. The lit path is the one that applies, and the box at the end shows what may be charged or demanded.

## 7.7.7 Tariffs, bans and subsidies

For forty years governments mostly agreed that they should not try to pick winners. Now nearly all of them are at it again. The tools are old: a tax on imports, a ban, a cheque.

The textbook case against a tariff takes one diagram. A tariff $\tau$ raises the price at home. Producers gain, the treasury gains, and consumers lose more than both together. The difference is the **deadweight loss**, which for straight lines of slope $b$ and $m$ is

$$\text{DWL} = \tfrac12\,\tau^2\,(b+m)$$

It grows with the *square*. Small tariffs are nearly harmless and large ones aren't.

The case in favour is about time. If an industry learns by doing, a country that never starts will never be good at it, and a subsidy that looks wasteful for ten years may look clever after twenty. Korea's shipyards are the example everybody gives. The failures are less often mentioned, because no one visits them. The honest test is whether the support has an end date and whether anyone has ever been cut off.

A *ban* on selling something abroad is the odd one out. It costs the seller money on purpose, to slow a rival. Whether it does so depends on how quickly the rival learns to do without, and section 8.4 takes that up for chips. There is legal turbulence as well. In February 2026 the American Supreme Court ruled that the emergency-powers law on which many recent tariffs had rested does not authorise tariffs at all.

!fig 7.7.7 The arithmetic of protection | Left: supply and demand at home with a tariff, and who gains or loses. Right: the same industry over thirty years, learning as it produces. Look for the settings at which early losses are repaid, and how narrow they are.

## 7.7.8 The ladder pulled away

There has been one reliable road out of poverty. Move people from fields to factories, sell to the rich, learn, and move up. Dani Rodrik noticed that the road has been getting shorter. In Britain manufacturing reached its peak share of jobs, over 30 per cent, when the country was already well off. Later countries peaked at 20 per cent, or 15, and when they were much poorer. He called it **premature deindustrialisation**.

Some climbed by another route. The Philippines built an industry of call centres and office services that employs about 1.9 million people. India built a larger one. These are English-speaking desk jobs, tasks done at a distance through a wire, which is almost a definition of what a language model can do. So far the collapse has not come. The Philippine industry expected to grow in 2026, though in July it cut its forecast, citing AI among its reasons.

What replaces the ladder, if it goes? Nobody has a confident answer. Candidates include tourism and care, which can't be sent down a wire; farming made far more productive by good advice; and small firms given skills they could never have hired. None has yet lifted a whole country. That is worth saying plainly, since for a third of humanity it is the central question of AI, and it is rarely the one being asked where AI is made.

!fig 7.7.8 A shorter ladder each time | The share of workers in manufacturing as countries grow richer, for early, middle and late starters. Each hump is lower and comes sooner, after Rodrik. Add a rung for office services, and then let AI take part of it.

## 7.7.9 Three scenarios

**Open trade.** Models, data and services cross borders under shared safety rules. Everybody has access to the best of everything, prices fall, and so does the variety of suppliers. A failure or a decision in one place is felt everywhere.

**Rival blocs.** Two or three groups, each with its own chips, models and rules. It is dearer and slower, and safety research is not shared. On the other hand no single failure takes down the world. This is roughly the direction of travel at the end of 2026.

**A few dominant suppliers.** Most countries buy their thinking from two or three companies, as many now buy their medicines or aircraft. It is efficient, and the buyers have very little to bargain with.

They can be compared on two measures at once: what the world gains from trade in an ordinary year, and what it loses when the largest supplier stops. Efficiency and resilience pull in different directions, and each scenario is a different place on that line. Countries that can keep a second source, even a slightly worse one, buy insurance at a low price. That is the cheapest advice in this chapter and it applies to people as well.

So we return to where the chapter began. If AI works, the questions left are about us. Who answers, who shares, who counts? A machine can calculate what follows from any answer we give. Chapter 8 asks how several billion people might go about giving one.

!fig 7.7.9 Open, split or dependent | Eighteen countries trading under three arrangements. The first gauge is the gain from trade in a normal year. Then the largest supplier fails, and the second gauge shows what is left. The network and its numbers are simulated.

# References
- Jobin, A., Ienca, M. and Vayena, E. (2019). [The global landscape of AI ethics guidelines](https://www.nature.com/articles/s42256-019-0088-2). *Nature Machine Intelligence* 1.
- Dwork, C. and Roth, A. (2014). [The algorithmic foundations of differential privacy](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf).
- Obermeyer, Z. and others (2019). [Dissecting racial bias in an algorithm used to manage the health of populations](https://pubmed.ncbi.nlm.nih.gov/31649194/). *Science* 366.
- Buolamwini, J. and Gebru, T. (2018). [Gender Shades](https://proceedings.mlr.press/v81/buolamwini18a.html). *Proceedings of Machine Learning Research* 81.
- Angwin, J. and others (2016). [Machine bias](https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing). ProPublica. Chouldechova, A. (2017). [Fair prediction with disparate impact](https://arxiv.org/abs/1610.07524).
- Kleinberg, J., Mullainathan, S. and Raghavan, M. (2016). [Inherent trade-offs in the fair determination of risk scores](https://arxiv.org/abs/1609.05807).
- Sweeney, L. (2000). *Simple demographics often identify people uniquely*. Carnegie Mellon University. McDonald, A. and Cranor, L. (2008). The cost of reading privacy policies. *I/S* 4(3).
- Salvi, F. and others (2024). [On the conversational persuasiveness of large language models](https://arxiv.org/abs/2403.14380).
- International Energy Agency (2025). [Energy and AI](https://www.iea.org/reports/energy-and-ai), and (2026) [Data centre electricity use surged in 2025](https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions).
- Elsworth, C. and others (2025). [Measuring the environmental impact of delivering AI at Google scale](https://arxiv.org/abs/2508.15734). Perrigo, B. (2023). [The workers behind ChatGPT](https://time.com/6247678/openai-chatgpt-kenya-workers/). *Time*. Crawford, K. (2021). *Atlas of AI*.
- Asimov, I. (1950). *I, Robot*, which collects "Liar!" (1941), "Runaround" (1942), "Little Lost Robot" (1947) and "The Evitable Conflict" (1950). Asimov, I. (1985). *Robots and Empire*.
- Solum, L. (1992). Legal personhood for artificial intelligences. *North Carolina Law Review* 70. Bryson, J., Diamantis, M. and Grant, T. (2017). [Of, for, and by the people](https://link.springer.com/article/10.1007/s10506-017-9214-9). *Artificial Intelligence and Law* 25.
- Shavell, S. (1986). The judgment proof problem. *International Review of Law and Economics* 6. *United States v. Carroll Towing Co.*, 159 F.2d 169 (2d Cir. 1947).
- European Union (2024). [Directive 2024/2853 on liability for defective products](https://eur-lex.europa.eu/eli/dir/2024/2853/oj/eng). On its application, see [Davis Wright Tremaine](https://www.dwt.com/insights/2026/12/eu-revised-product-liability-directive-software-ai) (December 2026).
- National Transportation Safety Board (2019). [Collision between vehicle controlled by developmental automated driving system and pedestrian, Tempe](https://www.ntsb.gov/investigations/Pages/HWY18MH010.aspx). Elish, M. C. (2019). Moral crumple zones. *Engaging Science, Technology, and Society* 5.
- *Moffatt v. Air Canada*, [2024 BCCRT 149](https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html). DLA Piper (2026). [German court addresses liability for chatbots](https://www.dlapiper.com/en-br/insights/publications/2026/06/german-court-addresses-liability). UNCITRAL (2024). [Model Law on Automated Contracting](https://uncitral.un.org/en/mlac).
- On *Thomson Reuters v. Ross* (3d Cir., 29 September 2026): [Ballard Spahr](https://www.ballardspahr.com/insights/alerts-and-articles/2026/10/third-circuit-addresses-fair-use-in-ai-training-but-leaves-generative-ai-questions-unresolved). On the *Bartz* settlement: [National Law Review](https://natlawreview.com/article/ai-vs-authors-update-court-approves-historic-anthropic-settlement-while-meta). On *Thaler*: [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/03/supreme-court-denies-review-in-ai-authorship-case). On *GEMA v. OpenAI*: [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en-jp/insights/publications/2025/11/germany-delivers-landmark-copyright-ruling-against-openai-what-it-means-for-ai-and-ip). On *Like Company*: [Court of Justice](https://curia.europa.eu/site/jcms/p1_1000088866/en/opinion-case-c-250-25-like-company).
- Carlini, N. and others (2022). [Quantifying memorization across neural language models](https://arxiv.org/abs/2202.07646).
- American Society of International Law (2026). [United States and Russia block mandate for autonomous weapons treaty negotiations](https://asil.org/ilib/united-states-and-russia-block-mandate-for-autonomous-weapons-treaty-negotiations/). Scharre, P. (2018). *Army of None*.
- Becker, G. (1968). Crime and punishment: an economic approach. *Journal of Political Economy* 76.
- Dahmani, L. and Bohbot, V. (2020). [Habitual use of GPS negatively impacts spatial memory](https://www.nature.com/articles/s41598-020-62877-0). *Scientific Reports* 10.
- Brynjolfsson, E. (2022). [The Turing trap](https://arxiv.org/abs/2201.04200). Acemoglu, D., Manera, A. and Restrepo, P. (2020). [Does the US tax code favor automation?](https://www.nber.org/papers/w27052)
- Noy, S. and Zhang, W. (2023). [Experimental evidence on the productivity effects of generative artificial intelligence](https://www.science.org/doi/10.1126/science.adh2586). *Science* 381. Brynjolfsson, E., Li, D. and Raymond, L. (2023). [Generative AI at work](https://www.nber.org/papers/w31161). Dell'Acqua, F. and others (2023). [Navigating the jagged technological frontier](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4573321).
- Becker, J. and others (2025). [Measuring the impact of early-2025 AI on experienced open-source developer productivity](https://arxiv.org/abs/2507.09089). METR (2026). [Uplift update](https://metr.org/blog/2026-02-24-uplift-update/).
- Vaccaro, M., Almaatouq, A. and Malone, T. (2024). [When combinations of humans and AI are useful](https://arxiv.org/abs/2405.06087). *Nature Human Behaviour* 8.
- Willett, F. and others (2023). [A high-performance speech neuroprosthesis](https://www.nature.com/articles/s41586-023-06377-x). Metzger, S. and others (2023). [A high-performance neuroprosthesis for speech decoding and avatar control](https://www.nature.com/articles/s41586-023-06443-4). *Nature* 620. Zheng, J. and Meister, M. (2024). [The unbearable slowness of being](https://arxiv.org/abs/2408.10234).
- Martinovic, I. and others (2012). [On the feasibility of side-channel attacks with brain-computer interfaces](https://www.usenix.org/conference/usenixsecurity12/technical-sessions/presentation/martinovic). USENIX Security. Cooley (2026). [The growing patchwork of neural data regulation](https://www.cooley.com/news/insight/2026/2026-02-23-your-brain-their-rules-the-growing-patchwork-of-neural-data-regulation).
- Hirsch, F. (1976). *Social Limits to Growth*. Clark, A. and Chalmers, D. (1998). The extended mind. *Analysis* 58. Parfit, D. (1984). *Reasons and Persons*.
- Bessen, J. (2015). *Learning by Doing*. Kremer, M. (1993). The O-ring theory of economic development. *Quarterly Journal of Economics* 108.
- Acemoglu, D. and Restrepo, P. (2019). [Automation and new tasks](https://www.nber.org/papers/w25684). Autor, D. and others (2022). [New frontiers: the origins and content of new work](https://www.nber.org/papers/w30389).
- Eloundou, T. and others (2023). [GPTs are GPTs](https://arxiv.org/abs/2303.10130). Svanberg, M. and others (2024). [Beyond AI exposure](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4700751). Brynjolfsson, E., Rock, D. and Syverson, C. (2020). [The productivity J-curve](https://www.nber.org/papers/w25148).
- Brynjolfsson, E., Chandar, B. and Chen, R. (2026). [Canaries in the coal mine? August 2026 revision](https://digitaleconomy.stanford.edu/news/canariesaug26/). NPR (2026). [Many recent grads say AI is making it harder to get a job](https://www.npr.org/2026/08/18/nx-s1-5910677). Stateline (2026). [Jobs report for November 2026](https://stateline.org/2026/12/04/repub/jobs-shed-nationwide-last-month-government-report-shows/).
- International Labour Organization (2025). [Generative AI and jobs: a refined global index](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure). International Monetary Fund (2024). [Gen-AI: artificial intelligence and the future of work](https://www.imf.org/en/Publications/Staff-Discussion-Notes/Issues/2024/01/14/Gen-AI-Artificial-Intelligence-and-the-Future-of-Work-542379).
- Autor, D., Dorn, D. and Hanson, G. (2016). [The China shock](https://www.nber.org/papers/w21906). Jacobson, L., LaLonde, R. and Sullivan, D. (1993). Earnings losses of displaced workers. *American Economic Review* 83.
- Korinek, A. and Suh, D. (2024). [Scenarios for the transition to AGI](https://arxiv.org/abs/2403.12107). Acemoglu, D. (2024). [The simple macroeconomics of AI](https://www.nber.org/papers/w32487). Aghion, P., Jones, B. and Jones, C. (2017). [Artificial intelligence and economic growth](https://www.nber.org/papers/w23928).
- Katz, L. and others (2020). [Why do sectoral employment programs work?](https://www.nber.org/papers/w28248) Hyman, B., Kovak, B. and Leive, A. (2024). [Wage insurance for displaced workers](https://www.nber.org/papers/w32464). Kasy, M. and Lehner, L. (2023). Employing the unemployed of Marienthal.
- Jahoda, M., Lazarsfeld, P. and Zeisel, H. (1933). *Marienthal: The Sociography of an Unemployed Community*.
- Singer, P. (1975). *Animal Liberation*. Awad, E. and others (2018). [The Moral Machine experiment](https://www.nature.com/articles/s41586-018-0637-6). *Nature* 563. Sebo, J. (2025). *The Moral Circle*. Turkle, S. (2011). *Alone Together*.
- Fang, C. M. and others (2025). [How AI and human behaviors shape psychosocial effects of extended chatbot use](https://arxiv.org/abs/2503.17473). CNN (2026). [Character.AI and Google agree to settle](https://kvia.com/news/business-technology/cnn-business-consumer/2026/01/07/character-ai-and-google-agree-to-settle-lawsuits-over-teen-mental-health-harms-and-suicides/).
- Shumailov, I. and others (2023). [The curse of recursion](https://arxiv.org/abs/2305.17493). Newton, C. (2016). [Speak, memory](https://www.theverge.com/a/luka-artificial-intelligence-memorial-roman-mazurenko-bot). *The Verge*.
- Leo XIV (2026). [Magnifica Humanitas](https://www.vatican.va/content/leo-xiv/en/encyclicals/documents/20260515-magnifica-humanitas.html). Hongladarom, S. (2020). *The Ethics of AI and Robotics: A Buddhist Viewpoint*. Mhlambi, S. (2020). [From rationality to relationality](https://carrcenter.hks.harvard.edu/publications/rationality-relationality-ubuntu-ethical-and-human-rights-framework-artificial). Lewis, J. E. (ed.) (2020). [Indigenous Protocol and Artificial Intelligence](https://spectrum.library.concordia.ca/id/eprint/986506/). Wong, P.-H. (2012). Dao, harmony and personhood. *Philosophy and Technology* 25. Raquib, A. and others (2022). [Islamic virtue-based ethics for artificial intelligence](https://link.springer.com/article/10.1007/s44163-022-00028-2).
- Piketty, T. (2014). *Capital in the Twenty-First Century*. Karabarbounis, L. and Neiman, B. (2014). [The global decline of the labor share](https://www.nber.org/papers/w19136). Federal Reserve. [Distributional Financial Accounts](https://www.federalreserve.gov/releases/z1/dataviz/dfa/). Rosen, S. (1981). The economics of superstars. *American Economic Review* 71.
- Vivalt, E. and others (2024, revised 2026). [The employment effects of a guaranteed income](https://www.nber.org/papers/w32719). GiveDirectly (2023). [Early findings from the world's largest UBI study](https://www.givedirectly.org/2023-ubi-results/). Finland's Ministry of Social Affairs (2020). [Results of the basic income experiment](https://stm.fi/en/-/perustulokokeilun-tulokset-tyollisyysvaikutukset-vahaisia-toimeentulo-ja-psyykkinen-terveys-koettiin-paremmaksi).
- O'Keefe, C. and others (2020). [The windfall clause](https://arxiv.org/abs/1912.11595). Korinek, A. and Stiglitz, J. (2017). [Artificial intelligence and its implications for income distribution and unemployment](https://www.nber.org/papers/w24174). [Alaska Permanent Fund Dividend](https://pfd.alaska.gov/). [Norges Bank Investment Management](https://www.nbim.no/en/the-fund/). [S. 4825, American A.I. Sovereign Wealth Fund Act](https://www.govinfo.gov/content/pkg/BILLS-119s4825is/xhtml/BILLS-119s4825is.html).
- Goldfarb, A. and Trefler, D. (2018). [AI and international trade](https://www.nber.org/papers/w24254). Baldwin, R. (2019). *The Globotics Upheaval*. Brynjolfsson, E., Hui, X. and Liu, M. (2018). [Does machine translation affect international trade?](https://www.nber.org/papers/w24917) Rodrik, D. (2015). [Premature deindustrialization](https://www.nber.org/papers/w20935).
- Bansal, G. and others (2025). [Magentic Marketplace](https://arxiv.org/abs/2510.25779).
- World Economic Forum (2026). [MC14 in Yaoundé](https://www.weforum.org/stories/2026/04/mc14-yaounde-wto-trade/). *Learning Resources v. Trump* (2026): [Ropes & Gray](https://ropesgray.com/en/insights/alerts/2026/02/supreme-court-strikes-down-ieepa-tariffs-key-takeaways-and-implications-for-importers). Philippine Star (2026). [IT-BPM industry lowers outlook](https://www.philstar.com/metro/2026/07/15/2542137/it-bpm-industry-lowers-outlook).

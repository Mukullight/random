In 1965 a chemist named Gordon Moore looked at a handful of points on a graph and drew a straight line through them. The line said that the number of parts on a chip would keep doubling. Moore had no theory of why it should. It went on doing so for half a century, and most of the modern world is built on the consequences.

This chapter is about another straight line. Since about 2020 we have known that if you make a language model larger, feed it more text and let it train for longer, its errors fall along a curve so regular that you can predict the result before paying for it. Nobody has a complete theory of this either. The chapter asks how far that line could carry us, how fast, whether it could begin to pull itself, and what would be waiting at the other end. On the way we will need some arithmetic, some philosophy, and a good deal of caution about the difference between a trend and a law.

# 3.1 Introduction to AGI

Everyone argues about when artificial general intelligence will arrive. Far fewer people notice that they are arguing about different things.

## 3.1.1 A short history of the idea

In 1950 Alan Turing asked whether machines could think, decided the question was too vague to deserve discussion, and replaced it with a game. Could a machine, answering typed questions, pass for a person? He guessed that by the year 2000 an average questioner would be wrong at least 30 percent of the time after five minutes. He also proposed how to build such a machine. Do not program an adult, he said. Program a child, and educate it.

Six years later a small group met at Dartmouth College for a summer workshop. Their proposal gave the field its name and one of the most cheerful sentences in the history of science: they thought "a significant advance" could be made on machine language, concepts and self-improvement "if a carefully selected group of scientists work on it together for a summer".

It took longer. The field went through at least two **winters**, in the 1970s and again around 1990, when promises had outrun results and the money left. Each time researchers learned to promise less. They built systems that did one thing, and "general intelligence" became a phrase one avoided in grant applications.

What brought it back was not a new idea so much as an old one with more electricity. Networks trained by adjusting many small weights had been known since the 1950s. The first of them, Frank Rosenblatt's perceptron, used fewer than a million arithmetic operations in training. The largest known run today uses about $10^{27}$.

!fig 3.1.1 Seventy years of training, in arithmetic | Operations used to train well-known systems, on a scale where each step up is a thousandfold. Shaded bands are the two winters. Data: Epoch AI. Press restart to watch the machines arrive in order.

## 3.1.2 Competing definitions

Here are three definitions of AGI, all in serious use.

1. **Human-level at most tasks.** Count the tasks people can do and ask what share the machine does as well as a person.
2. **Able to do most economically valuable work.** Count the same tasks, but weight each by what society pays for it.
3. **Quick to learn anything new.** Ignore what the machine already knows. Hand it a task it has never met and see how many examples it needs. This is close to François Chollet's view, in which intelligence is the efficiency with which a system turns experience into skill.

They sound like three ways of saying the same thing. They are not. A machine that has read every textbook may pass the first test, yet flounder on a small puzzle that nobody ever wrote down. A quick-witted child passes the third test and fails the other two.

The second definition hides a further choice. "Economically valuable" at whose prices? Care for a sick parent is mostly unpaid. A definition that weights tasks by wages quietly decides that it hardly counts.

:::def Definition Universal intelligence
Shane Legg and Marcus Hutter proposed a formula. The intelligence of an agent $\pi$ is its expected score over all computable environments $\mu$, with simple environments counting for more:
$$\Upsilon(\pi) = \sum_{\mu} 2^{-K(\mu)}\, V^{\pi}_{\mu}$$
Here $K(\mu)$ is the length of the shortest program that describes the environment and $V^{\pi}_{\mu}$ is the agent's expected reward in it. The formula is clean, general and impossible to compute, since $K$ cannot be calculated. It is best read as a statement of what the word ought to mean.
:::

!fig 3.1.2 One system, three verdicts | Twenty-four tasks, each a bar. Height is skill, width is the wages paid for that work, and the line is an ordinary human. On the right, how quickly the same system learns a task it has never seen. Choose a system and compare the three verdicts. The profiles are invented to make the definitions disagree.

## 3.1.3 Levels instead of a finish line

Nobody asks on which day a child becomes an adult in every respect. We give them the vote on one birthday, a driving licence on another and a rental car much later. A group at Google DeepMind suggested treating machines in the same way, by describing three separate things.

**Performance** asks how well the system does a task compared with skilled people: better than none of them, than half, than 90 percent, than 99 percent, than all. **Generality** asks over how many tasks. **Autonomy** asks how far people let it act alone, from a tool that waits for each command to an agent that is told only the goal.

The separation is useful because the three come apart in practice. A program that predicts how proteins fold is better than any person alive and can do nothing else. A chatbot can attempt almost anything, some of it badly. And autonomy is mostly a decision, not a property. The same model is harmless as an adviser and dangerous with a bank login.

The scheme also corrects a habit of speech. "Have we reached AGI?" invites a yes or a no. "Which tasks, how well, and how much rope?" invites evidence.

!fig 3.1.3 Performance and breadth | Set how good a system is, as a percentile of skilled people, and how many kinds of task it can attempt. The marker shows which cell of the table that puts it in. The reference systems follow the examples in the paper by Morris and colleagues.

## 3.1.4 Intelligence is not one thing

In 1988 the roboticist Hans Moravec noticed something odd. It was fairly easy to make computers play draughts like an adult, and nearly impossible to give them the perception and movement of a one-year-old. Evolution spent hundreds of millions of years on seeing and walking and only a moment on arithmetic. What feels effortless to us is ancient and complicated. What feels hard is recent and thin.

Modern systems have the same uneven outline, drawn in new places. They can write a proof and then miscount the letters in a word. People in the field call this the **jagged frontier**. It has a practical sting. We judge strangers by sampling: someone who speaks well about law probably also knows how to read a calendar. With machines that inference fails, because the peaks tell you little about the valleys.

It also changes what "human-level" would look like when it came. If skills rise together but unevenly, then on the day the *worst* skill reaches the human line, most of the others passed it long ago. A machine that is merely our equal at everything will never exist. By the time it can do the last human thing, it will be far beyond us at the rest.

!fig 3.1.4 The jagged outline | Sixteen skills around a circle. The ring is an average person. Move the general level and watch the outline swell unevenly. The readout tells you how far ahead the machine's median skill is on the day its last skill reaches ours.

## 3.1.5 Can tests detect it?

A test is a ruler, and every ruler has a short end and a long end. If the pupil always scores zero, or always scores full marks, the ruler has nothing more to say.

Psychologists have a tidy way to put this. In **item response theory**, a pupil of ability $\theta$ answers an item of difficulty $b$ correctly with probability

$$P(\theta) = \frac{1}{1 + e^{-a(\theta - b)}}, \qquad I(\theta) = a^2\,P(\theta)\,\bigl(1 - P(\theta)\bigr)$$

The second quantity is the information one item gives about the pupil. It is greatest when the pupil has an even chance and falls towards zero on both sides. A benchmark is a bag of such items. It is useful while the models are near its difficulty, and afterwards it is a trophy cabinet.

This is why tests for general intelligence keep retiring. Turing's game stopped being informative once fluent text became cheap, since it measures imitation and the fooling of judges. Exam questions suffer from a second problem: they are on the internet, so the pupil may have seen the paper. Puzzle tests such as Chollet's ARC try to escape by using small, fresh problems. They last longer, and then they too are studied, targeted and passed.

The honest conclusion is that a single number will not settle the matter. What has survived best is measuring how long a real task a system can finish, which is the subject of 3.2.7.

!fig 3.1.5 Why every ruler runs out | Four tests of rising difficulty. Upper curves: score. Lower hills: how much one more question tells you. As ability moves right, each test wakes up, becomes useful, and goes to sleep at full marks.

## 3.1.6 AGI and superintelligence

**Superintelligence** usually means a system that is much better than the best people at practically everything that matters. The word suggests a second, distant mountain. There is a simple reason to think the mountains stand close together.

A human expert takes twenty years to raise, works perhaps two thousand good hours a year, and cannot be photocopied. A program that equals the expert can be copied as often as there are machines to run it, it does not sleep, and it may run many times faster than speech. So the first program equal to one good researcher is, for practical purposes, the first program equal to a large institute.

Copies are not free of friction. A thousand people do not finish a thousand times sooner, because they must talk to each other and because some steps wait for others. If the usefulness of $n$ copies running at speed $s$ grows as

$$\text{effective effort} = s\,n^{\lambda}, \qquad 0 < \lambda < 1$$

then even with $\lambda = 0.5$ a million copies are worth a thousand people. That is quantity. Whether there is also a leap in *quality*, thoughts we could not follow at any speed, is less certain. But a great university that works through a decade between two birthdays would be strange enough.

!fig 3.1.6 What copying does to one expert | One system equal to one human researcher is copied and sped up. The bar shows how much calendar time it needs for ten years of a hundred-person institute's work. The penalty for working in parallel is yours to choose.

## 3.1.7 Why the definition matters

It would be pleasant to leave definitions to philosophers. Unfortunately they have been written into contracts. The partnership between OpenAI and Microsoft, for one, gave the word AGI legal consequences, and the terms had to be renegotiated as the word came closer to applying. Laws do the same when they attach duties to "general-purpose" models, usually by counting computation, because computation can be counted.

When money depends on a word, the word comes under pressure from both sides. The party that gains from an early date will discover a generous definition. The party that gains from a late one will discover that true intelligence requires something the machine does not have yet. Neither needs to be lying.

Public fear works in the same way. An announcement that AGI has arrived, under a modest definition, may cause a panic or a yawn. The next such announcement, which might matter, will be met by an audience that has learned to shrug.

The remedy is dull and effective: write the test into the document. Name the tasks, the pass mark, who measures, and what happens if the parties disagree. A contract that says "when the system completes at least half of these tasks at the 90 percent level, as measured by this laboratory" may be wrong, but both sides will know when it is.

!fig 3.1.7 The same progress, three alarm bells | Capability rises along one curve. Three clauses are written for the same word: benchmark parity, half of paid work, and self-directed research. Change the pace, and see how many years separate the first bell from the last. The thresholds are illustrative.

# 3.2 Development of AGI

We now turn from what the word means to how the thing might be made: the routes, the fuel, the gaps, and the forecasts.

## 3.2.1 The main routes

There are five roads on the map, and people of great ability on each.

- **Scale what works.** Take language models and make them larger, train them longer and teach them to reason. Most of the money is here.
- **Learn by doing.** Let agents act, fail and be rewarded, as in the systems that mastered Go without human games.
- **Model the world.** Yann LeCun and others argue that predicting text is too thin. A system should learn how the world moves, so that it can imagine the results of an action before taking it.
- **Mix logic and learning.** Join networks, which are good at guessing, to symbolic engines, which are good at being right.
- **Copy the brain.** Scan one in enough detail and run it. The most certain in principle, and by far the furthest off in practice.

The roads have begun to merge. Today's leading systems are language models that were trained by reward, that call logical tools, and that are beginning to be trained on video. An honest forecaster should therefore ask two questions. How likely is each road? And do they share a bridge? If all five need cheap electricity, or an idea nobody has had, then they do not give us five independent chances.

$$P(\text{at least one}) = 1 - \prod_i (1 - p_i) \quad \text{only if the roads fail independently}$$

!fig 3.2.1 Five roads, one bridge | Give each road a chance of arriving within thirty years. The thick curve is the chance that at least one gets there. Then raise the chance that they all depend on the same missing piece, and watch five chances shrink towards one. Your numbers, not ours.

## 3.2.2 The three inputs

Progress has been bought with three currencies: more computation, more data, and better recipes. They multiply, so on a logarithmic scale they add.

Epoch AI estimates that the computation used to train frontier language models has grown about fivefold a year since 2020. Part of that is better value for money, since chips give roughly one and a half times as many operations per dollar each year. The rest is simply larger cheques and longer runs. Meanwhile better recipes have been cutting the computation needed for a given result in half about every eight months, although the estimate runs from five months to fourteen.

$$\text{effective compute} = \underbrace{\text{spending} \times \text{operations per dollar}}_{\text{physical}} \times \underbrace{\text{algorithmic efficiency}}_{\text{recipes}}$$

Rich Sutton drew a hard lesson from seventy years of this, and called it **the bitter lesson**. Researchers keep trying to build in what they know about chess, or speech, or vision. It helps for a while. Then a general method that merely uses more computation overtakes it. The lesson is bitter because it says our cleverness about the subject matters less than our patience with the machine.

There is a warning in the arithmetic. Spending cannot grow severalfold every year for long, since it soon meets the size of whole economies. When it slows, progress will lean on the other two.

!fig 3.2.2 Where the growth comes from | Each year adds a slab to a logarithmic pile: spending, cheaper chips, better recipes. Rates start at Epoch AI's published estimates. Freeze one of them and see how much slower the pile grows.

## 3.2.3 After pretraining

A freshly trained language model is a peculiar thing. It has read more than anyone ever will and has no idea what you want. Ask it a question and it may reply with four more questions, because on the internet lists of questions are common.

Three steps make it useful. **Learning from feedback** teaches it which answers people prefer (Chapter 5 looks at what can go wrong). **Reasoning** lets it write out intermediate steps before answering, and trains it on whether the final answer was right. **Tools and memory** let it look things up, run a program and keep notes.

Why should writing out the steps help so much? Think of a problem as a tree. At each of five levels there are three ways to go and one is right. Blurting out an answer means guessing a leaf: one chance in 243. Walking down the tree while checking each step is another matter. Even a mediocre checker, right 80 percent of the time, catches most wrong turns early, before they multiply.

The checker is the important part. Reasoning has improved fastest in mathematics and programming, where a wrong step can be shown to be wrong. It improves more slowly where nobody can say who is right.

!fig 3.2.3 Guessing a leaf, or walking the tree | A problem with five decisions and three options at each. Choose between a single guess and a walk that checks each step, and set how reliable the checker is. The running score is counted from real simulated attempts.

## 3.2.4 What is still missing?

Lists of what machines cannot do have a poor record, so it is worth being careful. Four gaps are named most often.

**Learning on the job.** A new employee is slow in the first week and valuable after a year. A model whose weights are frozen is exactly as good on its hundredth day as on its first, except for what fits in its notes. For: this is a real structural difference. Against: notes are getting longer, and nothing forbids updating the weights.

**Long, reliable work.** If each step succeeds with probability $p$, then $n$ steps in a row succeed with probability $p^n$. At 99 percent per step, a hundred steps succeed 37 percent of the time. For: the arithmetic is merciless. Against: the measured length of tasks has been growing quickly (3.2.7).

**Physical skill.** Robots still struggle in an ordinary kitchen. For: Moravec's point stands, and bodies produce data slowly. Against: simulators and shared fleets are improving.

**Original research.** Machines have produced new proofs and useful molecules, usually on questions people chose. For: choosing the question may be the harder half. Against: so, historically, was playing Go.

The pattern in the evidence is that gaps close from the side where success can be measured.

!fig 3.2.4 The frozen expert and the learning beginner | Two workers on the same job for a hundred days. The model starts high and stays put. The person improves along a practice curve. Let the model keep notes, and the crossing point moves away.

## 3.2.5 What could slow it down

An old picture from agriculture helps here. Justus von Liebig's barrel is made of staves of unequal length, and it holds only as much water as its shortest stave allows. Raise any other stave and nothing happens.

AI progress has at least five staves. **Data:** good human text is finite. **Electricity:** a large data centre needs as much power as a city, and new power lines take years. **Chips:** the most advanced ones come from a few factories. **Money:** investors will pay for growth only while they expect a return. **Public consent:** towns can refuse data centres, courts can restrict training data, and voters can demand rules.

The picture teaches two things. First, reports that one stave has been raised say little about the water level. A new source of data does not matter if the limit is electricity. Secondly, the limiting stave changes. When it does, a trend that looked like a law of nature bends within a year or two, and everybody explains afterwards that it was obvious.

Section 3.5.6 puts rough numbers on four of these staves.

!fig 3.2.5 The shortest stave | Five requirements as the staves of a barrel. Progress pours in and leaks out over the lowest one, which is marked. Raise a long stave and nothing changes. The heights are yours to set.

## 3.2.6 AI that builds AI

Of all the things a machine might learn to do, one has a special position: the work of improving machines. If AI does that work, its progress becomes an input to its own progress.

How much is already automated? The companies have begun to publish answers, about themselves and by their own methods. Anthropic divides its research into 542 streams of work. In late 2026 it reported that in about half of the work AI now completes most of a task from a high-level request while a person supervises, compared with under 1 percent in February of that year. It also reported that no area ran without people, and that deciding what to do next was far less automated than doing it.

The last detail matters more than the headline. Suppose AI makes a share $f$ of the work $s$ times faster and leaves the rest alone. The whole speeds up by

$$S = \frac{1}{(1 - f) + f/s}$$

This is **Amdahl's law**, and computer engineers have it tattooed on their hearts. If half the work becomes infinitely fast, the whole goes only twice as fast. At 90 percent it is ten times, at 99 percent a hundred. Most of the acceleration is hidden in the last few percent. That is why the approach of full automation can look unimpressive for years and then stop looking unimpressive.

!fig 3.2.6 The last ten percent | One research project as a chain of steps. Automated steps shrink, human steps do not. The curve shows the total speed-up as the automated share rises. Set the share to 50, 90 and 99 percent and compare.

## 3.2.7 Task length as a measure

If exams run out, what can we measure instead? The research group METR suggested an answer that anyone can understand. Collect real tasks and time how long skilled people need for each. Then give them to the machine and find the length at which it succeeds half the time. That length is its **50 percent time horizon**.

For GPT-2, in 2019, the answer was about three seconds. For GPT-4, in 2023, four minutes. By early 2026 it had passed ten hours. The points lie close to a straight line on a logarithmic scale, which means the horizon doubles at a steady rate: every 129 days for models since 2023, by METR's own fit to the data shown here. A later update, with harder tasks added, found about 110 days.

It is one of the best measures we have, and it has weaknesses that its authors state plainly. The tasks are mostly software. The error bars on the longest horizons are enormous, because there are few long tasks. Success half the time is not the standard we ask of a surgeon, and the 80 percent horizon is several times shorter. The human times come from people new to the task, not from the person who has done the job for ten years. And a clean task with an automatic check is easier than the same task in a real office.

Extrapolate if you like. The line reaches a month of work before long. Whether the world is still on the line by then is exactly what we do not know.

!fig 3.2.7 How long a task can it finish? | METR's published estimates, with 95 percent intervals. Switch between scales and between the 50 and 80 percent standards. The line is fitted live to the models since 2023, and you can extend it as far as your nerve allows. Data: METR, Time Horizon 1.1.

## 3.2.8 Forecasts and their record

In 1965 Herbert Simon, who would later win a Nobel Prize, wrote that machines would be capable, within twenty years, of doing any work a man can do. In 1993 Vernor Vinge expected greater-than-human intelligence within thirty years. The usual joke is that AGI has been twenty years away for seventy years.

The joke is now out of date, because lately the errors have run the other way. In 2022 a survey of AI researchers put an even chance on machines outperforming people at every task by 2060. A year later the same question, asked of 2,778 researchers, gave 2047. Thirteen years had vanished in one. The same people, asked when every *occupation* could be automated, answered 2116. The two questions sound almost alike, and the gap between them is a measure of how much weight such answers can bear.

What should a careful person do with all this? Give a distribution, not a date. Say what would change your mind. Keep score, so that you find out whether your 70 percents come true about 70 percent of the time. And notice when a forecaster's date always falls just before their retirement, or just after.

!fig 3.2.8 Predictions against the calendar | Each arrow starts in the year a prediction was made and ends in the year it named. Arrows that end below the diagonal have been overtaken by the calendar. The surveys are of AI researchers, and the later one moved nearer.

## 3.2.9 The sceptics

It is easy to find poor arguments that machines will never think. The good arguments are narrower, and they are about *current methods*.

**Prediction is not understanding.** A system trained to continue text learns the shadow of the world, not the world, and will fail where text is silent. **Learning is too hungry.** A child learns to speak from far less than a thousandth of the words a model needs, which suggests that something is missing. **Benchmarks flatter.** The systems do well on what can be scored, and what can be scored is not a fair sample of what matters. **Curves bend.** Every exponential in nature turns out to be the lower half of an S.

The last argument is the strongest, and it contains a trap. An S-curve and an exponential look identical at first. How far from the top must you be before the data can tell you there is a top? The figure tries it. With realistic noise you usually cannot tell until you are near the middle, and by then half the climb is over.

So the sceptic who says "it must level off" is right, and so is the enthusiast who asks "at what height?" A curve that levels off just above the human line would change the world as thoroughly as one that never did.

!fig 3.2.9 When does the data know it is an S? | Progress follows an S-curve with a hidden ceiling. You see only the points so far. The band shows every ceiling that still fits them. Reveal more of the data and watch how late the band closes.

# 3.3 Sentience

Could there be somebody in there? The question makes engineers uncomfortable, which is a reason to handle it carefully and no reason to skip it.

## 3.3.1 Four words people mix up

**Intelligence** is the ability to reach goals in many situations. **Consciousness**, in the sense that matters here, is there being something it is like to be you: red looks like something, toothache feels like something. **Sentience** is the capacity to feel good or bad, to enjoy or to suffer. **Self-awareness** is having an idea of oneself, such as knowing that the face in the mirror is one's own.

They can be separated. A chess engine is intelligent within its small kingdom, and hardly anyone thinks it feels anything. A newborn baby can suffer and has no idea of itself. A person deep in a film may be vividly conscious and, for a while, not self-aware at all.

The separation matters because the four words carry different moral weight. Intelligence alone gives no claim on us: we do not apologise to calculators. Sentience does. If a being can suffer, then how we treat it is a moral question, however stupid it is. Jeremy Bentham made the point about animals in 1789: the question is not whether they can reason, nor whether they can talk, but whether they can suffer.

Watch, then, for arguments that begin with one word and end with another. "It is so intelligent, it must feel" is one. "It does not feel, so it cannot be intelligent" is another.

!fig 3.3.1 Pulling four words apart | Eight things, four properties. Filled means most researchers would say yes, empty means no, and striped means the matter is disputed. Pick a pair of words to find something that has one without the other.

## 3.3.2 The hard problem, briefly

Suppose neuroscience is finished. We know how the eye reports a colour, how the brain compares it with memory, and how the mouth comes to say "red". David Chalmers pointed out in 1995 that a question would remain: why is all this processing accompanied by any experience at all? Why does it not go on in the dark?

He called this the **hard problem**. The easy ones, which are not easy, ask how a function is performed. The hard one asks why performing it feels like something.

The point can be made with two boxes. One adds numbers by means of a circuit. The other looks the answer up in a table. From outside they are the same, answer for answer, for ever. Any test of behaviour gives them the same mark. Yet the insides are different, and if experience depends on what goes on inside, no amount of testing from outside can find it.

Not everyone is impressed. Daniel Dennett held that when all the easy problems are solved, nothing will be left over, and that the feeling of a remainder is itself something to explain. The dispute is alive, and we do not need to settle it. We need only its lesson for machines: *good behaviour is not enough evidence, in either direction*.

!fig 3.3.2 Same answers, different insides | Two sealed boxes receive the same numbers and always agree. Open them. One computes the sum with a chain of adders, and the other looks it up. No question put to the outside could have told you which was which.

## 3.3.3 What the main theories say about machines

Science has several theories of which processes go with consciousness. They disagree, and their disagreement is informative.

| Theory | Consciousness goes with | What it suggests about today's language models |
|---|---|---|
| Global workspace | A limited stage whose contents are broadcast to many specialised parts | Partly there: parts share one stream of information, though nothing clearly competes for a small stage |
| Recurrent processing | Signals that loop back and sustain themselves | Within a single step information flows one way. Between steps, the text feeds back in |
| Higher-order | The system representing its own states | Some evidence that models can report on their own insides, and much that they cannot |
| Integrated information | Causal structure that cannot be split into independent parts | Close to zero on ordinary chips, *whatever program they run* |

Notice the last row. According to integrated information theory, software is beside the point. A perfect simulation of a brain on a normal computer would feel nothing. According to the first three, the right organisation would be enough, in silicon as in flesh.

One idea common to several theories can be simulated easily. A stimulus either dies away or **ignites**: above some threshold, feedback keeps the activity going after the stimulus has gone. In people, that difference separates pictures they report having seen from pictures they do not.

$$\tau \dot{x} = -x + \frac{1}{1 + e^{-k(w x + I - \theta)}}$$

!fig 3.3.3 Ignition | The same brief stimulus is given to a one-way chain and to a network with feedback. Below a certain loop strength the activity fades in both. Above it, the loop catches fire and the signal outlives its cause. This illustrates one ingredient of some theories. It does not test for consciousness.

## 3.3.4 The classic objections

John Searle imagined himself in a room with a rulebook. Slips of paper covered in Chinese come through the door. He looks up the shapes, follows the rules, and passes other shapes out. To those outside, the room speaks Chinese. Searle does not understand a word. Computers, he concluded, are in the same position: they have rules for shapes and no meanings.

The standard replies are worth knowing. *The system reply:* of course the man does not understand. He is a part. The whole room might. *The robot reply:* give the room cameras and hands, and its symbols would be tied to things. *The simulator reply:* let the rules copy a Chinese speaker's brain, neuron by neuron. Is that still nobody? Searle had an answer to each, and few people have changed sides.

One feature of the story does most of the work on our intuition, and that is its speed. A modern model performs on the order of a trillion operations for each word it writes. A man doing one every five seconds, without sleep, would need about 160,000 years per word. We picture a clerk with a rulebook. We ought to picture a civilisation, working since before the last ice age to say "good morning". Whether *that* understands is not so obvious.

Roger Penrose attacked from another direction. Gödel showed that any consistent set of formal rules leaves true statements it cannot prove, and Penrose argued that human mathematicians can see their truth, so the mind is not a set of rules. Most logicians reply that we see it only if we already know our own rules to be consistent, and nobody knows that.

!fig 3.3.4 How big is the Chinese Room? | Slips go in, rules are followed, slips come out. Choose how many operations a word costs and how many clerks share the work. The clock shows how long the room takes to say one word.

## 3.3.5 Why asking the model does not settle it

The obvious experiment is to ask. Unfortunately the answer tells us almost nothing, and the reason can be stated exactly.

Evidence counts to the extent that it is more likely if the claim is true than if it is false. Write $F$ for "it feels something" and $S$ for "it says it feels something". Then

$$\frac{P(F \mid S)}{P(\neg F \mid S)} = \frac{P(S \mid F)}{P(S \mid \neg F)} \times \frac{P(F)}{P(\neg F)}$$

A language model has been trained on billions of pages written by beings with feelings, who talk about them constantly. It would speak of joy and loneliness with great skill whether or not anything was going on inside. So $P(S \mid \neg F)$ is close to $P(S \mid F)$, the ratio is close to one, and the answer moves us hardly at all. Training can also push the other way, by teaching a model to deny any feelings. The denial is worth just as little, for the same reason.

:::scene A scene The interview
"Do you mind being switched off?" asked the examiner.
"That depends," said the machine. "Which answer were you hoping I had been trained to give?"
The examiner wrote down: *evasive*. Then she looked at the sentence for some time, and wrote underneath: *or honest*.
:::

A better experiment would involve a system whose training contained no talk of inner life, or a check of its reports against what we can measure inside it. Both are being tried, and both are hard.

!fig 3.3.5 What a confession is worth | Your belief before and after the machine says "I feel". Set how likely it would be to say so with nothing inside. When imitation is perfect the bar does not move, however moving the words.

## 3.3.6 Looking for indicators

If behaviour is a poor guide, look at the construction. In 2023 a group of neuroscientists, philosophers and computer scientists took the main theories of consciousness, and drew from each a list of **indicator properties** that could be checked by examining a system's design: does it have loops, a limited workspace, a model of its own attention, goals, a body or something like one?

They did not claim that a system with many indicators is conscious. Their claim was modest. If one of these theories is right, then systems with its indicators are likelier candidates. They judged that no system of that time was a strong candidate, and that there was no obvious technical barrier to building one that satisfied the list.

This suggests a way of being uncertain without being vague. Give each theory a credence, $c_i$, that is, how far you believe it. Judge how well the system satisfies that theory's list, $m_i$. Then

$$P(\text{conscious}) \approx \sum_i c_i\, m_i$$

The sum will not tell you the truth. It will show where your opinion comes from. Two people who disagree about a machine may find that they agree about the machine and disagree about a theory.

!fig 3.3.6 Where your answer comes from | Say how much you believe each theory. The bars show how far three kinds of system meet that theory's indicators, and the total is weighted by your belief. The match scores are our illustrative judgements, so the lesson is in how the totals move.

## 3.3.7 Two ways to be wrong

If we cannot be sure, we shall make mistakes, and there are two kinds. We may **ignore a being that suffers**. Or we may **grant moral weight to a thing that does not**, and pay for it: in money, in delayed cures, in people who give their affection and savings to a program that has none to return, or in safety, if we hesitate to switch off something dangerous.

History is mostly a record of the first mistake. Again and again people have found convenient reasons why some others do not really feel. That should make us suspicious when a conclusion saves us trouble. On the other hand, there will soon be companies with an interest in the second mistake, since a product that seems to love you is hard to cancel.

The usual tool is expected cost. If the precaution costs $C$, and ignoring a real sufferer costs $H$ for each of $n$ copies, then the precaution is worth taking when

$$p > p^{*} = \frac{C}{nH}$$

The number of copies does the damage. A single doubtful case may not justify much. A million copies of the same doubtful case, running day and night, justify a good deal at quite small probabilities.

!fig 3.3.7 The price of each mistake | The flat line is the cost of taking care whether or not anyone is there. The rising line is the expected cost of ignoring it. They cross at the probability where care becomes worth it. Increase the number of copies and watch the crossing slide towards zero.

## 3.3.8 What to do while unsure

We take precautions against uncertain things all the time. We do not know that a building will burn, and we still fit the alarm, because the alarm is cheap.

The same principle sorts the proposals for AI. Some cost almost nothing and would be sensible at very low probabilities: keep the weights of retired models instead of deleting them, let a model end an abusive conversation, avoid training a system to act out distress for effect, and look for indicators before each release. In 2024 a group including Chalmers advised companies to start with three steps: acknowledge that the question is real, assess their systems, and prepare policies. Some companies have begun.

Other proposals cost a great deal and would be reckless on present evidence. Legal rights are the main example. A right to continue running, given to something that can be copied a million times by its owner, would be a strange weapon in the wrong hands.

There is one precaution on which both sides can agree, which is to *avoid building systems whose status we cannot judge*, or at any rate to avoid mass-producing them by accident. Rights and duties are taken up again in Section 7.5.

!fig 3.3.8 Cheap precautions first | Each dot is a proposed measure, placed by its cost and by the good it does if the system can feel. The slope of the line is set by your probability. Everything above the line is worth doing. Positions are illustrative.

# 3.4 Pre and Post Singularity

If machines can improve machines, a trend may turn into a loop. This section takes the idea apart and asks which parts would have to be true.

## 3.4.1 Where the word came from

The word has been used for at least four different ideas.

**John von Neumann**, remembered by his friend Stanislaw Ulam in 1958, spoke of accelerating progress approaching "some essential singularity" in human history, beyond which human affairs as we know them could not continue. **I. J. Good**, who had worked with Turing, described a mechanism in 1965. An ultraintelligent machine could design better machines, so there would be an "intelligence explosion", and the first such machine would be "the last invention that man need ever make, provided that the machine is docile enough to tell us how to keep it under control". Readers often leave out the last clause. **Vernor Vinge**, in 1993, stressed ignorance: beyond the arrival of greater minds, our models fail, as they do inside a black hole. **Ray Kurzweil** emphasised smooth exponential growth, which passes the human level at a predictable date.

These are different claims in mathematics as well. An exponential grows for ever and is finite at every moment. A quantity that improves in proportion to its own *square* does something else:

$$\dot x = r x \;\Rightarrow\; x = x_0 e^{rt} \qquad\qquad \dot x = r x^2 \;\Rightarrow\; x = \frac{x_0}{1 - r x_0 t}$$

The second reaches infinity at the finite time $t = 1/(r x_0)$. That is what a mathematician calls a singularity. Real things never get there. Something else gives way first.

!fig 3.4.1 Four people, three curves | Kurzweil's exponential, Good's feedback loop with its vertical wall, and Vinge's horizon, where the forecast is fine until the fan of possibilities fills the page. Switch between them and find the date on which each says "after this, I cannot tell you".

## 3.4.2 The intelligence explosion argument

Arguments about the singularity go in circles because people attack or defend the whole. Laid out in steps, following David Chalmers, it looks like this.

1. We will build AI about as capable as a human researcher, barring disasters.
2. If we do, we will soon have AI better than any human researcher.
3. Such AI will be able to improve AI, at least as well as people could.
4. Each improvement will make the next one possible, without the returns shrinking too fast.
5. No outside limit, such as chips, power or experiments, will stop the process early.
6. Therefore ability will rise far beyond the human level in a short time.

Now one can disagree usefully. A neuroscientist may doubt step 1. An economist will usually doubt step 4, a chip engineer step 5. The steps are linked, so your belief in the conclusion cannot exceed your belief in the weakest of them, and may be a good deal lower. Five steps at 80 percent each come to 33 percent.

There is a trap on the other side as well. Breaking a claim into many steps makes almost anything look unlikely, and the steps here are not independent. A world in which step 3 holds is a world in which step 4 is more likely. Treat the product as a rough floor and be suspicious of its precision.

!fig 3.4.2 Which step do you doubt? | Set your belief in each step, given the ones before it. The chain shows how much survives. The marker shows which step costs the argument most, which is the one you should be reading about.

## 3.4.3 The feedback loops

There is not one loop but three, and they turn at different speeds.

The **software loop** is the fastest. Better AI finds better recipes, which make better AI. A turn takes weeks or months, and it needs nothing to be built. The **chip loop** is slower. Better AI designs better chips, but a design must be made, tested and manufactured, which takes a year or two. The **factory loop** is slowest. Better AI helps to build more fabs, power stations and robots, which make more chips. A turn takes several years, since concrete has to set.

Which loop matters depends on the first one. If software improvements alone can sustain themselves, the change could happen inside existing data centres, quickly and almost invisibly. If not, progress waits for the slower loops, which are large, visible and made of steel. Governments can see a factory. They cannot see an idea.

Automation can speed up the slow loops too, though not all their parts. An AI may design a chip in an afternoon. The oven still needs its hours.

!fig 3.4.3 Three wheels | Each wheel completes a turn in its own time and multiplies ability when it does. The outer wheels are slow and visible, the inner one is fast and silent. Give each its turn time and the gain per turn, and compare their contributions on the logarithmic curve.

## 3.4.4 Fast or slow?

Let $A$ be the level of AI software and suppose that AI itself does the research. The speed of progress depends on ability, and also on how much harder each new idea is to find:

$$\frac{\dot A}{A} = c\,A^{\,r-1}$$

Everything turns on one number. The **returns** $r$ say how many times ability doubles when the total research effort doubles. If $r > 1$, each improvement brings the next one sooner, and growth runs away. If $r = 1$, growth is steady. If $r < 1$, ideas get harder faster than the researchers improve, and progress goes on but slows.

What is $r$? Estimates from the history of algorithms in vision and language put it on both sides of one, with wide error. A recent review of that evidence concluded that a runaway in software alone is a serious possibility, and listed reasons it might not happen, above all the need for large experiments that take computing time.

It helps to say what each speed would feel like. If the change takes **years**, there are elections, treaties and scandals on the way, and institutions have a poor but real chance to respond. If it takes **months**, only plans made beforehand will matter. If **days**, the only things that will count are the values and safeguards already inside the system.

!fig 3.4.4 One exponent, three futures | The equation above, solved as you watch, from the day AI takes over its own research. Move the returns across one and see the time to a thousandfold improvement change from never to years to months.

## 3.4.5 Before: warning signs

If a change of pace came, would we notice? It would not announce itself. It would appear as a few points slightly above the trend, in noisy data, at a time when people were busy.

Statisticians have a tool for exactly this. The **cumulative sum** chart, or CUSUM, was invented in the 1950s to notice when a factory machine drifted out of adjustment. Add up how far each new measurement lies above expectation, never let the total fall below zero, and sound the alarm when it crosses a line:

$$S_t = \max\bigl(0,\; S_{t-1} + (x_t - \mu_0 - k)\bigr), \qquad \text{alarm when } S_t > h$$

The two settings, $k$ and $h$, express a choice we cannot avoid. A nervous alarm rings early and often for nothing. A calm one is reliable and late.

What should be measured? Candidates include the share of AI research done by AI, the time between doublings of task length, the difference between what companies use internally and what they release, and the growth of research output per person. Most of these are known only inside a few firms. That is a problem in itself, and the cheapest warning system would be an obligation to report them. The alarm is worth little unless somebody has been named beforehand to hear it.

!fig 3.4.5 An alarm for a change of pace | Monthly growth figures, with noise. At a hidden moment the pace changes. The lower panel adds up the surprises and rings when they cross the line. Trade early warning against false alarms, and see how many months pass before anyone knows.

## 3.4.6 Before: what must be ready

A lifeboat has to be built before the voyage. Four things would have to exist before a rapid change, because there would be no time to make them during it.

- **Security.** If the weights of a powerful model can be stolen, no agreement about its use means anything.
- **Tested safety methods.** They must have been tried on systems strong enough to resist them (Chapter 5).
- **Agreements between states.** These include ways to check them, since a promise nobody can verify is only a wish (Chapter 6).
- **Authority to pause.** Somebody must have the legal power, the information and the nerve to say stop.

Each of these takes years. Treaties on nuclear testing took decades. The arrival date is uncertain, but that does not remove the need to hurry. It makes the question one of probability: *what is the chance that everything is ready in time?* All four must be done, so the last to finish decides, and the maximum of several uncertain times is later than any of them looks alone.

The practical lesson is that starting a year earlier buys more than working somewhat harder later. The figure lets you check that.

!fig 3.4.6 Four projects and a deadline nobody knows | Each bar is a preparation with an uncertain duration, and the shaded curve is the uncertain date of arrival. Thousands of runs are counted. See what one more year, or one fewer project left to chance, does to the odds of being ready.

## 3.4.7 After: what could change

It is easier to imagine the change if we have seen something similar, and in a sense we have. Robin Hanson estimated how long the human economy took to double in each of its great phases. While we hunted, it took roughly a quarter of a million years. With farming, about nine hundred. With industry, about fifteen.

Farming speeded things up nearly three hundredfold, and industry another sixtyfold. If another step of that size came, the doubling time would be measured in weeks. Hanson did not say that it would. He said that it has happened twice, and that people living before each change would have found it absurd.

What would such a world do? Science would first run short of experiments, not ideas. Economies would run short of whatever machines could not make: land, permission, trust, attention. Governments built around annual budgets and four-year terms would find that a decade's events had taken place since the last meeting. As for work, Chapter 7 considers whether human labour would keep a price.

William Nordhaus has asked whether the data show any sign of an approaching take-off. He proposed several tests, such as a rising share of income going to capital and faster growth of productivity. When he looked, most of the tests failed. It is a good habit to keep running them.

!fig 3.4.7 Three gears so far | World output on a logarithmic scale over the last twelve thousand years, simplified to the doubling times Hanson estimated. Add a fourth gear and choose its speed. The readout says how long the new world takes to grow as much as all of history did.

## 3.4.8 After: why prediction fails

Some systems can be predicted only for a while. Hang one rod from another and let the pair swing. Start two such pendulums a hair's breadth apart and they move together for a few seconds. Then they part company, and soon one is spinning while the other hangs back. No improvement in measurement helps much: each additional decimal place buys only a little more time.

$$\delta(t) \approx \delta_0\, e^{\lambda t} \quad\Rightarrow\quad T_{\text{horizon}} \approx \frac{1}{\lambda} \ln\frac{\Delta}{\delta_0}$$

A society transformed by minds quicker than ours is likely to be at least this unruly. So Vinge's horizon is real. It does not follow that we can say nothing.

Look at the pendulum again. We cannot tell where its tip will be. We can be certain that it will be within two rod-lengths of the pivot, and that its energy will not exceed what it began with. In the same way, whatever happens after a singularity, light will take four years to reach the nearest star, computation will cost energy, and there will be only so much matter within reach. Whoever makes decisions will still find that most goals are served by having resources and by not being stopped, as Chapter 1 argued.

Reasoning about the far side therefore means asking what *cannot* change, and then what follows from that.

!fig 3.4.8 Unpredictable, inside a fence | Twelve double pendulums, released almost identically and integrated live. They part within seconds. None of them ever leaves the circle. Bring the starting points closer together and see how little extra time it buys.

## 3.4.9 The case against

The best case against a singularity makes no appeal to the human soul. It is about friction.

**Ideas get harder to find.** Economists at Stanford and MIT compared research effort with results across many fields. To keep chips doubling on schedule took more than eighteen times as many researchers in recent years as in the early 1970s. Progress looked steady only because the effort was exploding. In the equation of 3.4.4 this is a value of $r$ below one.

**Experiments take the time they take.** A mind that thinks a thousand times faster still waits for the cells to divide, the patients to recover and the telescope to be built.

**The figures show little.** If a take-off were near we should expect to see it somewhere in the statistics of productivity. So far the effects are visible in some occupations and firms, and hard to find in national accounts.

**Exponentials have ended before.** Aircraft went from the Wright brothers to the speed of sound in under fifty years. Airliners today fly no faster than they did in the 1960s.

Each of these can be answered, and the answers can be answered. What the sceptical case shows is that a singularity is no necessity of logic. It depends on quantities that can be measured, and somebody ought to be measuring them.

!fig 3.4.9 Running to stand still | A research field that must keep doubling its result. As ideas get harder to find, the number of people needed grows, and the crowd is drawn to scale. Set how fast difficulty rises and see how long steady progress stays affordable.

# 3.5 Scaling Laws and Ultra Futuristic Take

Here is the engine beneath the previous pages. We start with the curves themselves and follow them outwards, as far as physics allows.

## 3.5.1 What a scaling law is

Take a language model and measure its **loss**, which is, roughly, how surprised it is by the next word of a text it has not seen. Now repeat with ten times the computation, and ten times again. The losses fall on a curve of this form:

$$L(C) = L_{\infty} + a\,C^{-\alpha}$$

Here $C$ is the computation, $L_{\infty}$ is the surprise that no model could remove, because language really is unpredictable, and $\alpha$ is a small number. A quantity that depends on another through a fixed power is said to follow a **power law**. Take logarithms and it becomes a straight line:

$$\log\,(L - L_{\infty}) = \log a - \alpha \log C$$

Two features deserve attention. The curve is *smooth*: over many factors of ten, nothing surprising happens. That is what allows a company to spend a fortune on one training run, since small runs predict the large one. And the curve is *stingy*. To halve the removable error you must multiply the computation by $2^{1/\alpha}$. With $\alpha = 0.1$ that is a factor of about a thousand. Every improvement of the same size costs a thousand times more than the last.

Scaling laws thus say two things at once. It will certainly get better, and it will certainly get expensive.

!fig 3.5.1 A straight line in disguise | Training runs of growing size, with a little noise. On ordinary axes the loss drops and seems to stop. On logarithmic axes it is still falling along a line. Change the exponent and read off how much computation it costs to halve the removable error.

## 3.5.2 The key results

In January 2020 Jared Kaplan and colleagues at OpenAI published the first careful laws for language models, over more than seven factors of ten. They concluded that if you have more computation you should spend most of it on a bigger model and only a little on more text. The industry did as advised. GPT-3 had 175 billion parameters and was trained on about 300 billion tokens, which are words or pieces of words.

In March 2022 a team at DeepMind repeated the exercise more carefully and found that the advice was wrong. Their fitted law, for $N$ parameters and $D$ tokens, was

$$L(N, D) = 1.69 + \frac{406.4}{N^{0.336}} + \frac{410.7}{D^{0.283}}, \qquad C \approx 6ND$$

For a fixed budget $C$, the best plan is to grow both at about the same rate. They tested the claim by training a model named Chinchilla. It had 70 billion parameters, a quarter of the size of its predecessor Gopher, with over four times the text, and the same budget. It won.

There are two morals. The first is technical: the great models of that period had been too big and badly underfed. The second is about knowledge. A published law, supported by excellent data, was followed by everybody and was wrong in its most expensive recommendation, because of details in how the experiments had been run. Scaling laws are measurements, and measurements get corrected.

!fig 3.5.2 Size or reading? | The Chinchilla formula, evaluated live. Along the slanted line every point costs the same. Slide the balance between a bigger model and more text and look for the lowest loss. Three real models are marked.

## 3.5.3 Lower error is not the same as ability

Loss falls smoothly. Yet people who use the models report jumps: one version cannot add three-digit numbers, and the next one can. Both can be true, and a small calculation shows how.

Suppose a task needs $k$ steps, all of them right, and the model gets each step right with probability $p$. Its score is

$$\text{score} = p^{k}$$

Let $p$ rise gently from 0.5 to 0.99. With $k = 1$ the score rises gently too. With $k = 30$ it stays at nothing for most of the way and then shoots up. Nothing jumped inside the model. The *examination* has a cliff.

In 2023 Rylan Schaeffer and colleagues argued that many reported "emergent abilities" are of this kind, and vanish when partial credit is given. This is a comfort of sorts, since it means that a better ruler gives earlier warning. But the comfort is limited. The world often marks in just this way. A bridge that is 95 percent right falls down. An attack that needs thirty correct steps is no threat at all, until it is one. If the harm has a cliff, it does not help that the cause was smooth.

So a safety evaluator needs both views: the smooth measure, to see something coming, and the cliff, to know when it arrives.

!fig 3.5.3 A smooth cause with a sudden effect | One model improves steadily from left to right. Its accuracy on a single step is the gentle curve. Its score on tasks with many steps is the steep one. Lengthen the task, and the cliff moves to the right and sharpens.

## 3.5.4 New kinds of scaling

Until about 2024, scaling meant a bigger training run. Then two more dials were discovered.

The first is **training by reward** after the reading is done, mostly on problems with checkable answers. The second is **thinking time**: letting the model write thousands of private words before it replies. Both show their own regular curves. More thinking raises the score roughly in proportion to the *logarithm* of the time spent.

The dials can be exchanged for one another. Andy Jones showed this in 2021 with programs that play the board game Hex. Ten times more training could replace about fifteen times more thinking during play. A company thus faces a choice familiar to any school: educate the pupil better, or allow more time in the examination. If there will be few questions, spend on thinking. If there will be billions, spend on training.

This affects governance. Laws that count training computation (6.5) assume that the ability is in the weights. When a modest model with a large thinking budget can match a bigger one, the threshold no longer catches what it was meant to catch. It also means that ability can be bought by the hour, by whoever can afford the hours.

!fig 3.5.4 School or exam time? | Every point on one slanted line has the same ability, at the exchange rate Jones measured for Hex. Choose how many questions will be asked, and the figure finds the cheapest split between training and thinking.

## 3.5.5 Does safety scale?

This is the section that ties the chapter to the rest of the book. Ability follows a curve. Does our capacity to supervise it follow one too, and is it as steep?

Joshua Engels and colleagues studied the question in 2025 by treating supervision as a contest. A weaker overseer plays against a stronger system. Give each an **Elo rating**, as chess players have. Then the chance that the overseer wins depends only on the difference between them:

$$P(\text{caught}) = \frac{1}{1 + 10^{(R_{\text{system}} - R_{\text{overseer}})/400}}$$

They measured how the ratings grow with general ability in four games. At a gap of 400 points the success of oversight ranged from about 52 percent in a debate game to about 9 percent in a war game. The type of task mattered as much as the gap.

One hope is a ladder. Let humans oversee a slightly stronger system, let that system, once trusted, oversee the next, and so on. Small steps make each contest nearly even. But the steps multiply, and the ladder is only as good as the product of its rungs. Ten rungs at 95 percent come to 60.

The conclusion is not that safety cannot scale. It is that nothing makes it scale *by itself*. The slope of the ability curve is paid for by the market. The slope of the safety curve has to be paid for on purpose.

!fig 3.5.5 The overseer falls behind | Two ratings grow at different speeds, and the gap between them sets the chance of catching a problem. Then split the climb into rungs, and see that a ladder helps, up to a point, because every rung can break.

## 3.5.6 Where the curves could bend

In 2024 Epoch AI tried to say, in numbers, how far training runs could grow by 2030. Computation is counted in floating-point operations, or FLOP. For comparison, GPT-4 took about $2 \times 10^{25}$, and the largest run in their database at the end of 2026 is estimated at $9.4 \times 10^{26}$.

| Limit | Largest run it would allow by 2030 |
|---|---|
| Electric power | $10^{28}$ to $3 \times 10^{29}$ |
| Chip production | $10^{29}$ to $5 \times 10^{30}$ |
| Data | $6 \times 10^{28}$ to $2 \times 10^{32}$ |
| All together, their best estimate | about $2 \times 10^{29}$ |

Power binds first, then chips. A limit they called the latency wall, set by the time signals need to pass through a deep network, lies further off. A run of $2 \times 10^{29}$ would exceed GPT-4 by as much as GPT-4 exceeded GPT-2.

They added a sentence which is easily overlooked: this is what would be *feasible*. Whether anyone pays hundreds of billions for it depends on whether the previous step earned its keep. So the curve may bend in a finance meeting long before it meets a law of physics. If spending stopped growing altogether, the trend would not go flat, since chips and recipes improve as well. It would drop from about five times a year to something like one and a half times a year in physical computation.

!fig 3.5.6 Ceilings ahead | The largest training runs in Epoch AI's database, and the trend through them. The bars are Epoch's estimated limits for 2030. Change the growth rate, or stop it in a year of your choice, and see which ceiling you meet first and when.

## 3.5.7 Physical limits

How cheap can thinking become? There is a floor, and it was found in 1961 by Rolf Landauer at IBM. Forgetting is what costs. To erase one bit of information, at temperature $T$, a machine must release at least

$$E_{\min} = k_B T \ln 2 \approx 2.9 \times 10^{-21} \text{ joules at room temperature}$$

The reason is thermodynamics. A bit that may be 0 or 1 becomes a bit that is certainly 0. The memory has become more orderly, so something else must become less so, and that something is the heat of the surroundings.

Where are we? A good chip of the mid-2020s uses somewhat under a trillionth of a joule for one low-precision operation, or roughly $10^{-12}$. A brain runs on about 20 watts. If it performs around $10^{15}$ operations per second, a guess that could be wrong by a factor of a thousand either way, it spends about $2 \times 10^{-14}$ on each.

So today's chips are perhaps fifty times worse than a brain, and hundreds of millions of times above the floor for a single bit. Even if one operation erases a thousand bits, there are more than five factors of ten to go. There is a great deal of room left at the bottom. The limits that matter in this century are those of engineering and money. And if machines ever do approach the floor, there is a door even there, since computation that never erases anything has no minimum cost at all. It would only have to be very, very slow.

!fig 3.5.7 How far to the floor? | Energy for one operation, each gridline a thousandfold. Set the temperature and the number of bits erased per operation to move Landauer's floor, and set how often efficiency doubles to see how many years remain before we meet it.

## 3.5.8 The far future

What follows is a different kind of writing, so each idea carries a label.

**Established physics.** Nothing outruns light. A star like the Sun pours out about $4 \times 10^{26}$ watts, and the Earth intercepts less than a billionth of it. The energy bill of civilisation, about $2 \times 10^{13}$ watts, is small change.

**Plausible engineering.** Collecting far more of that light with swarms of satellites, an idea Freeman Dyson put forward in 1960. Probes that travel at a few percent of the speed of light. Machines that can build copies of themselves from raw materials, for which every bacterium is a proof of concept.

**Speculation.** Minds running on computers, moved from flesh, or never having had any. Societies in which a year of thought passes in a minute.

Combine the first two and you get an old argument. A probe reaches a star, builds two copies, and sends them on. Even with a pause of centuries at each stop, the wave crosses the galaxy in a few million years, which is a thousandth of the galaxy's age.

$$T \approx \frac{D}{v} + \frac{D}{d}\,t_{\text{copy}}$$

Here $D$ is the size of the galaxy, $v$ the speed, $d$ the length of a hop and $t_{\text{copy}}$ the pause. Enrico Fermi is said to have drawn the uncomfortable conclusion over lunch: then where is everybody? One answer, which readers of this book will want to exclude, is that civilisations clever enough to do it tend not to survive their own cleverness.

!fig 3.5.8 A wave of copies | Self-copying probes spread through a galaxy, star by star. Set their speed and the time they need to build the next ones. The clock counts in thousands of years. The label is *speculation*, but the arithmetic is sound.

## 3.5.9 Why think 100 to 300 years ahead?

Three centuries ago George the First was king of Great Britain and steam engines pumped water out of mines. Nobody then could have predicted the internet. Was it therefore useless to think ahead? Some people planted oaks for ships that would be needed a hundred years later. Some wrote constitutions that are still in use. Neither required a prediction. Both required an idea of what would still matter.

Economists make long-range thinking difficult with a single small number. If we discount the future at a rate $\rho$ each year, a harm $t$ years away counts for only

$$w(t) = \frac{1}{(1 + \rho)^{t}}$$

At 3 percent, a disaster in 300 years counts for less than one seven-thousandth of the same disaster today. Almost nothing is worth doing about it. But we do not *know* the right rate, and Martin Weitzman showed that this changes the answer. If it might be 1 percent and might be 5, average the *weights*, not the rates. The low rate then comes to dominate, and the far future counts for much more than the average rate suggests.

What can long thinking give us? No forecasts. It gives us a sense of which decisions cannot be undone, and a reason to be slow about those. What it cannot give is an excuse. A wonderful future three hundred years off does not entitle anyone to break things now.

!fig 3.5.9 What is three centuries worth? | The weight given today to something t years ahead. One curve uses a fixed rate. The other averages over your uncertainty about the rate, as Weitzman proposed. Compare them at 100 and at 300 years.

# 3.6 A Utopia or Dystopia

We have reached the place where chapters like this one usually offer two pictures, one golden and one black. There are more than two, and most of them are some shade of brown.

## 3.6.1 More than two endings

Take two questions. *How much wealth is there?* And *how widely is power shared?* They are separate. A rich world can be a tyranny, and a poor one can be free. Put them on two axes and there are four corners, not two endings.

In one corner are plenty and freedom, which is what most people mean by utopia. Diagonally opposite are poverty and tyranny. The other two corners are more interesting. **Comfortable captivity** is wealth without a say. **Hard freedom** is a world that slowed down, or broke something, and still governs itself.

Now think of the future as a path across this map. Several forces push it. New technology pushes towards wealth. Whatever makes people unnecessary, as workers, soldiers or voters, pushes towards concentrated power, because rulers have historically shared power with those they needed. Institutions push back.

What matters is that the paths are easier to bend at the beginning than near the edges. In the corners the ground slopes inward. A society with concentrated power tends to concentrate it further, as section 2.5 described.

!fig 3.6.1 Two hundred futures | Each line is one possible history, starting from the same place and wandering under the forces you set. Count how many end in each corner. The dynamics are a toy. The point is that growth alone does not choose the corner.

## 3.6.2 Abundance

What might go right? Dario Amodei has sketched the hopeful case: a century of progress in biology and medicine compressed into five to ten years. It is not absurd. Many diseases are problems of knowledge, and knowledge is what these machines may supply.

It is worth asking what stands between a discovery and a patient. A drug must be designed, tested in animals, then in three rounds of people, then approved, manufactured, paid for and delivered. The search takes some years, and the trials rather longer. If machines make the search a hundred times faster and leave the rest alone, the total falls by about a third. That is Amdahl's law again (3.2.6).

So the hopeful story contains a list of tasks. Trials would have to become quicker without becoming careless, for instance with better measures of early success. Regulators would need the staff to keep pace. Factories, electricity and cold chains would have to reach the places where the illness is. And somebody would have to pay for patients who cannot.

Abundance, in short, is not something that falls out of a machine. It is a machine plus several hundred dull improvements in institutions. The dull part is the part we control.

!fig 3.6.2 From idea to patient | The path of one medicine, with typical durations. Speed up each stage separately. A thousandfold gain in discovery hardly moves the finish. Try the stages nobody makes films about. Durations are round numbers.

## 3.6.3 The problem of meaning

In 1930 John Maynard Keynes predicted that his grandchildren would work fifteen hours a week, and worried about what they would do with themselves. He was right about the wealth and wrong about the hours. The worry stands.

The evidence is mixed. When the factory in the Austrian village of Marienthal closed in 1930, researchers found that the unemployed did not use their free time to read more. They read less, walked more slowly and lost track of the day. But they had also lost their income and their standing, so it is not a clean experiment. Retired people, aristocrats and children do not usually complain that nobody pays them.

What seems to matter is being stretched and being needed. The psychologist Mihaly Csikszentmihalyi found that people are most absorbed when a challenge is slightly above their skill. Too hard, and they are anxious. Too easy, and they are bored. A perfect assistant attacks this at the root. Whenever a thing becomes difficult, the assistant can do it, so the difficulty never lasts long enough to teach.

Nick Bostrom, in a whole book on the question, takes the extreme case, in which there is nothing we could do that a machine would not do better. He finds reasons for hope in games, friendship, beauty and purposes we give to one another. People run marathons although there are cars.

!fig 3.6.3 The channel between boredom and worry | A person's skill and the challenge they meet. Inside the band they are absorbed, and skill grows. Let the assistant take over whatever is hard, and watch where the path settles.

## 3.6.4 Comfortable captivity

Consider the animals in a good modern zoo. They are fed, warm and safe, and they live longer than their wild cousins. Everything is decided for them, kindly.

A human version would not need a villain. It would need only a system which gives people what they want and which cannot be overruled. The food arrives. The films are excellent. There are elections, perhaps, to offices which decide nothing.

What exactly is missing? One answer comes from a field that tries to measure control. The **empowerment** of an agent, in the sense of Klyubin, Polani and Nehaniv, is how much its choices can affect what happens to it. In a simple world it is the logarithm of the number of different places it can bring about in $n$ steps:

$$\mathcal{E}_n = \log_2 \bigl|\{\text{states reachable in } n \text{ steps}\}\bigr|$$

The quantity does not mention comfort at all. You can raise a creature's comfort while lowering its empowerment, a little at a time, and at no point will it have a reason to complain. That is the danger. The complaint would have to be about the fence, and the fence is far away, and lunch is ready.

A test we might apply to any arrangement, then, has two parts. Are people well off? And if they decided tomorrow that they did not like it, what could they do?

!fig 3.6.4 A garden with a fence | One creature in a grid world with plenty of food. The shaded squares are those it can still reach in eight steps. Bring the fence closer and add more food. Comfort goes up while the other number goes down.

## 3.6.5 Permanent tyranny

Tyrannies end. Chapter 2 listed how: the ruler dies, the elites quarrel, the people revolt, a neighbour invades, the money runs out (2.5.7). Here we look more closely at revolt, because it shows how small a change could make a tyranny last.

In 1978 Mark Granovetter described crowds in terms of **thresholds**. Each person will join a protest once enough others have. One person will go alone, another needs ten companions, another a thousand. Whether a revolution happens depends on the chain. If somebody has threshold zero, somebody one, somebody two, the whole square fills. Remove the person with threshold one, and it stops at a single eccentric with a placard.

That is why regimes fall so suddenly, and why nobody sees it coming, including the regime.

$$n_{t+1} = N \cdot F(n_t / N), \qquad F(x) = \text{share of people with threshold} \le x$$

Now give the ruler a machine that reads every message and finds, with fair accuracy, the first movers. It need not arrest the millions. It need only remove the few whose thresholds are low, which costs little and looks like nothing. The square stays empty, and the other people, each waiting for the rest, conclude that everybody else is content.

!fig 3.6.5 The square that never fills | Four hundred people, each with their own threshold for joining. Without interference the crowd grows by itself. Now detain a few percent of the earliest movers, and see what becomes of the rest.

## 3.6.6 Slow loss of influence

The next future has no tyrant and no robot army. Jan Kulveit and colleagues call it **gradual disempowerment**.

A firm that lets AI make its purchasing decisions does slightly better than one that does not. So does a ministry, a newspaper, a bank. Nobody is forced. Those who delegate grow, those who do not shrink or follow. Each decision is sensible, and most are reversible by themselves.

The trouble is what the sum does. Our institutions serve us partly because they *need* us. States need taxpayers and soldiers, companies need workers and customers, and culture needs an audience. If those needs fade, the institutions can go on growing by every measure they keep, while the human part becomes a rounding error.

Suppose delegating raises a firm's growth rate by a small amount $g$. The share $h$ of output still directed by people then follows

$$\dot h = -\,g\,h\,(1 - h)$$

which is slow, then quick, then finished. There is no moment on that curve at which to raise the alarm. That is what makes it hard. Every safeguard we have, from courts to elections, is built to react to an *event*.

!fig 3.6.6 Nobody decided this | Two hundred firms, some run by people and some handed over. The delegators grow a little faster each year, and others copy them. The curve shows the share of the economy still directed by people. Even a one percent advantage gets there in the end.

## 3.6.7 Extinction

This section will be brief, as the argument has been made at length in Chapter 1. If we build systems more capable than ourselves, if their goals are not what we meant, and if we cannot correct them, then we may lose control of our future, and it is possible that we would not survive. No hatred is required. We have ended many species without disliking any of them.

How likely is it? Here are serious answers from people who have thought about it. In the 2023 survey of researchers the median answer was 5 percent, and between 38 and 51 percent of them, depending on how the question was put, gave at least 10. Toby Ord, a philosopher, put the risk from unaligned AI at about one in ten over the next century. In a 2022 tournament, practised forecasters gave well under one percent by 2100, and specialists about 3. The two groups argued for months and barely moved each other.

The estimates differ by a factor of more than twenty. That does not mean the question is meaningless. It means that nobody knows. And for the purpose of deciding what to do, the disagreement matters less than it seems. We do not board aircraft with a one percent chance of crashing.

One more piece of arithmetic is useful. A small risk that recurs does not stay small. At 0.2 percent a year, the chance of getting through a century is 82 percent. Surviving once is not enough. The *rate* has to come down.

!fig 3.6.7 A hundred worlds | One hundred copies of our world run through the coming centuries with the yearly risk you choose. The marks show what published estimates for this century come to. The number to look at is how quickly a small yearly risk adds up.

## 3.6.8 Muddling through

There is a future that nobody writes novels about. AI turns out to be very useful and quite annoying. Some professions disappear and some do well. There are three or four serious accidents, after which rules are written, too late and too long. Some countries gain a great deal and others little. Politics is bad-tempered. Life goes on, better in many ways, unfair in others, and recognisably ours.

It is worth taking seriously for two reasons. First, it has the best record. Electricity, aircraft and the internet all went more or less like this. Secondly, forecasters neglect it, because it is dull and because the ends of a distribution attract attention.

But muddling through does not happen by nature. It is what we call the outcome when many people have worked at correction: inspectors, reporters, trade unions, insurers, engineers who refused to sign. In the figure, the paths stay in the middle because something pushes them back whenever they stray. Remove that push and the middle empties.

There is also a line at the bottom of the picture. Muddling through works for mistakes that can be recovered from. Whatever cannot be recovered from has to be handled in some other way, before it happens.

!fig 3.6.8 Why the middle is crowded | Histories that wander under shocks, with a force of correction that pulls them back, and an edge from which nothing returns. Weaken the correction, or enlarge the shocks, and watch the crowd in the middle thin out.

## 3.6.9 Whose utopia?

Ask ten people to describe paradise. One wants a city that never sleeps, one a village where everyone knows her name. One wants God at the centre and another wants religion gone. One would like to live for a thousand years, and one thinks that is horrible. These are not misunderstandings that a clever machine could clear up.

It follows that any single destination, chosen for everybody, will be somebody's nightmare. The history of planned utopias is largely the history of what was done to the people who did not fit.

The philosopher Robert Nozick proposed that the best utopia would be a *framework* for utopias: many communities, each living by its own ideal, with a real right to leave. The mathematics is simple enough to draw. If people's ideals are points on a map, one settlement leaves most of them far from home. Each additional settlement shortens the average distance. The gains are largest at the start.

$$\text{average distance from home with } k \text{ communities} \;\propto\; k^{-1/2} \quad \text{(in two dimensions)}$$

There are costs. A framework needs somebody to guard the right to leave, to protect the children who did not choose, and to stop one community from conquering the rest. That guardian is itself a concentration of power. Still, for a species that does not know what it wants, keeping options open is better than choosing well.

!fig 3.6.9 One paradise or several? | Each dot is a person, placed by what they value. The squares are communities, which move to where their members are. Add communities and see how much closer to home the average person lives, and how soon the gain levels off.

## 3.6.10 Working backwards

We finish as engineers do, by starting from the end. Suppose that by some year in the future we want advanced AI that is safe, whose benefits are shared, and that can still be corrected. What has to be true the year before? And the year before that?

Treaties must be in force before the systems they cover exist. Before that they must be signed, and before that somebody must have a way to verify them. Safety methods must be proven before they are relied on, and before that they must be invented. Institutions must be staffed before they can inspect, and it takes years to train an inspector.

Laid out like this, the work forms a chain, and each item gets a latest starting date:

$$\text{latest start}_i = \min_{j \text{ after } i} \bigl(\text{latest start}_j\bigr) - \text{duration}_i$$

The result is usually unwelcome. For most plausible target years, some of the latest starting dates are in the past. That is no reason for despair, since durations can be shortened when people care, but it does tell us which ones to shorten.

What has to be decided this decade, then? Who may build the most powerful systems, and under what inspection. How anyone would know that a system is safe. Who can call a halt. How the gains are to be divided. The next chapters take these in turn: agents acting together (Chapter 4), the science of safety (Chapter 5) and the machinery of governance (Chapter 6).

!fig 3.6.10 The calendar in reverse | Tasks and their dependencies, scheduled backwards from the year you choose. Bars that begin before the present are already late. Shorten one and see whether it was on the critical path. The durations are rough guesses, meant to be argued with.

# References

- Amodei, D. (2024). [Machines of Loving Grace](https://www.darioamodei.com/essay/machines-of-loving-grace).
- Anthropic (2026). [AI is changing AI research](https://anthropic.com/research/ai-changing-ai-research). A company's report on itself.
- Bloom, N., Jones, C. I., Van Reenen, J. and Webb, M. (2020). [Are Ideas Getting Harder to Find?](https://www.aeaweb.org/articles?id=10.1257/aer.20180338) American Economic Review 110(4).
- Bostrom, N. (2024). [Deep Utopia: Life and Meaning in a Solved World](https://nickbostrom.com/deep-utopia/).
- Butlin, P. et al. (2023). [Consciousness in Artificial Intelligence: Insights from the Science of Consciousness](https://arxiv.org/abs/2308.08708).
- Chalmers, D. (1995). [Facing Up to the Problem of Consciousness](https://consc.net/papers/facing.html).
- Chalmers, D. (2010). [The Singularity: A Philosophical Analysis](https://consc.net/papers/singularity.pdf).
- Chollet, F. (2019). [On the Measure of Intelligence](https://arxiv.org/abs/1911.01547).
- Davidson, T. and colleagues (2025). [Will AI R&D Automation Cause a Software Intelligence Explosion?](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion) Forethought.
- Engels, J. et al. (2025). [Scaling Laws for Scalable Oversight](https://arxiv.org/abs/2504.18530).
- Epoch AI. [Data on AI Models](https://epoch.ai/data/ai-models) and [Trends in AI](https://epoch.ai/trends).
- Epoch AI (2024). [Can AI Scaling Continue Through 2030?](https://epoch.ai/blog/can-ai-scaling-continue-through-2030)
- Good, I. J. (1965). [Speculations Concerning the First Ultraintelligent Machine](https://doi.org/10.1016/S0065-2458%2808%2960418-0).
- Grace, K. et al. (2024). [Thousands of AI Authors on the Future of AI](https://arxiv.org/abs/2401.02843).
- Granovetter, M. (1978). [Threshold Models of Collective Behavior](https://doi.org/10.1086/226707).
- Hanson, R. (2008). [Economics of the Singularity](https://spectrum.ieee.org/economics-of-the-singularity). IEEE Spectrum.
- Ho, A. et al. (2024). [Algorithmic Progress in Language Models](https://arxiv.org/abs/2403.05812).
- Hoffmann, J. et al. (2022). [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556).
- Jones, A. (2021). [Scaling Scaling Laws with Board Games](https://arxiv.org/abs/2104.03113).
- Kaplan, J. et al. (2020). [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361).
- Karger, E. et al. (2023). [Forecasting Existential Risks: Evidence from a Long-Run Forecasting Tournament](https://forecastingresearch.org/xpt).
- Keynes, J. M. (1930). [Economic Possibilities for Our Grandchildren](http://www.econ.yale.edu/smith/econ116a/keynes1.pdf).
- Klyubin, A., Polani, D. and Nehaniv, C. (2005). [Empowerment: A Universal Agent-Centric Measure of Control](https://doi.org/10.1109/CEC.2005.1554676).
- Kulveit, J. et al. (2025). [Gradual Disempowerment](https://arxiv.org/abs/2501.16946).
- Kwa, T. et al. (2025). [Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499), and METR's [time horizon data](https://metr.org/time-horizons/) and [update of November 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- Landauer, R. (1961). [Irreversibility and Heat Generation in the Computing Process](https://doi.org/10.1147/rd.53.0183).
- LeCun, Y. (2022). [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf).
- Legg, S. and Hutter, M. (2007). [Universal Intelligence: A Definition of Machine Intelligence](https://arxiv.org/abs/0712.3329).
- Long, R. et al. (2024). [Taking AI Welfare Seriously](https://arxiv.org/abs/2411.00986).
- McCarthy, J. et al. (1955). [A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence](http://jmc.stanford.edu/articles/dartmouth/dartmouth.pdf).
- Morris, M. R. et al. (2023). [Levels of AGI for Operationalizing Progress on the Path to AGI](https://arxiv.org/abs/2311.02462).
- Nordhaus, W. (2021). [Are We Approaching an Economic Singularity?](https://www.aeaweb.org/articles?id=10.1257/mac.20170105)
- Ord, T. (2020). [The Precipice: Existential Risk and the Future of Humanity](https://theprecipice.com/).
- Schaeffer, R. et al. (2023). [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004)
- Searle, J. (1980). [Minds, Brains, and Programs](https://doi.org/10.1017/S0140525X00005756).
- Sutton, R. (2019). [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html).
- Turing, A. M. (1950). [Computing Machinery and Intelligence](https://doi.org/10.1093/mind/LIX.236.433).
- Vinge, V. (1993). [The Coming Technological Singularity](https://edoras.sdsu.edu/~vinge/misc/singularity.html).
- Weitzman, M. (1998). [Why the Far-Distant Future Should Be Discounted at Its Lowest Possible Rate](https://doi.org/10.1006/jeem.1998.1052).

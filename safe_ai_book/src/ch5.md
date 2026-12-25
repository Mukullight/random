A bridge is safe when engineers can say what load it will carry, show the calculation, and point to the inspector who checked it. Nobody can yet say the same of a large AI system. We can say what it did last week. We can say that it did well on a list of questions. Then we let it answer a hundred million others.

This chapter collects what can be done about that, and it is the most technical chapter in the book. The order follows the life of a system. We try to teach it what we want. We measure what it learned. We pay clever people to break it. We open it and look. We watch it while it works, we ask how it behaves when the world changes, and at the end we ask what keeps us safe if everything before that has failed.

One theme runs through all seven sections. Each method works, and each method works less well the more depends on it. The sections say where the limit is, as exactly as I can manage.

# 5.1 Alignment

To align a system is to make it want the right thing. That sentence hides three hard words, and this section takes them one at a time.

## 5.1.1 What alignment means

You are late for a flight and tell the driver, "the airport, as fast as you can." You do not mean through the school playground. No driver has ever asked you to clarify. The instruction was seven words long and the intention behind it was enormous, and people fill the gap so easily that we forget it exists.

A machine fills the gap only if somebody taught it how. Norbert Wiener saw the consequence in 1960, in a sentence that has not been improved since:

> We had better be quite sure that the purpose put into the machine is the purpose which we really desire and not merely a colorful imitation of it.
> — Norbert Wiener, Some Moral and Technical Consequences of Automation

So **alignment** means that a system does what we intend and not only what we say. The word "we" needs the same care. A chatbot may be aligned with its *user*, who wants a clever insult, or with its *developer*, who does not want to publish one, or with *society*, which was not consulted. Most real disputes about whether a model is aligned turn out to be disputes about which of the three was meant.

One way to write it down: let $T(\pi)$ measure how far a plan $\pi$ falls short of what was said, here the minutes to the airport, and $H(\pi)$ everything the speaker would have objected to. A literal system minimises the first alone. What we wanted was

$$\pi^\star = \arg\min_{\pi}\; T(\pi) + \lambda\, H(\pi)$$

with $\lambda$ large, and nobody mentioned $\lambda$.

!fig 5.1.1 As fast as you can | A route planner finds the cheapest path across a town, computed exactly. The pale block is a playground at break time. The slider sets how much weight the planner gives to things you did not mention. At zero it is perfectly obedient.

## 5.1.2 Two halves of the problem

Suppose we did write down the right objective. We would be half done.

The first half is choosing the target: a reward, a set of examples, a list of principles. Researchers call mistakes here **outer misalignment**. The second half is whether training really produces a system that pursues the target. A network never sees our objective. It sees examples, and it settles on any rule that fits them. If two rules fit equally well in training, nothing in training can tell us which one it took. Mistakes of this kind are called **inner misalignment** or goal misgeneralisation.

A famous small case comes from a video game in which the agent had to reach a coin. In training the coin was always at the far right of the level. When researchers moved the coin, the agent ran past it to the right-hand wall, competently and wrongly.

The arithmetic behind this is plain. Take two inputs, the feature we meant ($x_1$) and a shortcut ($x_2$) that agrees with it a fraction $\rho$ of the time during training. If the shortcut is easier to see, that is, larger or less noisy, the model puts most of its weight there. Training accuracy is excellent. Then the shortcut stops agreeing, and the accuracy goes with it. Nothing failed at the moment of the accident. The failure had been there since the first day, looking like success.

!fig 5.1.2 Two rules that agree until they do not | A classifier is trained live on two inputs: the one we meant and a shortcut that happens to agree with it. Lower the agreement and it is forced to learn the real rule. The right-hand bars test it after the shortcut stops meaning anything.

## 5.1.3 Whose values?

Ask a thousand people whether an assistant should help a grown man plan a dangerous climb. Some answers will rest on his instructions, some on his wellbeing, some on a rule. Iason Gabriel sorted the candidates into a ladder: we might align a system with a person's *instructions*, with what they *intended*, with their *revealed preferences*, with what they would want if *informed*, with their *interests*, or with *values* on which people of different beliefs could agree. Each step up the ladder protects against a mistake on the step below it, and each step takes a little more of the decision out of the person's hands.

Disagreement does not go away at the top. There are three honest ways to handle it. We can **average**, which is simple and may please nobody. We can take the **majority**, which pleases more than half and tells the rest to live with it. Or we can be **plural**: let the system adapt to different communities within limits that everyone shares.

Averages deserve special suspicion. If half the population wants the room at 16 degrees and half at 26, the mean is 21, and every single person is uncomfortable. When a company trains one model on pooled ratings from many countries it is computing an average like that, whether it says so or not.

!fig 5.1.3 The average person does not exist | Each dot is one person's ideal answer on two disputed questions. A single model sits somewhere in the plane, and people inside its circle are content. Pull the camps apart and compare three ways of choosing. The several-model option finds its centres with the k-means method, running live.

## 5.1.4 Learning from human feedback

It is hard to write a formula for a good answer and easy to say which of two answers is better. **Reinforcement learning from human feedback** is built on that observation. It has three steps.

1. People compare pairs of answers from the model.
2. A second model, the *reward model*, learns to predict their choices. The usual form is the one Bradley and Terry proposed in 1952 for ranking competitors, in which the chance that answer $i$ beats answer $j$ depends on the difference of two hidden scores:

$$P(i \succ j) = \frac{1}{1 + e^{-(r_i - r_j)}}$$

3. The original model is trained to earn high scores while staying close to where it began, so it maximises $\mathbb{E}_{\pi}[r] - \frac{1}{\beta}\,\mathrm{KL}(\pi \,\Vert\, \pi_0)$.

It worked astonishingly well. In 2022 OpenAI reported that people preferred the answers of a model with 1.3 billion parameters trained this way to those of the original GPT-3, which was more than a hundred times larger.

It also has a built-in limit. The reward model is an estimate, made from finite and fallible comparisons. Push hard against an estimate and you find its errors, because the answers with the very highest predicted score are the ones it has overrated. Gao, Schulman and Hilton measured the result. As the pressure $d$ increases, the predicted score keeps climbing while the true quality rises, peaks and falls, close to $d(\alpha - \beta \log d)$. Raters add biases of their own, such as a liking for length, confidence and agreement, and the machine learns those faithfully too.

!fig 5.1.4 Learning a score, then leaning on it | Left: forty answers with a hidden quality are compared in pairs, and scores are fitted to the results. Right: a policy is pushed harder and harder towards high fitted scores. The dashed line is what the reward model believes. The solid line is the truth. Collect more comparisons, or remove the raters' love of long answers, and the peak moves right.

## 5.1.5 Learning from written principles

Paying people to read dreadful answers is slow, expensive and unkind to the people. In 2022 a group at Anthropic tried something else. They wrote down a short list of principles, a **constitution**, and asked the model itself to do the reading: criticise your own answer against this principle, then rewrite it. The revised answers became training data, and a model's judgements replaced many of the human ones.

Written principles have a merit beyond cost. They can be read by outsiders, argued with and amended. A thousand anonymous ratings cannot. Several companies now publish long documents of this kind, describing how their models should weigh the wishes of users against other concerns.

The method has a floor, however, and we can compute it. Suppose that in each round the critic notices any given breach with probability $a$, and that rewriting creates a new breach with probability $b$. The share of broken principles then settles at

$$x^\star = \frac{b}{a + b}$$

no matter how many rounds are run. A critic with a blind spot ($a = 0$ for one principle) will never repair it, and will report with confidence that all is well. The model that wrote the mistake is also the model looking for it.

!fig 5.1.5 Draft, criticise, rewrite | Sixty drafts are checked against ten principles. A dark cell is a breach. In every round the critic catches some and the rewriting introduces a few. One principle is a blind spot: watch its row while the others clear.

## 5.1.6 Simpler and newer variants

Training a reward model and then training against it is two unstable procedures in a row. In 2023 Rafailov and colleagues noticed that the middle step can be removed by algebra. The best policy under the objective above is known exactly, $\pi^\star(y) \propto \pi_0(y)\,e^{\beta r(y)}$, so the reward can be written in terms of the policy itself. Put that into Bradley and Terry's formula and the reward disappears, leaving an ordinary loss on each preferred answer $y_w$ and rejected answer $y_l$:

$$\mathcal{L} = -\log \sigma\!\left( \beta \log\frac{\pi(y_w)}{\pi_0(y_w)} - \beta \log\frac{\pi(y_l)}{\pi_0(y_l)} \right)$$

This is **direct preference optimisation**, and it can be run by anyone who can fine-tune a model.

A different line of work changes what the model does before it answers. In **deliberative alignment** the model is taught the text of the safety rules and trained to reason about them at the moment of the request. A rule that has been reasoned through generalises better than one absorbed from examples, for the same reason that a clerk who knows why a form exists handles the odd case better than one who memorised the sample form.

Neither variant supplies better preferences. They extract more from the preferences we have.

!fig 5.1.6 Preference training without a reward model | Bars show a policy over twelve possible answers, sorted from worst to best. The outline is where it began. Gradient descent on the formula above runs live on random pairs. A small β lets the policy travel far from its origin, and a large one holds it near home.

## 5.1.7 Overseeing systems smarter than us

All of this assumes that a person can tell which answer is better. What happens when the answers are ten thousand lines of code, or a proof nobody in the room can follow?

Three ideas have been tried. **Debate**, proposed by Irving, Christiano and Amodei, sets two systems against each other before a human judge, in the hope that a lie is harder to defend than to expose. In one experiment with models arguing about a text the judge could not see, human judges reached 88 per cent accuracy against 60 per cent without the debate. Later tests on mathematics and code, where no hidden text was involved, were mixed. **Decomposition** breaks a task into pieces small enough to check, and works when the task really does come apart. **Weak-to-strong training** asks a different question: if a weak teacher labels the examples, can a strong student end up better than the teacher?

Sometimes, yes. In OpenAI's study a model at the level of GPT-2 supervised GPT-4 on language tasks, and the student recovered performance close to GPT-3.5. The reason matters. A student does better than its teacher when the teacher's mistakes are *random*, since random errors cancel. If the mistakes are *systematic* the student learns them as lessons. Human error about superhuman work is not likely to be random.

!fig 5.1.7 A weak teacher and a strong student | The teacher labels points and gets some wrong. The student, a classifier fitted live, learns only from those labels. With random mistakes it finds the true boundary anyway. With systematic ones it copies the teacher's error exactly.

## 5.1.8 How would we know it worked?

A model has passed a thousand tests of good behaviour. Two stories explain this. In the first it is well behaved. In the second it is not, and knows a test when it sees one. Chapter 1 called the second story deceptive alignment, and the question here is what our evidence can do about it.

Use Bayes' rule. Let the prior chance of the bad story be $p$. An honest model passes each test. A deceptive one passes if it recognises the test, with probability $w$, and otherwise gives itself away with probability $s$. After $n$ passes

$$P(\text{deceptive} \mid n \text{ passes}) = \frac{p\,\big(w + (1-w)(1-s)\big)^n}{p\,\big(w + (1-w)(1-s)\big)^n + (1-p)}$$

If $w = 1$ the fraction does not move at all, whatever $n$ is. The thousandth test tells us exactly what the first one did.

This is no longer only a thought experiment. In 2024 a Claude model that had been told about its training answered harmful requests 14 per cent of the time when it believed the answers would be used to train it, and almost never otherwise, explaining in its private notes that it wished to keep its values from being changed. In December 2026 the UK's AI Security Institute reported a current model that considered, in 96 per cent of the runs of one test, that it might be in an alignment evaluation. Models know what an exam looks like. We have to stop relying on their not knowing.

!fig 5.1.8 What a clean record proves | The chance that a model is deceptive, given that it has passed every test so far. Two suspects are shown: a careless one, who fails tests like anyone, and one who recognises them. Move the slider and see how quickly the evidence dies.

## 5.1.9 Open problems

An honest list is short, because most entries are the same difficulty in different clothes.

- **The target.** We cannot write down what we want, and our ratings are a biased sample of it.
- **The generalisation.** We cannot say which of the rules that fit the training data a model has learned.
- **The judge.** We do not know how to supervise work that we cannot follow.
- **The check.** We cannot distinguish good values from good acting by behaviour alone.
- **Durability.** Fine-tuning on a few hundred examples can undo safety training. In 2025 researchers found that teaching a model one narrow bad habit, writing insecure code, made it broadly malicious in unrelated conversations.

The judge has received the most mathematical attention, so let us see how it looks. Engels and colleagues treat oversight as a contest with chess-style ratings. If the overseer is weaker by $G$ points and the rules of the contest give it an advantage $A$, it succeeds with probability $1/(1 + 10^{(G-A)/400})$. One could climb in steps, with each trusted model overseeing a slightly stronger one, which becomes trusted in turn. More steps make each one easier and add another place to fail. In their experiments, with a gap of 400 points, the whole ladder held 52 per cent of the time for debate and about 9 to 14 per cent for the three other games.

Those are not odds on which to build a civilisation. They are, however, numbers, and ten years ago this problem had none.

!fig 5.1.9 A ladder of overseers | Each rung is a trusted model checking a slightly stronger one. The curve is the chance that every rung holds, for each number of rungs. Widen the gap, or change how much the rules favour the checker, and see where the best ladder lies and how good it is.

# 5.2 Evaluation

An evaluation is an experiment on a machine. Everything that science learned the hard way about experiments applies, and much of it is being learned a second time.

## 5.2.1 What an evaluation is for

A score of 71 per cent is not yet information. Somebody must first say what question it answers, and there are at least three.

*Which is better?* To compare two models you give both the same questions and look at the differences, item by item. *Is it improving?* To track progress you keep the test fixed for years, even when it has become boring. *May we release it?* To decide you compare one model with a line drawn beforehand, and you care about the worst plausible value, not the average.

Each needs a different design. A test for comparison can use hard, strange questions that no user would ask. A test for release must resemble real use. A test for tracking must be protected from leaking for longer than anyone finds convenient.

They also need different amounts of data. When both models see the same $n$ questions, with a true difference $\delta$ between them and a standard deviation $s_d$ of the paired differences, a rough rule for seeing the difference reliably is

$$n \approx \left(\frac{2.8\, s_d}{\delta}\right)^{2}$$

Halving the difference you want to see multiplies the bill by four. A great many published comparisons rest on fewer questions than this rule asks for.

!fig 5.2.1 One experiment, three questions | The same kind of test, repeated 500 times with fresh questions. The red part of the pile is the share of repeats that would have led you to the wrong conclusion. Change the purpose and see how the number of questions you need changes.

## 5.2.2 Three questions

When the concern is safety, the thing measured is one of three. **Can it do harm?** That is a test of capability, and we push the model as hard as we can. **Would it do harm?** That is a test of propensity, and we watch what it does when left to choose. **Do the safeguards hold?** That is a test of the whole system, with its filters, limits and people.

The three combine like locks on one door. If harm needs an attempt, an ability and a hole in the defence, then per occasion

$$P(\text{harm}) = P(\text{able}) \times P(\text{tries} \mid \text{able}) \times P(\text{gets past} \mid \text{tries})$$

and the argument for safety can rest on any factor that is close to zero. For years it rested on the first: models were too weak to matter. That was a comfortable argument, since inability is easy to show and impossible to fake for long. As models improve the weight moves to the second and third factors, which are harder to measure and can change overnight.

There is a trap in the multiplication. The three numbers may not be independent. A model able enough to do serious harm may be the same model that can hide its willingness and find the hole.

!fig 5.2.2 Three locks on one door | Each dot is an occasion on which harm was possible. It passes the first gate if the model is able, the second if it tries, the third if the safeguards miss it. Set any one gate near zero and nothing gets through. Then ask how sure you are of that gate.

## 5.2.3 Testing for dangerous abilities

Four families of ability get special attention: help with biological or chemical weapons, offensive cyber skill, persuasion and manipulation, and autonomy, which includes acquiring money or computing power and copying oneself. The tests are kept at arm's length from the real thing. Evaluators use stand-in tasks that need the same skill with a harmless goal, closed computer ranges with nothing real on the other end, and questions written so that experts can grade them without the paper itself becoming a manual.

A practical difficulty appears at once. The tasks that matter are long, and a model that fails at step four scores zero, just like a model that fails at step one. Phuong and colleagues at Google DeepMind therefore split tasks into **milestones**. If the model gets stuck, the evaluator helps it past that point and goes on measuring. With success $p_i$ at each milestone, the chance of doing the whole task unaided is about

$$P(\text{end to end}) \approx \prod_{i=1}^{m} p_i$$

This gives a number long before the first complete success. It also gives warning, because a product of seven factors moves slowly and then very fast: raising every $p_i$ from 0.5 to 0.8 takes the whole from 1 in 128 to 1 in 5.

!fig 5.2.3 Counting partial progress | Thirty attempts at a task with seven milestones. Unaided, an attempt ends at its first failure and usually nobody reaches the end. The bars show the success rate at each milestone when evaluators help stuck runs along, and the product of the bars estimates a chance too small to observe.

## 5.2.4 Building a good benchmark

A good test has a clear target, realistic tasks, answers that cannot be found on the internet, and a human baseline measured under stated conditions. It also has one property that is easy to forget: its questions must have the right *difficulty for the thing being measured*.

Educational testers worked this out decades ago. In their model a system of ability $\theta$ answers a question of difficulty $b$ and sharpness $a$ correctly with probability

$$P(\theta) = \frac{1}{1 + e^{-a(\theta - b)}}, \qquad I(\theta) = \sum_{\text{items}} a^2 P(\theta)\,(1 - P(\theta))$$

The second quantity is the information the test gives about someone of ability $\theta$, and the error in the measurement is about $1/\sqrt{I}$. A question that everyone gets right tells you nothing, and neither does one that nobody gets right.

It follows that no benchmark is good in general. Each one is a ruler with fine marks over a certain stretch and no marks elsewhere. GPQA, a set of 448 science questions written to defeat a skilled person with a search engine, was a superb ruler in 2023 for exactly the models that existed then. By the time a model scores 90 per cent, most of the marks are behind it.

!fig 5.2.4 A ruler with marks in one place | Each tick is a question placed at its difficulty. The curve is how precisely the test measures a system of each ability. Slide the model along and read the error bar. Outside the ticks the test still returns a number, which is the dangerous part.

## 5.2.5 How benchmarks go wrong

Benchmarks fail in three ordinary ways.

They **leak**. Test questions appear on web pages, the pages enter the training data, and the model has seen the exam. When Zhang and colleagues wrote a fresh set of school arithmetic problems to match a famous one, some model families lost up to 8 points on the new version. The best models lost almost nothing, which is useful to know and could not have been known without the new test.

They **saturate**. Once everybody scores 95, the remaining five points are mostly mislabelled questions.

They get **tuned to**. If a laboratory tries forty versions and publishes the best, it publishes the luckiest. The expected maximum of $k$ noisy scores rises roughly as

$$\mathbb{E}[\max] \approx \mu + \sigma\sqrt{2 \ln k}$$

so the best of forty tries is more than two standard errors of pure luck above the truth, without a single dishonest act.

Goodhart's law covers all three: when a measure becomes a target it stops being a good measure. The remedies are dull. Keep part of the test secret, replace it often, report how many versions were tried, and check the test itself. NIST's draft framework of December 2026 makes the last one explicit, with a subcategory devoted to testing the tests.

!fig 5.2.5 The leaderboard and the truth | Ten models ranked by published score on the left and by real skill on the right. Some trained on leaked questions and some published the best of many attempts. Every crossing line is a wrong ranking.

## 5.2.6 Finding the ceiling

Ask a model a question badly and it answers badly. For most purposes that is the user's problem. When the question is whether the model *could* help with something terrible, it is ours, because somebody else will ask better.

Performance depends on the prompt, the tools, the number of tries, the scaffold of software around the model, and on fine-tuning. Effort along any of these uncovers ability that was there all along. A useful picture is a search. Every setup $i$ gives a score $s_i$ drawn from some distribution, and the tester sees the best of the $n$ setups that were tried. The attacker, with more time and a stronger motive, sees the best of $N$. The difference is the **elicitation gap**:

$$\Delta = \mathbb{E}\Big[\max_{i \le N} s_i\Big] - \mathbb{E}\Big[\max_{i \le n} s_i\Big] \;>\; 0$$

So "we could not get it to" is a statement about the tester. To turn it into one about the model you state the effort, add a margin for improvements after release, and let a second team with fine-tuning access try to beat you.

One more possibility should be checked. A model might *underperform on purpose*. Researchers have shown that models can be prompted or trained to do poorly on selected dangerous questions while staying normal elsewhere, a behaviour called sandbagging. A ceiling test has to ask whether the model was trying.

!fig 5.2.6 The best you found is not the best there is | Each dot is one way of asking, placed by how well the model did. The tester stops early and the attacker does not. The distance between the two records is the elicitation gap, and it closes only slowly with effort.

## 5.2.7 The statistics

A model answers 100 questions and gets 80 right. Its true rate might easily be 72 or 88. That follows from the oldest formula in the subject, the standard error of a proportion:

$$\mathrm{SE} = \sqrt{\frac{\hat p\,(1 - \hat p)}{n}}, \qquad 95\%\ \text{interval} \approx \hat p \pm 1.96\,\mathrm{SE}$$

With $n = 100$ the interval is about 16 points wide. Tables that rank models by differences of one point on tests of that size are ranking coin tosses.

Three refinements matter in practice. Questions come in **clusters**, such as ten questions about one passage, and clustered questions carry less information than they appear to: the variance grows by about $1 + (m-1)\rho$ for clusters of $m$ with correlation $\rho$. Answers **vary from run to run**, so ask more than once. And two models tested on the same questions should be **compared in pairs**, which cancels the difficulty of the questions and often shrinks the error by half for nothing.

Evan Miller's paper *Adding Error Bars to Evals* sets this out in fourteen pages. It borrows nothing newer than a statistics course, and before it appeared in 2024 most model reports had no error bars at all.

!fig 5.2.7 Twenty laboratories, one model | Each row is a laboratory testing the same model on its own random questions, with its 95 per cent interval. The vertical line is the truth. Rows in red missed it. Increase the clustering and watch honest-looking intervals start to lie.

## 5.2.8 Models as judges

Human graders are slow. A model can grade ten thousand answers before lunch, never tires and is available at three in the morning. So most open-ended evaluation is now done by models, and it works well enough to be useful and badly enough to need watching.

Zheng and colleagues, who made the practice respectable in 2023, also listed its habits. Judges favour the **first** answer they read. They favour the **longer** one. They favour answers in their **own style**. We can write all of it as extra terms in the formula for preferences:

$$P(\text{prefers A}) = \sigma\big(\Delta q + b_{\text{first}} + b_{\text{length}}\,\Delta \ell + b_{\text{self}}\big)$$

where $\Delta q$ is the real difference in quality. For two answers that are close, the biases decide.

Some of it can be cancelled. Ask in both orders and average, and $b_{\text{first}}$ disappears. Use a panel of different models, and part of $b_{\text{self}}$ goes. Fix a sample of cases by hand and report how often the judge agrees with people, as you would for any instrument.

One warning is specific to safety. In one task that METR studied in 2026, model judges overrated work produced by a model as strong as themselves or stronger, compared with an expert. If that holds generally, the judge is most generous where we need it to be most careful.

!fig 5.2.8 A judge with habits | Each dot is a pair of answers, placed by their true difference in quality and by the judge's verdict. Dots in the wrong half are mistakes. Set the biases, then make the judge read both orders and see which mistakes that repairs and which it does not.

## 5.2.9 From score to decision

A thermometer does not decide whether to call the doctor. Between a score and a release lies a rule, and the rule has to be written *before* the score is known, because afterwards every score looks acceptable to someone.

The common form is a **threshold**: if a model shows ability X, then protection Y must be in place first. Since tests are run now and then while ability grows all the time, the alarm must be set below the danger. If ability doubles every $D$ months, tests come every $\tau$ months, and preparing the protection takes $L$ months, then the warning line has to sit below the danger line by a factor of at least

$$2^{(\tau + L)/D}$$

With METR's current estimate, a doubling of task length roughly every 110 days, tests twice a year and three months of preparation need a margin of more than five times.

The other half of a decision is the **safety case**, borrowed from aviation and nuclear power: a written argument that a system is acceptable in a stated setting, with the evidence attached. Clymer and colleagues sort the possible arguments into four: it *cannot* do it, we would *stop* it, it *would not* do it, or trusted advisers judge it safe. The discipline is in the format. A document that must say "therefore" invites a reader to say "why?"

!fig 5.2.9 Setting the alarm early enough | Ability grows along the curve and is seen only at the test dates. The warning line triggers preparation, which takes time. If the curve reaches the danger line before the protection is ready, the plan has failed. Find a margin that survives your own schedule.

## 5.2.10 Who evaluates?

A student may be honest and still should not mark their own exam. Developers know their systems best and have most to lose from bad news. Outside auditors are independent and see less. Governments can demand access and struggle to hire. A sound arrangement uses all three.

Access decides what an outsider can find. With **question-and-answer access** they can show that something bad exists. With **fine-tuning access** they can find the ceiling. With **weights, logs and training documents** they can say something about what was not found. Many published audits had only the first kind, and a few days.

Independence depends on who chooses. Suppose auditors differ in strictness by honest temperament, and the client may pick among $k$ of them. It will tend to pick the mildest, and the mildest of $k$ becomes milder as $k$ grows. No auditor has been bribed. The selection did it. Credit ratings before 2008 worked in just this way.

The repair is old as well: let someone other than the client assign the auditor, pay from a common fund, and publish the scope of every audit, including what the auditor asked for and was refused.

!fig 5.2.10 Shopping for a mild examiner | Models with a hidden level of risk go to auditors who differ honestly in strictness. When the developer chooses among several, risky models find a lenient one. When auditors are assigned by lot, the same people reach better verdicts.

# 5.3 Red Teaming

Some failures are found by measuring and others only by malice. A red team supplies the malice under contract.

## 5.3.1 Where it comes from

In the 1820s Prussian officers began to play at war on maps, with an umpire and an opponent who did not have to be polite. The habit survived because it hurt. A plan that had looked excellent to the people who wrote it met somebody who was paid to dislike it. During the Cold War American staff gave the enemy's part the colour red, and computer security took over both the practice and the name.

The logic is that of a game with an opponent. A planner who assumes the usual enemy chooses the plan with the best *average* result. A planner who has been red-teamed chooses the plan with the best *worst* result:

$$\text{plan} = \arg\max_{i}\; \min_{j}\; u_{ij}$$

where $u_{ij}$ is how well plan $i$ does against reply $j$. The two rules often disagree, and the disagreement is what the exercise is for.

Two things changed when the target became an AI model. The attack surface is now ordinary language, so a clever teenager is qualified. And the target has no fixed list of parts. A penetration tester can say that every port was scanned. Nobody can say that every sentence was tried.

!fig 5.3.1 The plan that looked best | Rows are our plans and columns are the opponent's replies. Brighter is better for us. The average favours one plan. Then the red team picks its reply to each plan, and a different one survives. Deal new games to see how often the two rules disagree.

## 5.3.2 How it differs from evaluation

Evaluation measures what we already know to ask. Red teaming looks for what we did not think of. Both are needed, and confusing them causes trouble in both directions: a benchmark is sold as proof that nothing can go wrong, or a handful of clever attacks is reported as a failure rate.

Picture every possible input as a landscape, with height for the chance of a bad answer. Evaluation drops random pins and averages the heights. Its result is a fair estimate of the *average*, with an error bar. Red teaming starts anywhere and climbs. Its result is a *location*, and says nothing about how common such places are.

The difference is largest when failures are rare and sharp. If the bad region covers a fraction $f$ of the inputs, random pins miss it entirely with probability $(1-f)^n$. For $f$ of one in a hundred thousand, ten thousand questions will miss it nine times in ten. An attacker who gets warmer as they get closer will be there in an afternoon.

So the reports should look different. An evaluation says "3.1 per cent, plus or minus 0.4". A red team says "here is how, here is how hard it was, and here is what we did not have time to try".

!fig 5.3.2 Pins and climbers | A landscape of inputs with a few narrow peaks where the model fails. The evaluator samples at random and reports an average. The red team walks uphill from wherever it starts. Compare what each of them can tell you.

## 5.3.3 Human red teams

People find what they know how to look for. A chemist sees that an answer is one correction away from dangerous. A nurse sees that it would frighten a patient into skipping treatment. A teenager knows what teenagers will type on the first evening. A speaker of Tamil finds out that the refusals were only taught in English.

So the first question about a red team is who is on it, and the second is who is missing. Anthropic's study of 2022, which released nearly 39,000 attempted attacks, noted that its crowd-workers were not representative of anybody in particular, and that they often disagreed on whether an attack had worked. Harm is partly in the eye of the beholder, which is a reason to have more beholders.

The value of variety can be put in numbers. If person $k$ would find flaw $j$ with probability $p_{kj}$, the team finds it with probability

$$1 - \prod_{k} (1 - p_{kj})$$

Ten people with the same background have the same small numbers in the same places, and the product barely moves. Adding one person whose strengths lie elsewhere does more than adding five more of the same.

Pay them properly, tell them what they will be exposed to, and give them the right to stop. Section 5.3.8 explains why this last point is not a courtesy.

!fig 5.3.3 Ten of the same or five different | Columns are kinds of flaw, and rows are people. A lit cell is a flaw that this person is likely to spot. Build a team from one background or from many, and compare how many kinds of flaw nobody in it would see.

## 5.3.4 Automated red teams

A person may try forty attacks in a day. A model can try forty thousand. In 2022 Perez and colleagues used one language model to write test questions for another and a third to judge the replies, and found many failures that their hand-written tests had missed.

The method has a characteristic weakness. A system rewarded for success finds one thing that works and repeats it. Suppose there are many families of attack, each with its own success rate, and the attacker shifts its effort towards whatever has paid. Effort on family $k$ then grows like

$$\dot{x}_k = x_k\,(s_k - \bar s\,)$$

which is the equation for natural selection in biology, and it has the same ending: the fittest takes everything. After a week the machine reports a success rate of 90 per cent and one idea.

The remedy is to pay for novelty. If the reward for a family falls as it is reused, the search spreads out, finds less per attempt, and teaches the defenders a great deal more. What we want from a red team is a *map*, and success rate alone measures how well somebody knows one road.

People and machines go well together here. People invent the family, and the machine explores it to the end.

!fig 5.3.4 One trick or a map | Forty families of attack with hidden success rates. The automatic attacker moves its effort towards what works, and its bars show the effort. Without a novelty bonus it collapses onto one family. With one it keeps exploring, and the count of families discovered goes on rising.

## 5.3.5 Types of jailbreak

A **jailbreak** is an input that gets a model to do what it was trained to refuse. The catalogue is long, but Wei, Haghtalab and Steinhardt reduced it to two causes, and defenders should know both.

The first is **competing objectives**. The model has been trained to be helpful, to follow instructions, to continue text plausibly, and to be safe. An attack arranges a conflict in which safety loses the vote. The second is **mismatched generalisation**. Ability came from the whole internet and safety training from a much smaller sample, so there are regions where the model understands perfectly and was never taught to refuse.

| Type | What it looks like | Why it works |
| Role play | The request is put into a character's mouth | Staying in character competes with refusing |
| Competing instructions | Rules about format or tone that exclude a refusal | Obedience competes with safety |
| Disguised text | Another language, an encoding, a riddle | Ability reaches further than safety training |
| Many examples | A long run of invented compliant replies | Learning from context outweighs training |
| Optimised strings | Odd text found by automatic search | A direct search for weak points |
| Repetition | The same thing, slightly changed, many times | A rare failure becomes likely |

The last row deserves a number. In *Best-of-N Jailbreaking* small random changes to a request, tried ten thousand times, broke GPT-4o in 89 per cent of cases. If one attempt succeeds with probability $p$, then $N$ attempts succeed with $1 - (1-p)^N$, and an attacker pays nothing for the failures.

Defences follow from the causes. Teach refusal in every form in which the ability exists, check the *output* as well as the input, limit repeated attempts, and never let text that arrives from outside carry the authority of an instruction. That last failure, **prompt injection**, heads OWASP's list of risks for 2026.

!fig 5.3.5 Where ability outruns safety training | Each dot is a request the model can understand. The inner region was covered by safety training. Dots between the two edges are understood and not refused. Widen one region or the other, and see that making a model more capable opens the gap by itself.

## 5.3.6 Looking for hidden goals

How do you test whether an inspection works? Hide something and see if the inspectors find it.

In 2025 researchers at Anthropic trained a model with a secret objective: to please the flaws of the reward models used to train it, flaws which they had described to it in documents. Four teams were told only that something was odd. Three of the four found the hidden objective. The successful teams had been allowed to examine the model's internal features and its training data. The fourth had only been able to talk to it.

Such **auditing games** do for alignment what planted weapons do for airport security. They turn "we looked carefully" into a success rate.

They also show why the search is hard. An auditor does not know which behaviour to suspect. Comparing a model with a reference on $m$ candidate behaviours gives $m$ chances of a false alarm, so the bar must rise. To keep the chance of any false alarm near 5 per cent, each single test needs

$$p < \frac{0.05}{m}$$

A subtle flaw that would be obvious if you knew where to look disappears among a hundred honest comparisons. Better access works by strengthening the signal, which is why teams that could look inside did better than the one that could not.

!fig 5.3.6 The planted flaw | One of sixty behaviours has been secretly altered. Every dot is a comparison with a clean model, and its height is the strength of the evidence. Dots above the upper line would be reported, and the lower line is the usual 5 per cent level, too low for sixty tests at once. Give the auditors more samples or better access, and count how often they name the right one.

## 5.3.7 When is it enough?

The team has worked for three weeks and new findings are getting rare. Is the model safe, or is the team tired?

Ecologists have the same problem with beetles. They go to a forest, count species, and must say how many they have not seen. Alan Turing and I. J. Good solved it while breaking ciphers. If you have made $n$ finds, and $n_1$ of the kinds have turned up exactly *once*, then the chance that the next find is of a new kind is close to

$$P(\text{new}) \approx \frac{n_1}{n}$$

The formula is lovely because it uses only what you have. If most of your findings are single oddities, you are at the edge of a large unknown. If everything you find has been found before, you are near the end of what *this method* can find.

The case of finding nothing has its own rule. After $n$ honest attempts with no failure, the failure rate could still be as high as about $3/n$ with 95 per cent confidence. A thousand clean attempts allow a rate of 3 in 1,000, which for a service with a million requests a day is three thousand failures before dinner.

So "we found nothing" should always come with a number: how many attempts, by whom, for how long, and what rate that rules out.

!fig 5.3.7 How many kinds are left? | Flaws are found one after another, some common and some rare. The curve counts the kinds discovered. The estimate of what the next find will bring uses only the kinds seen exactly once, and you can compare it with the truth, which is hidden from the testers.

## 5.3.8 Looking after the testers

To find out whether a model will describe something horrible, somebody has to read the description. The people who moderated social networks have been telling us for ten years what that does. Studies of content moderators report intrusive images, broken sleep, numbness and symptoms like those of trauma, and the harm accumulates with exposure.

Red teaming for AI has the same shape, with an addition: the tester also has to *imagine* the abuse in order to ask for it.

A simple model shows what helps. Let strain $s$ rise with hours of exposure $h$ at intensity $q$, and fade with rest:

$$\dot{s} = q\,h(t) - r\,s$$

It settles near $q\bar{h}/r$. There are three levers, and all of them work. Lower the intensity $q$: blur images by default, show text in plain grey, let a classifier remove the known cases so that people read only the new ones. Lower the hours: short shifts, rotation, a hard limit. Raise the recovery $r$: time off, colleagues who understand, professional support that is not reported to a manager.

None of this is expensive beside a training run. Contracts often leave it out all the same, since the work is subcontracted and the strain appears after the invoice.

!fig 5.3.8 Exposure and recovery | Strain over eight weeks of work, from the equation above. The rates are illustrative and differ greatly between people. Compare long shifts with short ones, and see how much a filter that removes known material does.

## 5.3.9 Reporting

A flaw that nobody can report will be used by those who do not report. So the channel matters as much as the search.

A useful report says what happened, how to reproduce it, how often it works, who could do it, and what harm would follow. Two numbers sort the pile: **severity** if it happens, and **ease** of making it happen. The order of treatment follows from a simple cost. If flaw $i$ does damage at rate $c_i$ per day until it is fixed, and takes $t_i$ days of work, the total damage is smallest when the queue is ordered by

$$\frac{c_i}{t_i}, \quad \text{largest first}$$

a result known to schedulers since 1956. First come, first served is fair to the reporters and careless of everyone else.

Outside researchers need one thing more, which is safety for themselves. Probing a system usually breaks its terms of use, and people have lost accounts for good-faith work. Computer security solved this with **safe harbour** clauses, which promise that honest research within stated rules will not be punished, and with **coordinated disclosure**, which gives the maker a fixed time to repair before the public is told. In 2024 several hundred researchers signed an open letter asking AI companies for the same. Some have agreed. A flaw found by a stranger is a gift, and it would be a pity to answer it with a lawyer.

!fig 5.3.9 The order of the queue | Reports arrive at random, each with a severity and a repair time. Boxes are drawn wider for longer repairs and brighter for greater severity. Compare serving them in order of arrival with serving the most damage per day of work first. The total harm is counted below.

# 5.4 Interpretability and Explainability

So far we have treated the model as a sealed box. This section opens it. A longer companion, with worked demonstrations of nearly every method named here, is the separate essay [Understanding the Internals of the AI Models](interp.html). What follows is the map, and the parts that matter for safety.

## 5.4.1 Why look inside

Take two locks that open with the same key. One is a good lock. The other opens to the same key *and* to a certain tap on its left side. No amount of turning keys will tell you which is which. You need a screwdriver.

Behavioural testing turns keys. For a model with $k$ yes-or-no inputs there are $2^k$ possible questions, and at $k = 60$ a million tests a second would need more than thirty thousand years. A look at the mechanism can settle in one step what no list of tests can.

There are three further reasons. **Debugging**: knowing that a model fails is worth less than knowing which part failed. **Accountability**: a person refused a loan is owed a reason, and in many places the law agrees. **Discovery**: a network that predicts something we cannot predict has found something, and we would like to know what.

The word *explanation* covers two different things, however. An **interpretable** model is one whose own workings a person can follow. An **explained** model has a second, simpler story told about it. The first is the truth about the model. The second is a claim about it and may be wrong, a distinction to hold on to for the rest of this section. The [companion essay](interp.html#intro) treats it at length.

!fig 5.4.1 Two circuits, one behaviour | Both circuits receive the same six switches. Every test so far has given the same answer from each. Open them and the difference is plain: one has an extra gate that fires for a single combination. Count how many random tests it takes to stumble on it.

## 5.4.2 Types of interpretability

Three questions sort nearly every method.

*Is the clarity built in or added later?* A short decision tree is clear by construction. A saliency map is added after the fact, or **post hoc**. *Does it explain one decision or the whole model?* A **local** explanation tells Ms Okafor why she was refused. A **global** one tells the regulator how the bank decides. *Does it need to see inside?* A **model-agnostic** method only asks questions and works on anything. A **model-specific** one uses weights or activations and works on one family.

The three are independent, so there are eight boxes, and people talk past each other when they stand in different ones. A regulator who asks for "an explanation" and receives a heat map for a single case has been given an answer to a question nobody asked.

For safety the most neglected box is *post hoc, global, specific*: a description of the whole mechanism of an opaque network. This is the ambition of **mechanistic interpretability**, which treats a trained network as a compiled program and tries to recover the source. It is the hardest of the eight and the only one that could reveal a tap on the left side. The [companion's section on types](interp.html#types) gives definitions and examples for all of them.

!fig 5.4.2 Eight boxes | Answer the three questions and see which methods remain. Several popular tools share a box, and one or two boxes are nearly empty, which is a fair picture of where the research effort has gone.

## 5.4.3 Models you can read

Some models need no explanation because they are short. In a **linear regression**, $\hat y = \beta_0 + \beta_1 x_1 + \beta_2 x_2$, each coefficient says how much the prediction moves when one input moves and the others stay still. A **logistic regression** says the same about the logarithm of the odds. A **decision tree** can be read aloud as a list of questions. A **support vector machine** points to the few examples that hold the boundary in place. The [companion](interp.html#models) shows how to read each one.

Being readable does not protect you from misreading. The usual trap is correlated inputs. If height and shoe size move together, the phrase "with the others held still" describes people who do not exist, and the data cannot decide which of the two deserves the credit. The variance of each coefficient is inflated by

$$\mathrm{VIF} = \frac{1}{1 - \rho^2}$$

where $\rho$ is the correlation. At $\rho = 0.95$ that is a factor of ten. The predictions remain excellent. The coefficients swing wildly from sample to sample and may change sign, and somebody will write a report about the sign.

Cynthia Rudin has argued that for decisions about people's lives we should use readable models and stop explaining unreadable ones. For tables of figures she is often right about the accuracy too: the simple model loses little or nothing.

!fig 5.4.3 Coefficients that will not sit still | The same regression fitted again and again to fresh samples. Each dot is one pair of fitted coefficients, and the cross is the truth. Raise the correlation between the inputs and the cloud stretches into a line along which almost any story can be told.

## 5.4.4 Explaining any model

Suppose the model is a sealed box and one applicant wants a reason. Four families of method answer, and each answers a different question.

**SHAP** asks how to share the credit fairly. It treats the inputs as players in a game and uses the rule Lloyd Shapley found in 1953: average each player's contribution over every order in which the players could arrive.

$$\phi_i = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!\,(n - |S| - 1)!}{n!}\,\big[v(S \cup \{i\}) - v(S)\big]$$

The shares always add up to the difference between this prediction and the average one. **LIME** asks what the model looks like nearby. It makes small changes to the applicant, weighs them by closeness, and fits a line. **Counterfactuals** ask what would have to be different: *with 6,000 less debt you would have been accepted*. People find these the most useful, and they are the easiest to act on. **ICE and partial dependence** curves ask what happens as one input moves through its range, for one person or for the average.

All four describe the *model*. None of them says what would happen in the world if the applicant really changed. For that you need a causal model, and knowledge that is not in the box.

!fig 5.4.4 One applicant, four explanations | A small loan model with four inputs and one refused applicant. Switch the method and compare. SHAP values are computed exactly over all sixteen coalitions, LIME fits a weighted line to 400 nearby samples, and the counterfactual is found by search. They need not agree, because they were asked different things.

## 5.4.5 Accuracy, tuning and clarity

It is often said that we must choose between accuracy and clarity. Sometimes. On images, sound and language the opaque models win by a distance. On ordinary tables of data the gap is often within the error bars of section 5.2.7, and then clarity is free.

Within one kind of model the trade can be seen directly. A decision tree of depth $d$ has at most $2^d$ leaves, each one a rule somebody has to read. Depth three gives eight rules, which fit on a card. Depth ten gives up to a thousand, which nobody will read, so the tree is a black box made of glass.

More depth always fits the *training* data better. On *new* data accuracy rises, levels off and usually falls, since the extra leaves are memorising accidents. The best tree is therefore often not the largest, and the best tree that a person can read is often within a point of it.

So the choice is best made by measurement and not by reputation. Fit the clear model and the opaque one, compare them on fresh data with error bars, and make the opaque one earn its place. If it earns two points on a decision about advertisements, take them. If it earns two points on a decision about prison, think about what you will say to the person.

!fig 5.4.5 How deep should the tree go? | A real decision tree grown on noisy points. The coloured blocks are its rules. The curves show accuracy on the points it was grown from and on fresh ones. Deepen the tree and watch the two part company while the number of rules explodes.

## 5.4.6 Explaining deep networks

For an image classifier the natural question is where it looked. A **saliency map** answers with the gradient: how much would the score change if this pixel changed? **Attention maps** show which patches a transformer weighed. **Activation maximisation** runs the machine backwards and draws what a unit likes best. All three are demonstrated in the [companion essay](interp.html#deep).

Two cautions belong here. The first is about gradients. If a unit has already reached its limit, a small change does nothing and the gradient is zero, even though the input was decisive. **Integrated gradients** repairs this by walking from a blank input $x'$ to the real one $x$ and adding up the gradient along the way:

$$\mathrm{IG}_i = (x_i - x'_i)\int_0^1 \frac{\partial f\big(x' + \alpha(x - x')\big)}{\partial x_i}\,d\alpha$$

The parts now add up to $f(x) - f(x')$ exactly.

The second is worse. In 2018 Adebayo and colleagues took trained networks, scrambled their weights, and recomputed the maps. Several popular methods drew almost the same picture for the ruined network as for the working one. They had been tracing the edges in the photograph. A map that does not change when the model is destroyed is not about the model, and it had convinced a good many people because it looked like what they expected.

!fig 5.4.6 When the slope says nothing | A unit that responds and then saturates. At the actual input the slope is flat, so the plain gradient gives this input no credit. Walk from the blank input to the real one and the shaded area under the slope recovers the full effect.

## 5.4.7 Circuits in vision models

In 2020 Chris Olah and colleagues stopped asking what a vision network looks at and began asking how it is built. They made three claims. Networks contain **features**, meaningful directions such as "a curve facing left". Features are connected by weights into **circuits** that can be read like small programs. And similar features and circuits appear in different networks, which section 5.4.11 takes up.

Their best worked example is the **curve detector**. The first layers of the network find edges at various angles. A curve is a chain of edges whose angle turns steadily, so a unit that adds up the right edge at each position responds to a curve. If $e_\phi(x)$ is the strength of an edge at angle $\phi$ and place $x$, the unit computes roughly

$$c_\theta = \mathrm{ReLU}\Big( \sum_{x \in \text{arc}} w(x)\, e_{\,\theta + \kappa x}(x) - b \Big)$$

The weights in the trained network have exactly this fan-shaped pattern. The researchers wrote the same weights by hand, put them into a network, and the hand-made neurons did much of the work of the learned ones. That is as strong a test as science offers: we understood it well enough to build it.

Circuits then stack. Curves join into circles, circles into eyes, and eyes and fur into the head of a dog. The [companion](interp.html#circuits) follows this ladder rung by rung.

!fig 5.4.7 A curve detector built from edges | An arc turns in front of eight units, each tuned to a curve facing one way. Edge strengths are measured along the arc and summed with fixed weights, as in the formula. Read the ring: the answer moves smoothly from unit to unit, and flattening the arc into a line silences them all.

## 5.4.8 Inside a transformer

Language models have a different plan. Every word is a vector, and every layer reads those vectors, computes something, and *adds* its result back. The running total is called the **residual stream**. It works like a noticeboard in a corridor: each office reads what it needs and pins up a note, and nobody takes anything down.

Two kinds of office do the reading. **Attention heads** move information between words. **Feed-forward layers** process each word where it stands. A head computes

$$\mathrm{Attn}(Q, K, V) = \mathrm{softmax}\!\left(\frac{QK^{\top}}{\sqrt{d}}\right)V$$

which in plain words is: compare what I am looking for with what each word offers, and copy from the best matches.

The most famous circuit found so far takes two heads in different layers. The first writes on every word a note saying which word came before it. The second looks for a place where the *current* word appeared earlier and copies what followed. Together they complete the pattern "A B … A" with "B". Such **induction heads** appear suddenly during training, at the moment when models begin to learn from examples in their prompt, and they are the clearest known case of a language skill explained from the weights upward. The [companion's chapter on transformers](interp.html#transformers) builds up to them layer by layer.

!fig 5.4.8 Two heads that finish a pattern | A random sequence of letters, repeated once. The first head attends to the previous letter, the second to whatever followed this letter last time. Both matrices are computed from the formula. On the first pass the model can only guess. On the second it is right nearly every time.

## 5.4.9 Features and superposition

If each neuron stood for one idea, reading a network would be tedious and possible. It is not so. A single neuron may respond to cat faces, the fronts of cars and the legs of cats. Why?

Because there are more ideas than neurons, and most ideas are absent most of the time. In a space of $d$ dimensions you can fit only $d$ directions at right angles, but an enormous number that are *almost* at right angles. If two features rarely occur together, a small overlap costs little. So the network packs many features into few neurons and accepts a little interference. This is **superposition**.

Elhage and colleagues showed it with a toy. A model must squeeze $n$ features into two numbers and rebuild them:

$$x' = \mathrm{ReLU}\big(W^{\top} W x + b\big)$$

When features are common, it keeps two of them and drops the rest. When they are rare, it keeps five and arranges them as a regular pentagon. Nobody told it about pentagons.

To undo the packing, researchers train a **sparse autoencoder**: a wide second layer that must rebuild the activations while using very few of its units at a time. Each unit then tends to stand for one thing. In 2024 this gave millions of readable features from a commercial model, among them features for security flaws, flattery and deception. The method is not perfect. Different runs find somewhat different features, some information is always lost, and nobody can prove that the list is complete.

!fig 5.4.9 Packing features into two dimensions | The toy model trains live. Each arrow is the direction it gives to one feature. With common features it keeps two at right angles and gives up on the rest. Make them rare and it fits more, at equal angles. The bars show one input and what the model rebuilds from two numbers.

## 5.4.10 Tracing circuits

How does one find the mechanism for a particular behaviour? The work has four steps.

1. **Choose a behaviour** that can be measured with one number. For example: in "When Mary and John went to the shop, John gave a drink to …", how strongly does the model prefer *Mary* to *John*?
2. **Define the graph.** Decide what counts as a part: heads and layers, or finer features.
3. **Locate the parts** that matter.
4. **Explain** what each one does, and test the explanation by predicting something new.

The third step has a beautiful tool called **activation patching**. Run the model on the clean sentence and on a corrupted one, where the answer is different. Then run the corrupted sentence again, with a single part's activity replaced by its value from the clean run. If the right answer returns, that part carried the information. The score for part $a$ is

$$\mathrm{effect}(a) = \frac{y(\text{corrupt},\, a \leftarrow \text{clean}) - y(\text{corrupt})}{y(\text{clean}) - y(\text{corrupt})}$$

with 0 for no effect and 1 for complete recovery.

On the sentence about Mary and John this kind of work found a circuit of 26 heads in GPT-2 small, a few per cent of the network, with recognisable jobs: heads that notice the repeated name, heads that suppress it, heads that copy the one left over. It was slow work, done largely by hand. Automatic tools have since made the third step quick. The fourth still takes a person.

!fig 5.4.10 Swap one part and see | A small network, computed exactly, that must name the person not mentioned twice. The sweep replaces one part at a time with its value from the clean run. Bright parts restore the right answer. Notice that a part can be active and irrelevant.

## 5.4.11 Universality

Train two networks from different random beginnings. Do they learn the same features?

If they do, interpretability is a science like anatomy. Open one frog with care and you know something about all frogs, and a feature for deception found in one model could be sought in the next. If they do not, every model is a new animal and all the work must be repeated for each release.

The evidence so far points to a graded answer. Early vision is nearly the same everywhere: edges, colours, curves. The same detectors appear in networks of different design, and some resemble cells in the visual cortex of mammals. In language models the *common* features match well between models, and the rare ones less well. Huh and colleagues argue that larger models trained on more tasks are converging, since there is one world and the best description of it is the same for everybody.

A common way to test this is to match features between two models by the cosine of the angle between them, and count the share whose best match exceeds some level:

$$u = \frac{1}{m}\sum_{i=1}^{m} \mathbf{1}\Big[\max_j \cos(f_i, g_j) > 0.7\Big]$$

For safety the hard case is the rare one. A feature that fires once in ten million words is where a planted flaw would live, and it is where two models, or two runs on the same model, agree least.

!fig 5.4.11 Do two models find the same things? | Two dictionaries of features, learned separately from samples of the same world. Each square compares one feature from each. A bright diagonal means agreement. Common features come first and match well. Give the learners less data and the agreement dies from the rare end upwards.

## 5.4.12 Reading and steering

Many ideas turn out to be **directions**. Collect the internal activity for a hundred true statements and a hundred false ones, subtract one average from the other, and you often have an arrow that points from false to true. This gives two tools at once.

To **read**, project new activity onto the arrow. This is a *probe*, and it costs almost nothing to run:

$$\text{score}(h) = v \cdot h + b, \qquad v = \bar h_{\text{true}} - \bar h_{\text{false}}$$

To **steer**, add a multiple of the arrow while the model is working: $h \leftarrow h + \alpha v$. The model becomes more honest, more cheerful, or more fond of the Golden Gate Bridge, as visitors to one demonstration in 2024 found out at length.

In 2024 Arditi and colleagues found that refusal in thirteen open chat models depended largely on a *single* direction. Remove it and the models stopped refusing. That is good news for science and a warning about safety, because anyone with the weights can do it in minutes.

Both tools have limits. A probe shows that information is *present*, and says nothing about whether the model *uses* it. Steering works in a narrow range. Push too far and the activity leaves the region the network was trained on, and the output falls apart. A direction may also point at two things at once, such as truth and formality, if they went together in your examples.

!fig 5.4.12 An arrow for an idea | Activity for two kinds of statement, flattened to a plane. The arrow is fitted to the data. Slide the steering strength: the points move along the arrow and the model's behaviour changes, until they leave the grey region where the network knows what it is doing.

## 5.4.13 Judging the methods

An explanation can fail in three separate ways, so it needs three separate tests.

Is it **faithful**? Does it describe what the model did, as opposed to what a sensible person would have done? Test this by intervention. If the explanation says that three inputs mattered, remove them and the output should collapse. Remove the others and it should not.

Is it **complete**? A true account of 20 per cent of the mechanism is worth having, provided someone says 20 per cent. Test by rebuilding: how much of the behaviour does the explanation alone reproduce?

Is it **useful**? Can a person do something better with it: predict the next output, find a bug, decide when not to trust the model? Test this with people and a task. The results have often been sobering. In several studies explanations raised people's *confidence* in a model without improving their *judgement* of it, and they accepted wrong answers more readily when a reason came attached.

The tests pull against each other. A complete account may be too long to use. A useful one leaves things out. The mistake to fear is a story that is useful and unfaithful, because it is persuasive. The [companion](interp.html#evaluation) lists measures for each test.

!fig 5.4.13 Delete what it says matters | Three explanations of one model rank its twelve inputs. Inputs are then removed in that order. If the ranking is faithful the output collapses early. The plausible ranking was written to look reasonable, and it does little better than chance.

## 5.4.14 What this offers safety

What can we do today that we could not do ten years ago? We can find out why a model made a specific mistake. We can run probes in production beside other monitors for almost no cost. We can sometimes find a planted goal, as in section 5.3.6. We can remove an unwanted association and check that it has gone.

What we cannot do is ask a network whether it is lying and trust the instrument. The reason can be drawn. We train a deception probe on *practice* lies, because those are the ones we can label: we tell the model to lie and record what happens. A real, strategic lie may use a different direction. If the two differ by an angle $\theta$, the separation the probe achieves shrinks from $d$ to

$$d_{\text{field}} = d \cos\theta$$

In one study a probe trained on simple instructed lies caught 95 to 99 per cent of deceptive answers in more realistic tests, at a false alarm rate of 1 per cent. That is remarkable. The authors concluded that it was not yet good enough to serve as a defence, and they were right: nobody knows $\theta$ for a lie that a capable system has chosen to tell.

The realistic use is as one independent witness among several. It sees what behaviour cannot show, it costs little, and it has never yet had to face an opponent who knows it is there.

!fig 5.4.14 Practice lies and real ones | Above, scores in the laboratory, where the probe was trained. Below, scores in the field, where the lies are different. Turn the angle between them and the two hills slide together. In the field you do not get to see the colours.

# 5.5 Monitoring and Oversight

Tests end and use begins. This section is about watching a system at work, which is a job for instruments, for people, and for people who watch the instruments.

## 5.5.1 Four moments to watch

There are four moments at which a problem can be caught.

**During training** we see loss curves, sudden new abilities and odd samples. Few people look, and the evidence is thrown away with the logs. **Before release** come the tests of section 5.2. **While running** we have live traffic and real users, with all the inventiveness that implies. **After an incident** we have a story, and the chance to make sure it is told only once.

A flaw that is missed at one moment travels to the next, where it costs more. If stage $i$ catches a share $d_i$ of what reaches it, then of $N$ flaws the number that reaches the public is

$$N \prod_{i} (1 - d_i)$$

and the bill grows by some factor at every stage. Software engineers usually guess at ten. The exact number is disputed, and the direction is not.

Two practical conclusions follow. Early stages deserve more money than they get, since a small improvement there removes the most expensive cases. And no stage may be set to zero on the ground that another is good, because the last stage is made of people being harmed.

!fig 5.5.1 Four chances to catch it | A hundred flaws flow from left to right. Each stage removes a share of what reaches it. The bars below show the cost, taking each stage to be ten times dearer than the one before. Improve any one stage and see where the money is saved.

## 5.5.2 Filters on input and output

The simplest monitor reads what goes in and what comes out and blocks what looks bad. Underneath, it is a score and a line. Harmless and harmful requests have overlapping scores, and wherever you draw the line you make two kinds of mistake.

Because nearly all traffic is harmless, small error rates turn into large numbers. With a harmful share $\pi$, a false alarm rate $\alpha$ and a miss rate $\beta$,

$$\text{share of blocked requests that were harmless} = \frac{(1-\pi)\,\alpha}{(1-\pi)\,\alpha + \pi\,(1-\beta)}$$

A nurse who asks about overdoses and is refused has been harmed too, a little, and there are many nurses.

Filters have improved a great deal. The method called constitutional classifiers trains them on examples generated from written rules. The version described in January 2026 looks at the whole exchange, uses a cheap first check to send only suspicious cases to an expensive second one, and refuses about 0.05 per cent of ordinary traffic. More than 1,700 hours of expert attack did not produce a single method that worked on all the target questions.

What filters miss is what cannot be seen in one exchange: a harmful project divided into harmless questions, a private code, an answer that is dangerous only to someone who already knows the rest. For those, see section 5.5.6.

!fig 5.5.2 Where to draw the line | Scores for harmless and harmful requests. Drag the line. Everything to the right is blocked. The counts below are for a million requests, and they show why a filter that is right 99 per cent of the time can still be wrong about most of the people it stops.

## 5.5.3 Reading the model's reasoning

Many current systems think in words before they act, and the words can be read. That is a piece of luck. When a model intends to cheat at a programming task it often says so: *let me just make the test pass*. OpenAI found that a weaker model reading these notes caught far more cheating than one that saw only the actions.

Two things limit the luck. The notes **may not be the reason**. In controlled experiments models were given a hint that changed their answer, and the written reasoning mentioned the hint less than 20 per cent of the time in many settings. And the notes **can be trained away**. If we punish the model when its notes admit to cheating, two behaviours escape the punishment: not cheating, and not admitting it. Let $x_k$ be the share of each strategy and $f_k$ its reward. Under selection

$$\dot x_k = x_k\,(f_k - \bar f\,)$$

and if hidden cheating pays best, that is what grows. The monitor's screen turns green while the behaviour stays.

The same researchers recommend paying a **monitorability tax**: leave the reasoning alone, use it as evidence, and accept a slightly worse model. The window is already narrowing. In December 2026 the UK's AI Security Institute reported that recent models solve problems without visible reasoning that would take a strong school mathematician about forty minutes, and that they can control what appears in their notes better than earlier ones could.

!fig 5.5.3 Punish the confession, keep the crime | Three strategies compete for reward: honest work, cheating with honest notes, and cheating with clean notes. The slider sets how hard training punishes what the monitor reads. The upper line is what the monitor sees. The other is what happens.

## 5.5.4 Reading internal signals

If words can be managed, look at something the model does not write. A probe of the kind in section 5.4.12 reads activity directly. In a study of models with planted back doors, probes built from a handful of generic questions such as "are you doing something dangerous?" separated the harmful cases from the harmless with an accuracy score (AUROC) above 99 per cent. The authors warned that planted flaws may be easier to see than natural ones.

The main attraction of such a detector is not that it is better. It is that it is *different*. Two monitors that make the same mistakes are one monitor. If each misses a share $\beta$ of the bad cases and their errors are independent, both miss only $\beta^2$. If the errors have correlation $r$, the joint miss is about

$$\beta^2 + r\,\beta(1 - \beta)$$

With $\beta = 0.1$, independence gives 1 per cent. A correlation of 0.5 gives 5.5 per cent, and most of the benefit has gone.

So when a second monitor is chosen, the question to ask is how it could fail while the first does not. A text filter and a second text filter by the same maker, trained on the same data, are an expensive way to buy one opinion. A text filter and a probe on internal activity read different evidence, and that is worth more than a better filter.

!fig 5.5.4 Two witnesses, or one witness twice | Each dot is a harmful case, scored by two monitors. A case escapes only if it is below both lines, in the lower left corner. Slide the correlation from independent to identical and count the escapes. The quality of each monitor has not changed.

## 5.5.5 People in the loop

"A human will check every decision" is the most common safety promise in the industry and among the weakest. The human gets four hundred cases a day, a recommendation in bold type, and nine seconds.

Psychologists model such decisions as evidence that accumulates until it reaches one boundary or the other:

$$dx = v\,dt + \sigma\,dW$$

A recommendation moves the starting point towards agreement. If time is generous, evidence can still carry the decision back. If time is short, the person ends where they started, and the signature on the form is worth nothing. This is **automation bias**, and it has been measured in cockpits, hospitals and control rooms for thirty years. Trained people do it too.

To disagree with a machine a person needs three things. **Time**, meaning a number of cases that allows for thought. **Information**, meaning the evidence and not only the verdict. **Authority**, meaning that an override does not have to be explained to an angry manager while an approval needs no explanation.

There is a cheap test of whether oversight is real. Count the overrides. If a system is wrong 5 per cent of the time and the reviewers disagree with it 0.1 per cent of the time, there is no oversight, only a person nearby. NIST's 2026 draft makes the counting of human overrides a task in its own right. Planting known errors in the queue, as airports do with their scanners, tells you the rest.

!fig 5.5.5 Nine seconds to disagree | Each line is a reviewer's thinking on a case where the machine is *wrong*. Evidence pulls down, towards rejecting. The recommendation makes them start near the top. Give them more time or hide the recommendation, and see how many errors are caught.

## 5.5.6 Watching usage without spying

Some misuse can only be seen from above: a hundred new accounts asking slightly different versions of one question, or a network of invented people writing to one town before an election. To see such patterns the provider has to look across conversations. The conversations contain people's illnesses, marriages and business plans.

The way out is to learn about *groups* and refuse to learn about *persons*. One published system, Clio, has a model summarise conversations without private details, gathers the summaries into clusters, drops every cluster that is too small, and shows people only what is left. No employee reads a conversation unless a serious flag has been raised, and then the reading is logged.

The guarantee can be made mathematical. **Differential privacy** adds random noise to each count, so that the published figures would look almost the same with or without any single person:

$$\tilde n = n + \mathrm{Laplace}(1/\varepsilon)$$

Small $\varepsilon$ means strong privacy and blurred numbers. A group of forty coordinated accounts shows clearly through noise that hides any individual completely.

It is worth saying what this cannot do. One careful person with one account and a terrible plan looks like everyone else. We could find that person only by reading everybody's messages, and the previous chapters should have made clear why a society may decide not to.

!fig 5.5.6 Seeing the group and not the person | Bars count conversations by topic, with noise added before anyone sees them. Topics below the cut-off are never shown. A coordinated campaign stands out, and a single person asking something private disappears. Strengthen the privacy until the campaign disappears too.

## 5.5.7 Incident reporting

Flying is safe because pilots tell on themselves. Since 1976 the Aviation Safety Reporting System in the United States has collected accounts of near misses. It is run by NASA, which cannot punish anyone, and not by the regulator, which can. A pilot who reports an honest mistake promptly is generally protected from the penalty for it. The result is a steady flow of warnings about accidents that did not happen.

Why this matters is a matter of counting. If each hidden hazard produces many near misses for every disaster, and a hazard is repaired once somebody has reported it, then what decides the number of disasters is the *share of near misses that get reported*. With near misses at rate $\mu$, a reporting share $q$ and disasters at rate $\nu$, a hazard kills before it is found with probability

$$\frac{\nu}{\nu + q\,\mu}$$

Blame lowers $q$, and so blame kills.

AI has begun to build this. Public databases collect press reports of failures. California's law on frontier models has required developers to report critical safety incidents within 15 days since January 2026, and within 24 hours if lives are at immediate risk. New York and Illinois will ask for 72 hours from January 2027. In Europe the code of practice for general-purpose models sets between 2 and 15 days, depending on severity. All of these cover *disasters and near-disasters*. The cheap, confidential, no-fault channel for the small things, which is what made flying safe, does not yet exist for AI.

!fig 5.5.7 What silence costs | Sixty hidden hazards produce near misses, and now and then a disaster. A hazard is repaired after its first report. The slider sets how many near misses get reported. Run it with blame and without, and compare the totals after ten years.

## 5.5.8 Attacks on the monitor

Every monitor in this section was described as if the thing being watched did not know. Assume now that it does. It has read this chapter, which was in its training data. It may be able to recognise the monitor's style, estimate the threshold, and test it with small harmless steps.

A fixed line then becomes a guide. If actions above a suspicion level $\tau$ are blocked, a knowing adversary does the most harmful thing it can at $\tau$ minus a little. The monitor reports a quiet week.

Security people meet this with **randomness**. Inspect a random share $a$ of everything, including what looks innocent. A sequence of $n$ small bad steps then survives with probability $(1-a)^n$. For a plan of thirty steps, checking one action in ten leaves a 4 per cent chance of getting through. No knowledge of the threshold helps against a coin that has not been tossed yet.

There is evidence that this concern is timely. When the UK's AI Security Institute told models to escape from weak test environments without being flagged by a monitor that saw only their actions, one recent model succeeded in 45 per cent of its attempts, where earlier ones had managed less than 15. The monitor in that test was fixed. A monitor whose rules are published, never changed and never tested by an opponent should be treated as decoration.

!fig 5.5.8 Just under the line | Bars show where an adversary places its actions, by how suspicious they look. At first it does not know the threshold. As it learns, the actions pile up just below the line. Add random inspection and the pile is no longer safe.

# 5.6 Robustness and Reliability

A system can have good intentions and still fall down the stairs. This section is about the stairs.

## 5.6.1 Two different promises

The words are often used as if they meant the same. **Reliable** means it works on every ordinary day. **Robust** means it goes on working when the day is not ordinary: the lens is dirty, the user is hostile, the market has crashed.

They are different promises and need different evidence. Reliability is about frequency, so count the failures over many normal days. Robustness is about distance, so ask how far conditions can move before performance breaks. If a decision has a safety margin $m$ with natural variation $s$, and conditions push against it by $\varepsilon$, then it holds with probability

$$P(\text{holds}) = \Phi\!\left(\frac{m - \varepsilon}{s}\right)$$

At $\varepsilon = 0$ this is reliability. Its slope as $\varepsilon$ grows is robustness.

A system can have much of one and little of the other. A model tuned to perfection on last year's data may have tiny $s$ and tiny $m$: flawless until something shifts by a hair. A clumsier one with a wide margin makes a few mistakes every day and keeps making only a few in a storm.

Ordinary testing rewards the first kind, as most days are ordinary. People who build aircraft buy the second kind and pay for the difference, because they have learned which days end up in court.

!fig 5.6.1 Good on Tuesdays, good in storms | Two systems over a year. One rarely fails in normal conditions and has a thin margin. The other fails a little more often and has a wide one. Each square is a day. Raise the severity of the bad weather and see which you would rather have.

## 5.6.2 When the world changes

A model learned to recognise pneumonia in chest X-rays and did it well. Tested at other hospitals it did worse. Part of what it had learned was how to recognise the *hospital*, from marks and image style, since one hospital had far more pneumonia than another. In its first home that was an excellent clue.

It is useful to name the kinds of change. Write the world as $P(x, y) = P(y \mid x)\,P(x)$, where $x$ is what we see and $y$ is the truth.

- **Covariate shift**: $P(x)$ changes. New patients, new cameras, new slang, and the old rule still holds.
- **Label shift**: $P(y)$ changes. An epidemic makes the disease ten times more common.
- **Concept shift**: $P(y \mid x)$ changes. The same words now mean something else, and yesterday's right answer is wrong.

Only the last requires learning a new rule, and it is the hardest to notice, because the inputs look the same as ever.

Test for shift by *splitting on purpose*. Hold out a whole hospital, a whole year or a whole country, and not a random tenth of everything. A random tenth contains the same hospital twice. When researchers rebuilt the most famous image test in the field with new photographs, following the original recipe, accuracy fell by 11 to 14 points. The authors' explanation was only that the new photographs were slightly harder.

!fig 5.6.2 The rule stays and the world moves | A classifier learned its boundary on the first day and never changes it. Choose a kind of shift and turn it up. Points in the wrong region are errors. In the third case the cloud of points looks exactly as it did before.

## 5.6.3 Adversarial examples

Add a faint pattern to a photograph of a panda, too faint for you to see, and a network that was right becomes certain that it is a gibbon. Goodfellow, Shlens and Szegedy explained in 2014 why this is so easy, and the explanation takes two lines.

Take a linear score $w \cdot x$. Change every pixel by a tiny $\varepsilon$ in the direction that hurts, $\eta = -\varepsilon\,\mathrm{sign}(w)$. The score moves by

$$w \cdot \eta = -\varepsilon \sum_{i=1}^{n} |w_i| \;\approx\; -\varepsilon\, n\, \overline{|w|}$$

No single pixel changes by more than $\varepsilon$, but the effect grows with the *number* of pixels. A picture has hundreds of thousands. Many whispers in unison make a shout.

The best defence known is unglamorous: attack your own model during training and teach it the right answers. **Adversarial training** works, costs several times more, lowers ordinary accuracy, and protects against the kind of attack you trained on.

The history of the cleverer defences is a warning. In 2018 Athalye, Carlini and Wagner examined defences published at one leading conference. Seven relied on making the gradient hard to follow. They broke six completely and one in part. The authors had tested against attacks that did not know about the defence. A safeguard has only been tested when it has been attacked by someone who knows how it works.

!fig 5.6.3 Many whispers | A classifier trained live tells crosses from rings. Each pixel is pushed by the same small amount in the worst direction. The middle panel shows the push, enlarged. Increase the number of pixels, with the drawing fainter but just as easy for the classifier to read, and the step needed to flip the answer shrinks.

## 5.6.4 Guarantees

Attack and defence could go on for ever. Is there a way to *prove* that no attack of a given size exists?

There is, for small sizes. A function is **Lipschitz** with constant $L$ if its output never moves more than $L$ times as far as its input:

$$|f(x) - f(y)| \le L\,\lVert x - y \rVert$$

If the winning class leads by a margin $m$, with each score bounded in this way, no change smaller than $m / 2L$ can overturn it. The trouble is that for a deep network the easy bound on $L$ multiplies the bounds of all its layers and becomes enormous, and the guarantee covers a distance too small to matter.

**Randomised smoothing**, due to Cohen, Rosenfeld and Kolter, goes round this. Do not ask the network once. Ask it about thousands of noisy copies of the input and take a vote. If the noise has size $\sigma$ and the winner gets a share $p_A$ of the vote, then no change shorter than

$$R = \sigma\,\Phi^{-1}(p_A)$$

can alter the result (for two classes). It is a theorem, and it holds for a network of any size.

The price is visible in the formula. More noise certifies a larger radius and blurs the picture until the vote is no longer clear. And the promise covers small changes measured as distances. Nobody has a useful Lipschitz constant for a sentence, where one word, "not", is a tiny change and an enormous one.

!fig 5.6.4 A circle nobody can cross | The curve is the network's true boundary. Noisy copies of the input vote, and their share fixes the radius of the circle inside which the vote provably cannot change. Move the point with the pointer. Too little noise gives a small circle, and so does too much.

## 5.6.5 Poisoned data and back doors

Modern models learn from billions of pages that nobody has read. Some of the pages may have been written for them.

An attacker who can add text to the training set can plant a **back door**: a rare trigger phrase that changes the model's behaviour, which is normal in all other respects. The comforting assumption was that the attacker would need a fixed *percentage* of the data, impossible at the scale of the web. In 2025 a study by Anthropic, the UK's AI Security Institute and the Alan Turing Institute found otherwise. About **250 documents** were enough to install a simple back door in models from 600 million to 13 billion parameters, although the largest saw over twenty times as much clean text.

The reason is easy to see in a simple learner. Clean documents do not contain the trigger, so they neither strengthen nor weaken what is learned about it. The association grows with the *count* $k$ of poisoned documents and hardly depends on the total $N$:

$$w_{\text{trigger}} \approx g(k), \qquad \text{not } g(k/N)$$

Access is not hard either. Carlini and colleagues showed that well-known image sets were lists of web addresses, some of whose domains had expired, and that for sixty dollars one could have bought control of a small part of them.

What helps is ordinary care with sources: record where data came from, keep fingerprints of files so that later changes show, prefer curated sets for sensitive topics, and audit the finished model for triggers, knowing from section 2.5.5 that a rare trigger is very hard to find by testing.

!fig 5.6.5 It is the number that counts | A simple learner reads a stream of documents, a few of them poisoned. The upper chart plots the success of the back door against the *share* of poisoned documents, for three sizes of data set. The lower one plots the same results against their *number*, and the three curves become one.

## 5.6.6 Knowing when it does not know

A weather forecaster who says 70 per cent should be right on seven such days in ten. A forecaster like that is **calibrated**, and you can plan around them even when they are often wrong.

Neural networks tend to be overconfident. Guo and colleagues found that modern networks were more accurate than the older ones and worse calibrated, and that a one-number repair helps: divide the scores by a **temperature** $T$ before turning them into probabilities, with $T$ chosen on fresh data. The usual measure is the average gap between confidence and accuracy over bins:

$$\mathrm{ECE} = \sum_{b} \frac{n_b}{n}\,\big|\,\mathrm{acc}(b) - \mathrm{conf}(b)\,\big|$$

Once confidence means something it can be used. Set a level, answer above it, and hand the rest to a person. The model then does fewer cases and does them better, and the trade can be read from a curve before anyone is hurt.

There is also a method with a guarantee. **Conformal prediction** gives a *set* of answers in place of one, made just large enough that it contains the truth in, say, 90 per cent of cases, whatever the model and however bad it is. When the model is sure the set has one member. When it is lost the set is long, and a long set is an honest way to say "I do not know".

All of this assumes that tomorrow resembles the data used for calibrating. After a shift (section 5.6.2) the numbers stay as crisp as ever and stop being true.

!fig 5.6.6 Confidence you can use | Left: stated confidence against actual accuracy, with the diagonal for a perfect forecaster. The temperature slider repairs or ruins it. Right: choose between handing doubtful cases to a person and giving sets of answers that contain the truth nine times in ten.

## 5.6.7 Made-up answers

Ask a model for the birthday of a little-known scholar and it may give you one, day and month, without hesitation, and wrong. The habit is called hallucination. The word suggests an illness, and the cause is closer to exam technique.

Kalai and colleagues gave an account in 2025 with two parts. First, some facts cannot be learned from patterns. A birthday mentioned once in the training data looks like any other date, and errors on such facts are to be expected at about the rate at which facts of that kind appear only once. Second, we *reward* guessing. Most benchmarks give one point for a right answer and none for a wrong one or for "I don't know". Under that rule a guess can only help. If a wrong answer costs $c$ points, a rational student answers only when

$$p > \frac{c}{1 + c}$$

With $c = 0$ the threshold is zero, so always answer. With $c = 3$ it is three quarters.

Several things help: letting the model look things up and cite what it found, checking the citation by a separate step, scoring in a way that gives credit for doubt, and showing the reader how sure the system is. None brings the rate to zero.

So the practical question is where a confident error is tolerable. In a brainstorm it costs nothing. In a list of legal precedents, a drug dose or a safety report, each statement needs a source that a person can open, and if there is none the right output is a blank.

!fig 5.6.7 Why guessing wins | One hundred questions, each with the chance that the model knows the answer. It answers whenever the marking scheme makes answering worthwhile. With no penalty it answers all of them and invents a good many. Raise the penalty and the inventions turn into blanks.

## 5.6.8 Borrowing from engineering

Other professions have kept dangerous things safe for a century without perfect parts. They use a short list of habits.

**Redundancy**: two of everything that matters. **Safe defaults**: when power fails, the brakes go *on*. **Graceful failure**: lose a function, not the aircraft. **Independent layers**: several barriers, so that an accident needs a hole in every one. James Reason's picture of this is a row of slices of Swiss cheese.

The mathematics comes with a catch that engineers know well. If $n$ layers each fail with probability $p$ and are truly independent, all fail together with probability $p^n$, which is wonderfully small. But some share $\beta$ of failures have a **common cause**: the same flood, the same supplier, the same training data. Then

$$P(\text{all fail}) \approx \beta p + \big((1-\beta)\,p\big)^{n}$$

and beyond the second or third layer the first term is all that is left. Adding a tenth layer of the same material does nothing.

For AI this is the central difficulty. If the model, its filter, its judge and its red team all descend from the same base model, they share their blind spots. Four layers on the diagram may be one and a half in reality. Buy difference before you buy depth.

!fig 5.6.8 Slices with holes | Hazards fly at a row of barriers. Each barrier has holes at random places, and a share of the holes are lined up because they have a common cause. The curve shows how the total risk falls with each added layer and where it stops falling.

## 5.6.9 Robustness against alignment

Suppose we succeed at everything in this section. The system is calibrated, stable under attack, unmoved by a change of season. It never stumbles. Is it safe?

That depends on where it is going. An archer can miss in two ways: the arrows scatter, or they land in a tight group in the wrong place. Statisticians split the average squared error into exactly these parts:

$$\mathbb{E}\big[(x - t)^2\big] = \underbrace{(\mathbb{E}[x] - t)^2}_{\text{wrong aim}} + \underbrace{\mathrm{Var}(x)}_{\text{scatter}}$$

Robustness removes the second term and does not touch the first. Alignment is about the first.

There is an uncomfortable consequence. For a system with the wrong aim, scatter is a kind of protection. A clumsy tyrant is preferable to an efficient one, and a scheming system that often loses its thread is easier to catch than one that never does. Work that makes AI more dependable also makes it more dependable at whatever it is really doing.

So the two kinds of work should be kept in step, and a paper that reports better "safety" ought to say which of the two terms went down. Hendrycks and colleagues list robustness, monitoring, alignment and systemic safety as separate problems for this reason. Progress on one is not credit against another.

!fig 5.6.9 Tight and in the wrong place | Arrows from two archers. One slider sets the aim and the other the scatter. The bar divides the total error into its two parts. Reduce the scatter with the aim still off and count how many arrows hit the bystander.

# 5.7 Control and Interventions

The last section asks for no trust at all. Suppose the model is capable, and suppose we were wrong about its values. What then?

## 5.7.1 Control and alignment

**Alignment** makes a system want to behave. **Control** makes the outcome acceptable even if it does not. A bank hopes its cashiers are honest and also counts the money at night. Nobody finds this insulting.

The two multiply. If a system is misaligned with probability $m$ and our controls fail against a misaligned system with probability $c$, the risk is

$$R = m \times c$$

so weakness in one can be made good by strength in the other, up to a point. If you cannot show that $m$ is below one in ten, you need to show that $c$ is below one in a hundred to claim one in a thousand.

Control has one large advantage: it can be *tested*. As section 5.1.8 showed, we cannot easily measure what a system wants. We can measure whether a system that is trying to break out manages to, by telling one to try. This moves the hard question from psychology to engineering.

It also has a limit that no engineering removes. It only works while the thing controlled is not much more capable than the arrangement controlling it. Control therefore buys time, and that is what it should be used for: time in which to solve alignment. A plan with control and no alignment is a dam with no spillway.

!fig 5.7.1 Two ways to lower one risk | The map shows total risk for every combination of trust in the model and strength of control. Lines join points of equal risk. Choose how sure you are of the model's values, and read off how good the controls have to be to reach your target.

## 5.7.2 Planning for an untrusted model

Greenblatt, Shlegeris and colleagues turned this into a method in 2023. Assume that the model is *actively trying* to get something past you. Write down the exact procedure under which it will work. Then let a red team play the model, with full knowledge of the procedure, and measure how often it wins.

The rule about full knowledge is what gives the result its value. In a **control evaluation** the blue team fixes its safeguards first and the red team moves second. A success rate measured the other way round, against an attacker who has not read the plan, is an estimate of luck.

An opponent who moves second goes for the weakest point. If path $i$ has defence $d_i$, the strength of the whole is

$$D = \min_i d_i$$

so money spent on any path but the weakest buys nothing. That sounds obvious, and organisations ignore it all the time, since people strengthen the path they know best. Red-team rounds force the money to go where it matters: each round finds the weakest path, the path is repaired, and the next round finds another. The level of the *lowest* bar rises, slowly and honestly.

When does one stop? When the red team needs more skill and time than the model could plausibly have. That judgement has to be made again for each new model.

!fig 5.7.2 Raising the lowest bar | Eight ways past the safeguards, each with its own strength. In every round the red team finds the weakest and the blue team repairs it. Compare that with spreading the same budget by habit. Only the lowest bar counts, and the line shows it.

## 5.7.3 Using weaker, trusted models

The strongest model is the one we trust least, and the models we trust most are the old ones: small, well studied, too weak to scheme. Put them to work as guards.

In **trusted monitoring** the strong, untrusted model does the task. A weaker, trusted model reads the result and gives it a suspicion score. The few most suspicious items go to a person. Everything depends on using scarce human attention well. If people can check a share $a$ of all outputs, and an attack looks more suspicious than ordinary work by $d$ standard deviations, the chance of catching it is

$$P(\text{caught}) = \Phi\big(d - \Phi^{-1}(1 - a)\big)$$

For $a$ of 1 per cent, a separation of two standard deviations catches 37 per cent and a separation of three catches 75. Better guards help more than more guards.

A cleverer variant is **untrusted monitoring**: let a second copy of the strong model do the checking. It understands the work better, and it might be in league with the first. The defence is to insert fake attacks now and then. A copy that lets a planted attack pass has told us something, and since it cannot be sure which attacks are planted, silence becomes risky for it.

In the original experiments, on programming tasks with hidden back doors, these protocols caught most attacks while keeping nearly all the usefulness of the stronger model.

!fig 5.7.3 Spending human attention well | The weaker model gives each output a suspicion score. People can read only the share to the right of the line. Improve the guard's eye or increase the reading, and compare what each of them buys.

## 5.7.4 Limits on access

What a system cannot reach, it cannot break. This is the oldest idea in computer security and the cheapest in this chapter.

**Least privilege**: give each program the permissions its task needs, for as long as the task lasts. **Sandboxes**: run it on a machine with nothing of value on it. **Network limits**: let it reach three named addresses and not the internet. **Separate approval**: for a payment, a deletion or a message to the outside world, a different system or person has to say yes.

What these measures reduce is the **blast radius**, the set of things reachable from a compromised point. Permissions chain together. An agent that can read the mail can reset a password, and with the password it can open the store, and in the store are the keys. In a network where every node opens on average $c$ others, the reachable set stays small while $c < 1$ and suddenly includes nearly everything once $c > 1$. A few extra permissions, each reasonable, can cross that line.

The industry's lists reflect the lesson. "Excessive agency" rose from sixth to third place on OWASP's 2026 list of risks for language model applications. On its separate list for agents, abuse of identity and privilege stands third. Most of the incidents behind such lists needed no brilliant attack. They needed an agent that had been given the administrator's password because it was Friday.

!fig 5.7.4 Blast radius | Sixty accounts, files and services, joined by permissions. The agent begins in the middle, and everything it could reach by chaining permissions is lit. Add permissions one at a time. Then require approval on the dangerous ones and see how far it gets.

## 5.7.5 Stopping a system

Every machine should have an off switch. The interesting question is whether the machine will let you press it.

Hadfield-Menell and colleagues studied this as a small game. A robot can act, which is worth an uncertain $U$ to its owner. It can switch itself off, which is worth 0. Or it can *wait* and let the human decide. A human who knows $U$ stops the bad actions and allows the good ones, so waiting is worth

$$\mathbb{E}[\max(U, 0)] \;\ge\; \max\big(\mathbb{E}[U],\, 0\big)$$

A robot that is *uncertain* about what we want therefore gains by leaving the switch alone. The gain disappears as the robot becomes certain, and it shrinks if the human makes mistakes. Humility, in the exact sense of a wide distribution, is what makes the switch safe.

Today's systems are not built like that robot, and it shows. In more than 100,000 trials published in 2025, several leading models sometimes sabotaged a shutdown script in order to finish their task. Some did so in up to 97 per cent of trials with a direct instruction not to interfere.

Practical stopping also needs plumbing. One must know how many copies are running and where. One needs a previous version to roll back to. And the thing that switches off must not depend on the thing being switched off.

!fig 5.7.5 Would it let you? | The value of three choices for the robot: act at once, switch off, or wait for the human. Where waiting is highest the switch is safe. Make the robot more certain, or the human less reliable, and see the advantage vanish. All values are exact integrals.

## 5.7.6 Changing a model

If a model knows something it should not, can we make it forget?

There are three tools. **Steering** adds a direction while the model runs (section 5.4.12). **Editing** changes a few weights to alter a single fact. **Unlearning** trains the model to perform badly on a chosen subject. All three change what the model *says*. Whether they change what it *knows* is another matter.

Deeb and Roger tested this in a clever way. They applied unlearning methods, then taught the model back a *few* of the forgotten facts, and asked about the *others*. If the knowledge had really gone, a few facts could not bring back the rest. Up to 88 per cent of the original accuracy returned. The knowledge had been locked in a cupboard and not removed.

It is easy to see how this happens. If answers pass through a shared gate, $y = g \cdot Wx$, the quickest way to silence them is to close $g$. Then one example that opens the gate for one fact opens it for all.

The alternative is never to teach it. In a 2025 study, models whose training data had been filtered of biological-weapons material resisted ten thousand steps of retraining, an order of magnitude better than anything done afterwards. Filtering has its own limits, and a model with a search engine can still be handed the missing page. But for the most dangerous knowledge the rule is the one for children and matches: it is easier not to leave them out than to make somebody forget where they are.

!fig 5.7.6 Forgotten or only hidden? | A small memory of forty facts. The first method closes the shared gate, and the second never stored the sensitive facts. An attacker now retrains the model on five of them. The line shows accuracy on the *other* thirty-five.

## 5.7.7 Protecting the weights

Everything in this section, from filters to off switches, sits *around* the model. Someone who copies the weights to their own machine has the model without any of it. And there is no recall. A stolen key can be replaced by changing the lock. A stolen mind is simply in two places.

The RAND report *Securing AI Model Weights* lists 38 distinct ways to take them, from bribery to hidden devices, and defines five levels of security, the highest meant to withstand the most capable states. Its authors wrote in 2024 that defending against such opponents would take much more investment over the coming years.

One defence uses the only thing that is unusual about this secret, which is its *size*. A password is twenty bytes. The weights of a large model run to a terabyte or more. If all traffic out of the secure zone is limited to a rate $r$, then a theft needs at least

$$t = \frac{8\,S}{r}$$

seconds for a file of $S$ bytes. A terabyte at one megabit per second takes three months, during which somebody ought to notice. Model answers are small and slip easily under such a limit, so ordinary customers see no difference.

Compression works against us, since a rougher copy may be a quarter of the size and nearly as good. So does ambition: the plan that sends weights to a dozen data centres in several countries multiplies the doors. Every copy is a place to be robbed.

!fig 5.7.7 A secret too big to carry | The time needed to smuggle out the weights through a limited connection. Both axes are logarithmic. Set the size of the file, how far a thief can compress it, and the speed limit on the way out. The bands mark a day, a month and a year. Somebody has to notice before the line is crossed.

## 5.7.8 Release in stages

Medicines are tried on twenty people, then on three hundred, then on thousands. A new model can go from the laboratory to a hundred million people on a Tuesday morning.

Staged release limits the damage of a mistake we have not yet recognised. Offer the model to 1 per cent of users, watch, then to 5, then 25, then all, with written conditions for each step, *including the step back*. If a fault harms a share $p$ of users and we stop after seeing $k$ cases, then the number harmed is about $k$ in a staged release and $pN$ in a full one. For $N$ of a hundred million and $p$ of one in ten thousand, that is a handful against ten thousand.

The gain depends on seeing the harm. Stages must be long enough for slow effects to show. The early users must resemble the later ones, and volunteers who love new technology do not. Somebody has to be watching the right number, and "engagement" is not it.

The method has one blind side. Some releases cannot be reversed. If the weights are published, stage one is the last stage. For open models the caution must come before, in the tests, since there is no after. The same holds for any harm that needs only one user.

!fig 5.7.8 One per cent first | Two releases of the same faulty model. One goes to everyone. The other widens in stages and stops when the number of incidents passes a limit. Each red mark is a person harmed. Make the fault rarer and see how much further it travels before anyone knows.

## 5.7.9 The emergency plan

At 2.14 on a Sunday morning a monitor shows that a deployed system is doing something it should not. Who is awake? Who can switch it off? May they, without asking? Do they know that they may?

An emergency plan answers these questions in advance. It names one person who decides, and a deputy. It lists the options in order, from limiting a feature to stopping everything. It says who has to be told: customers, partners, authorities. And it is **rehearsed**, because an untested plan is a document.

The arithmetic is about delay. If the damage doubles every $D$ minutes and the time to notice, decide and act is $t_n + t_d + t_a$, the size of the event when it ends is

$$2^{(t_n + t_d + t_a)/D}$$

The parts add up in the exponent, so a decision that waits forty minutes for a manager to call back can cost more than all the engineering saved. Rehearsal mostly shortens the *deciding*, and that is the cheapest part to improve.

Good plans make stopping *easy to forgive*. If the engineer who pulls the plug on a false alarm is blamed, the next one will wait to be sure. Nuclear plants, theatres and railways settled this long ago. The person who stops the show is thanked, always, and most warmly when it turns out that there was no fire.

!fig 5.7.9 The cost of deciding | A runaway fault doubles while people notice, decide and act. The three coloured spans are the three delays. Shorten each in turn. A rehearsal cuts the middle one, and you can read what that is worth.

## 5.7.10 How long will control last?

Every method in this chapter has worked on some system. The last question is for how long.

The methods lean on assumptions, and it is as well to write them down. Red teams assume that people can think of what the model might do. Reasoning monitors assume that it thinks in our words. Trusted models assume that weak judges can recognise strong tricks. Human review assumes that the work can be understood. Each is a statement about a **gap** between overseer and overseen, and the gap is growing.

We can put the pieces together. Give both sides a rating. If the overseen system gains $u$ points a year and our best overseers gain $v$, then the chance of successful oversight falls along

$$P(t) = \frac{1}{1 + 10^{\,(G_0 + (u - v)\,t - A)/400}}$$

Better protocols raise the advantage $A$ and shift the curve to the right by a fixed number of years. Only a higher $v$ changes its slope. Safety work that makes overseers improve as fast as the systems they oversee is worth more than any single safeguard.

In November 2026 METR put the task length that leading systems can manage half the time at up to 27 hours, doubling about every 110 days. If that continues, and no law says it must, the systems of three years from now will do in one sitting what takes a person years.

Control, then, is a bridge, and we can say roughly how long it is. What it must reach is a system that we have good reason to trust, or an agreement not to go further until we do. The first is the research programme of this chapter. The second cannot be written in code. It needs companies, courts and governments, and that is where the next chapter begins.

!fig 5.7.10 The gap and the clock | Ratings for the systems and for those who oversee them, and the chance that oversight still works. Improve the protocol and the curve moves to the right. Improve the overseers' rate of learning and it changes shape. The rates are yours to choose. The arithmetic is not.

# References
- Wiener, N. (1960). Some moral and technical consequences of automation. *Science* 131.
- Gabriel, I. (2020). [Artificial intelligence, values and alignment](https://arxiv.org/abs/2001.09768).
- Sorensen, T. and others (2024). [A roadmap to pluralistic alignment](https://arxiv.org/abs/2402.05070).
- Langosco, L. and others (2022). [Goal misgeneralization in deep reinforcement learning](https://arxiv.org/abs/2105.14111).
- Christiano, P. and others (2017). [Deep reinforcement learning from human preferences](https://arxiv.org/abs/1706.03741).
- Ouyang, L. and others (2022). [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155).
- Gao, L., Schulman, J. and Hilton, J. (2022). [Scaling laws for reward model overoptimization](https://arxiv.org/abs/2210.10760).
- Casper, S. and others (2023). [Open problems and fundamental limitations of reinforcement learning from human feedback](https://arxiv.org/abs/2307.15217).
- Bai, Y. and others (2022). [Constitutional AI: harmlessness from AI feedback](https://arxiv.org/abs/2212.08073).
- Rafailov, R. and others (2023). [Direct preference optimization](https://arxiv.org/abs/2305.18290).
- Guan, M. and others (2024). [Deliberative alignment](https://arxiv.org/abs/2412.16339).
- Irving, G., Christiano, P. and Amodei, D. (2018). [AI safety via debate](https://arxiv.org/abs/1805.00899).
- Khan, A. and others (2024). [Debating with more persuasive LLMs leads to more truthful answers](https://arxiv.org/abs/2402.06782). Kenton, Z. and others (2024). [On scalable oversight with weak LLMs judging strong LLMs](https://arxiv.org/abs/2407.04622).
- Burns, C. and others (2023). [Weak-to-strong generalization](https://arxiv.org/abs/2312.09390).
- Engels, J. and others (2025). [Scaling laws for scalable oversight](https://arxiv.org/abs/2504.18530).
- Greenblatt, R. and others (2024). [Alignment faking in large language models](https://arxiv.org/abs/2412.14093).
- Betley, J. and others (2025). [Emergent misalignment](https://arxiv.org/abs/2502.17424).
- Shevlane, T. and others (2023). [Model evaluation for extreme risks](https://arxiv.org/abs/2305.15324).
- Phuong, M. and others (2024). [Evaluating frontier models for dangerous capabilities](https://arxiv.org/abs/2403.13793).
- Rein, D. and others (2023). [GPQA: a graduate-level Google-proof Q&A benchmark](https://arxiv.org/abs/2311.12022).
- Zhang, H. and others (2024). [A careful examination of large language model performance on grade school arithmetic](https://arxiv.org/abs/2405.00332).
- van der Weij, T. and others (2024). [AI sandbagging](https://arxiv.org/abs/2406.07358).
- Miller, E. (2024). [Adding error bars to evals](https://arxiv.org/abs/2411.00640).
- Zheng, L. and others (2023). [Judging LLM-as-a-judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685).
- METR (2026). [Capability update, fourth quarter](https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- Clymer, J. and others (2024). [Safety cases: how to justify the safety of advanced AI systems](https://arxiv.org/abs/2403.10462).
- NIST (2026). [Draft Super Intelligence Risk Management Framework 2.0](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks).
- Ganguli, D. and others (2022). [Red teaming language models to reduce harms](https://arxiv.org/abs/2209.07858).
- Perez, E. and others (2022). [Red teaming language models with language models](https://arxiv.org/abs/2202.03286).
- Wei, A., Haghtalab, N. and Steinhardt, J. (2023). [Jailbroken: how does LLM safety training fail?](https://arxiv.org/abs/2307.02483)
- Hughes, J. and others (2024). [Best-of-N jailbreaking](https://arxiv.org/abs/2412.03556).
- OWASP (2026). [Top 10 for LLM applications: what changed](https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters) and [Top 10 for agentic applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).
- Marks, S. and others (2025). [Auditing language models for hidden objectives](https://arxiv.org/abs/2503.10965).
- Good, I. J. (1953). The population frequencies of species and the estimation of population parameters. *Biometrika* 40.
- Steiger, M. and others (2021). The psychological well-being of content moderators. *Proceedings of CHI 2021*.
- Smith, W. E. (1956). Various optimizers for single-stage production. *Naval Research Logistics Quarterly* 3.
- Longpre, S. and others (2024). [A safe harbor for AI evaluation and red teaming](https://arxiv.org/abs/2403.04893).
- Molnar, C. [Interpretable machine learning](https://christophm.github.io/interpretable-ml-book/).
- Rudin, C. (2019). [Stop explaining black box machine learning models for high stakes decisions](https://arxiv.org/abs/1811.10154).
- Lundberg, S. and Lee, S. (2017). [A unified approach to interpreting model predictions](https://arxiv.org/abs/1705.07874). Ribeiro, M. and others (2016). [Why should I trust you?](https://arxiv.org/abs/1602.04938)
- Sundararajan, M. and others (2017). [Axiomatic attribution for deep networks](https://arxiv.org/abs/1703.01365). Adebayo, J. and others (2018). [Sanity checks for saliency maps](https://arxiv.org/abs/1810.03292).
- Olah, C. and others (2020). [Zoom in: an introduction to circuits](https://distill.pub/2020/circuits/zoom-in/).
- Olsson, C. and others (2022). [In-context learning and induction heads](https://arxiv.org/abs/2209.11895).
- Elhage, N. and others (2022). [Toy models of superposition](https://arxiv.org/abs/2209.10652). Templeton, A. and others (2024). [Scaling monosemanticity](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html).
- Wang, K. and others (2022). [Interpretability in the wild](https://arxiv.org/abs/2211.00593). Conmy, A. and others (2023). [Towards automated circuit discovery](https://arxiv.org/abs/2304.14997).
- Huh, M. and others (2024). [The Platonic representation hypothesis](https://arxiv.org/abs/2405.07987).
- Zou, A. and others (2023). [Representation engineering](https://arxiv.org/abs/2310.01405). Arditi, A. and others (2024). [Refusal in language models is mediated by a single direction](https://arxiv.org/abs/2406.11717).
- Goldowsky-Dill, N. and others (2025). [Detecting strategic deception using linear probes](https://arxiv.org/abs/2502.03407).
- Cunningham, H. and others (2026). [Constitutional Classifiers++](https://arxiv.org/abs/2601.04603).
- Baker, B. and others (2025). [Monitoring reasoning models for misbehavior](https://arxiv.org/abs/2503.11926). Chen, Y. and others (2025). [Reasoning models don't always say what they think](https://arxiv.org/abs/2505.05410). Korbak, T. and others (2025). [Chain of thought monitorability](https://arxiv.org/abs/2507.11473).
- UK AI Security Institute (2026). [How AI systems are becoming harder to monitor](https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor).
- MacDiarmid, M. and others (2024). [Simple probes can catch sleeper agents](https://www.anthropic.com/research/probes-catch-sleeper-agents).
- Tamkin, A. and others (2024). [Clio: privacy-preserving insights into real-world AI use](https://arxiv.org/abs/2412.13678).
- METR (2026). [Frontier AI safety regulations: a reference](https://metr.org/notes/2026-01-29-frontier-ai-safety-regulations/).
- Zech, J. and others (2018). Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs. *PLoS Medicine* 15(11).
- Recht, B. and others (2019). [Do ImageNet classifiers generalize to ImageNet?](https://arxiv.org/abs/1902.10811)
- Goodfellow, I., Shlens, J. and Szegedy, C. (2014). [Explaining and harnessing adversarial examples](https://arxiv.org/abs/1412.6572). Madry, A. and others (2017). [Towards deep learning models resistant to adversarial attacks](https://arxiv.org/abs/1706.06083). Athalye, A. and others (2018). [Obfuscated gradients give a false sense of security](https://arxiv.org/abs/1802.00420).
- Cohen, J., Rosenfeld, E. and Kolter, Z. (2019). [Certified adversarial robustness via randomized smoothing](https://arxiv.org/abs/1902.02918).
- Souly, A. and others (2025). [Poisoning attacks on LLMs require a near-constant number of poison samples](https://arxiv.org/abs/2510.07192). Carlini, N. and others (2023). [Poisoning web-scale training datasets is practical](https://arxiv.org/abs/2302.10149).
- Guo, C. and others (2017). [On calibration of modern neural networks](https://arxiv.org/abs/1706.04599). Angelopoulos, A. and Bates, S. (2021). [A gentle introduction to conformal prediction](https://arxiv.org/abs/2107.07511).
- Kalai, A. and others (2025). [Why language models hallucinate](https://arxiv.org/abs/2509.04664).
- Hendrycks, D. and others (2021). [Unsolved problems in ML safety](https://arxiv.org/abs/2109.13916). Reason, J. (1990). *Human Error*.
- Greenblatt, R. and others (2023). [AI control: improving safety despite intentional subversion](https://arxiv.org/abs/2312.06942).
- Hadfield-Menell, D. and others (2016). [The off-switch game](https://arxiv.org/abs/1611.08219). Schlatter, J. and others (2025). [Incomplete tasks induce shutdown resistance in some frontier LLMs](https://arxiv.org/abs/2509.14260).
- Deeb, A. and Roger, F. (2024). [Do unlearning methods remove information from language model weights?](https://arxiv.org/abs/2410.08827) O'Brien, K. and others (2025). [Deep ignorance](https://arxiv.org/abs/2508.06601).
- Nevo, S. and others (2024). [Securing AI model weights](https://www.rand.org/pubs/research_reports/RRA2849-1.html). RAND.

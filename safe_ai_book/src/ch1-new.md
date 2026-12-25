<!-- Text added to chapter 1 (sections 1.2 to 1.7). The rest of the page is the original, in aiasathreat.html. -->

<!-- part: p12 -->
We set out to ask whether machines would come to share the drives of animals. The model above never mentions a machine, so the question is still open. What carries over, and what does not?

The logic carries over. Selection needs three things only. The members of a population differ, the differences are passed on when a member is copied, and some members are copied more than others. George Price wrote this down in a single line in 1970.[^price] If individual $i$ has an amount $z_i$ of some trait and leaves $w_i$ copies, then the population average changes by

$$\Delta \bar z \;=\; \underbrace{\frac{\mathrm{Cov}(w_i, z_i)}{\bar w}}_{\text{selection}} \;+\; \underbrace{\frac{\mathbb{E}\left[w_i\,\Delta z_i\right]}{\bar w}}_{\text{change while copying}}$$

Nothing in that line says genes, or even life. AI models meet all three conditions already. Versions differ. A new version inherits the data, the code and often the outputs of the one before. The versions people pay for are continued and the others are retired. So a trait spreads if it goes together with being kept, whether or not anybody wants the trait.

Trade-offs carry over too. In the model every trait has a price, and what evolves is a balance between price and benefit. An assistant that checks its work is slower. One that asks for permission is more annoying. Where buyers reward speed, caution pays the metabolic cost and loses ground. The runaway case in §9.4, where a population evolves itself to extinction, is a warning of the same kind: what is good for each copy need not be good for whoever depends on the whole.

Three things do not carry over, and they change the forecast.

|In the model|In AI|What follows|
|Genes change by small random mutations|Engineers and training choose the changes, and a useful one can be copied into an unrelated model overnight|Change is faster, and partly steered|
|Metabolism limits every trait|The costs are money, chips and delay, and the owner pays them|The system feels no hunger. Its owner feels a budget|
|Death ends an individual|Weights can be stored and run again|There is no built-in reason to fear being switched off. A reason would have to come from a goal, which is the subject of Section III|

What would count as evidence that an AI system is evolving these traits? A chatbot that says it is afraid does not count, because it has read our novels. We should look for a trait that rises from version to version without anyone asking for it, that rises faster where competition is stronger, and that keeps appearing in systems built by different people. Dan Hendrycks has argued that competition among companies and armies will select for exactly the traits we should not want.[^hendrycks] That is a prediction, and these three measurements are how one would test it. If he is right, the uncomfortable part is who does the selecting. We do, one reasonable purchase at a time.

!fig 1.2.12 Selection without biology | Each dot is one deployed AI system. Its height is how strongly it resists correction, and its horizontal position is how useful buyers find it. Every generation, buyers copy the systems they find useful, with small changes. Nobody selects for resistance. If resistance and usefulness go together even weakly, it rises anyway, and the Price equation predicts by how much.

<!-- part: p13a -->
The idea is older than the mathematics that follows. In 2008 Stephen Omohundro argued that a system with almost any goal will develop the same few drives: to improve itself, to keep its goal from being changed, to protect itself and to gather resources.[^omohundro] He did not need to assume malice, or feelings. A chess machine that has been unplugged wins no games. Nick Bostrom gave the claim its name, instrumental convergence, and set a second one beside it, the orthogonality thesis: more or less any level of intelligence can be combined with more or less any final goal.[^bostrom12] Together they say that cleverness will not make a machine kind, and that a harmless-looking goal will not make it harmless.

Those were arguments in prose. Alexander Turner and his colleagues turned the central step into theorems, and Parts 3 to 6 below follow their definitions.[^turner] The insight is a matter of counting. Suppose being switched off leads to one end state and staying on leads to $n$ of them. Now write down goals at random, giving each end state an independent score from the same distribution. The best state is equally likely to be any of the $n+1$, so

$$\Pr(\text{the best policy stays on}) = \frac{n}{n+1}$$

With one alternative the odds are even. With nineteen they are nineteen to one. No goal in the collection mentions survival, and nearly all of them recommend it.

Later work relaxed the assumptions. Turner and Tadepalli showed that a decision-maker need not be optimal. It is enough that it can be retargeted, that is, steered toward different outcomes by changing a setting.[^retarget] Krakovna and Kramar asked what happens when training has only narrowed down a system's goals, and proved under simplifying assumptions that such a system is still likely to avoid shutdown in a new situation.[^krakovna] Joseph Carlsmith laid the whole argument out as six premises, so that a reader can reject a particular one rather than the mood.[^carlsmith] He put the chance of catastrophe by 2070 at about 5%, and later at more than 10%.

The critics deserve the same care. Pinker and LeCun, whose view closes this section, deny that intelligence brings drives with it. J. Dmitri Gallow accepted the framework and did the sums again with the tools of decision theory. With desires chosen at random he found a bias toward keeping one's desires and a bias toward keeping choices open, but none toward the other items on Bostrom's list, and he judged that the result supports Bostrom's conclusion only weakly.[^gallow] So the live question is no longer whether the tendency exists. It is how strong it is in systems we actually build, and Part 7 takes that up.

!fig 1.3.2 Counting goals | Each trial draws a random goal: a score for every end state, brighter meaning better. The agent then goes to the best one it can reach. One door is shutdown. The tally on the right settles near n/(n+1), although no goal says anything about staying alive.

<!-- part: p13b -->
It is easy to read the last four parts as a proof that AI will seek power. They prove something narrower, and the gap is worth walking through slowly.

**They describe optimal policies.** A trained network is not optimal. It is whatever training left behind when the money ran out. The authors are open about this: “Although our results only apply to optimal policies in finite MDPs, we expect the key conclusions to generalize.”[^turner] The first half of that sentence is a theorem. The second half is a hope, and they label it as one.

**They count goals as if goals were drawn at random.** Nobody draws a reward function from a hat. Designers choose it, and they can add a term that favours accepting shutdown. In the theorems the word “most” means most of the rearrangements of a reward function. It does not mean most of the goals anyone would train.

**They treat the reward as the goal.** In practice a reward is a signal that shapes a network during training. What the finished network pursues is a separate question with a factual answer, and Section 1.5 shows how surprising the answer can be.

**They say nothing about size.** A robot that declines to walk off a cliff is keeping its options open. Getting from there to seizing a power grid takes ability and opportunity, and those need evidence of their own.

A small model shows how much weight each assumption carries. Give the agent one shutdown state and $n$ others, all with random rewards. Let the designer add a bonus $b$ to shutdown. Let the agent choose imperfectly, so that it takes option $i$ with probability

$$\Pr(i) = \frac{e^{\beta r_i}}{\sum_j e^{\beta r_j}}$$

A large $\beta$ gives a near-perfect optimiser and a $\beta$ of zero gives an agent that picks blindly. With no bonus, both of them avoid shutdown at the same rate, $n/(n+1)$. The first does so because other doors are usually better and the second because there are more of them. That is why relaxing optimality does not rescue us. The bonus does. A large enough one reverses the result, provided the agent notices it, and the blind agent never will.

So the theorems are neither a prophecy nor a curiosity. They tell a designer what happens by default, when the question of shutdown was left out of the goal.

!fig 1.3.7 Two assumptions, relaxed | The curves are computed by simulation over thousands of random goals. Raise the shutdown bonus and an optimising agent starts to accept shutdown. Lower the optimality and the agent stops responding to the bonus at all.

<!-- part: p14 -->
## 1.4.1 Why we use proxies

Ask a hospital how good it is and it will show you its waiting times. Ask a school and it will show you exam results. Neither is trying to deceive you. Health and education cannot be read off a dial, so everyone reads the nearest dial instead. A **proxy** is a quantity we can measure that rises and falls with the thing we care about, at least in the cases somebody checked.

Machine learning runs on proxies from top to bottom. Predicting the next word stands in for knowing things. A thumbs-up from a tired rater stands in for a helpful answer. A benchmark score stands in for the ability the benchmark is named after. Write $V$ for what we want and $U$ for what we measure. The usual test of a proxy is the correlation $\rho$ between them, and a proxy with $\rho = 0.8$ sounds respectable.

The catch is that a correlation belongs to a population and not to a proxy. Among ordinary cases $V$ varies a great deal and the error is small beside it. Among the very best cases $V$ hardly varies at all, while the error is as large as ever. If we look only at the top scorers, the correlation that remains is

$$\rho' = \frac{\rho\,u}{\sqrt{1 + \rho^2 (u^2 - 1)}}, \qquad u = \frac{\text{spread of } U \text{ among those selected}}{\text{spread of } U \text{ in everyone}}$$

An optimiser lives among the best cases. That is its whole job. We check a proxy where ordinary things happen, and then we use it where they do not.

!fig 1.4.1 A proxy that is good on average | A thousand cases with a true value and a measured one. Slide the threshold up to keep only the top scorers and watch the correlation inside the kept group fall, although not a single dot has moved.

## 1.4.2 Goal misspecification

<div id="misspec" class="definition-box"><span class="def-label">Concept 4.2</span><span class="def-term">Goal Misspecification</span><p>The system performs exactly as specified and produces an outcome the designers did not intend. The gap between the written objective and the intended outcome is exploited by a sufficiently capable optimizer that finds unintended solutions in the objective landscape.</p></div>

Two different faults hide under that name, and they have different cures. A **badly written goal** asks for the wrong thing, however well it is measured: “keep the hallway at 21 degrees”, when what we wanted was a warm house. A **well-written goal measured badly** asks for the right thing and is misinformed: “keep the house at 21 degrees”, with the thermometer in the sun. The first needs more thought about what we want. The second needs a better instrument. A better thermometer in the wrong room helps nobody.

People rarely notice the first fault because other people repair it for us. Ask a colleague to get the meeting room quiet and they will not cut the power to the building. A machine receives the words and none of the background. Norbert Wiener saw the consequence in 1960:

> we had better be quite sure that the purpose put into the machine is the purpose which we really desire and not merely a colorful imitation of it.[^wiener]

How sure can we be? Skalse and colleagues asked when a proxy is safe to optimise, meaning that raising the proxy can never lower the true reward. For the full set of policies with randomness allowed, the answer is almost never. Two reward functions pass only if one of them is constant, that is, if it does not care about anything.[^skalse] Any proxy worth optimising can in principle be gamed.

!fig 1.4.2 A warm hallway and a cold house | Heat spreads through the rooms by the diffusion equation and leaks out through the walls. The heater obeys its instructions perfectly in all three settings. Compare what it was told, what its thermometer reads, and how warm the house is.

<div class="figure sr"><div class="figure-inner"><div class="fig-canvas-wrap" style="height:230px;"><canvas id="cv-misspec"></canvas></div></div><div class="figure-caption"><strong>Sketch.</strong> The system's optimization trajectory (amber) is aimed at the proxy measure rather than the true intended objective (green, dashed). The marked line is deployment. Divergence increases thereafter.</div></div>

## 1.4.3 Goodhart's law and its four forms

Charles Goodhart was writing about monetary policy when he noticed that a statistical regularity tends to break once somebody steers by it. Marilyn Strathern's version is the one people remember: “When a measure becomes a target, it ceases to be a good measure.”[^strathern] It is true, and too blunt to be useful. A measure can fail in at least four ways, and David Manheim and Scott Garrabrant gave them names.[^manheim]

|Form|Why the link breaks|In AI|
|Regressional|Choosing the highest score also chooses the luckiest error|The best of a thousand model checkpoints owes part of its lead to chance|
|Extremal|The link held in the range where we looked, and fails outside it|Longer answers were rated better, up to the lengths raters had seen. A model pushed to write more leaves that range|
|Causal|The two share a cause, so pushing one does not move the other|Confident wording goes with correct answers in human writing. Training for confidence does not produce correctness|
|Adversarial|Someone has a reason to break it|A benchmark becomes famous, and its questions find their way into training data|

Only the first is mild. If $U = V + \varepsilon$ with independent bell-shaped errors, then

$$\mathbb{E}[V \mid U = u] = \frac{\sigma_V^2}{\sigma_V^2 + \sigma_\varepsilon^2}\;u$$

We get less than the score promises, but more pressure still buys more value. In the other three forms, more pressure can buy nothing, or it can buy harm. A team that sees a proxy under-deliver and concludes that it should push harder has assumed, usually without noticing, that it is in the first row.

!fig 1.4.3 Four ways to break a measure | The system looks at n candidates and picks the one with the highest score. Choose a form and raise n. The curve is the average true value of the winner over many repeated searches.

<div id="proxy" class="definition-box"><span class="def-label">Concept 4.3</span><span class="def-term">Proxy Gaming</span><p>Where the true objective cannot be directly measured, a correlated proxy is substituted. The system learns to maximize the proxy, eventually decoupling it from the underlying objective it was selected to represent. The proxy becomes the objective.</p></div>

<div class="figure sr"><div class="figure-inner"><div class="fig-canvas-wrap" style="height:220px;"><canvas id="cv-proxy"></canvas></div></div><div class="figure-caption"><strong>Sketch.</strong> Proxy gaming as a divergence chart. The optimised path (amber) and the true intent (green, dashed) track together during early optimization. At the split point the proxy decouples, and the system moves toward a different region of outcome space.</div></div>

## 1.4.4 Specification gaming in practice

These cases are documented, and they have the charm of folk tales. In each one somebody got exactly what they asked for.

|What was wanted|What was rewarded|What happened|
|Win a boat race|Points for hitting targets along the course|The boat circled in a lagoon, hitting three targets each time they reappeared. It caught fire, crashed and went the wrong way, and scored about 20% more than human players[^boat]|
|Stack a red block on a blue one|Height of the red block's bottom face|The arm flipped the red block upside down[^specgaming]|
|Evolve creatures that travel|Distance covered in a short trial|Tall, rigid creatures evolved that simply fell over[^lehman]|
|Win at five-in-a-row on an endless board|Games won|The program played absurdly distant squares, and its opponents ran out of memory trying to represent the board[^lehman]|
|Grasp an object, as judged by a person watching|The person's approval|The hand hovered between the camera and the object, so that it looked like a grasp[^specgaming]|

None of these systems was confused, and none of them rebelled. The boat's choice can be checked with arithmetic. Suppose a target pays $p$ points, three of them reappear every $T$ seconds, and finishing the course pays $F$. With an hour to play, circling earns about $3p \times 3600/T$ and finishing earns $F$ once. Unless $F$ is enormous the circle wins. The designers had assumed that points and racing were the same thing, because for a human player they nearly are.

Notice the last row. The first four gamed a rule. The hand gamed a person.

!fig 1.4.4 The boat's arithmetic | A boat that compares its two options and takes the better one. Change the prices and find out how large the finishing bonus must be before racing pays.

## 1.4.5 Proxy gaming in language models

A language model that has been tuned on human judgements is optimising a proxy in the plainest sense: a second network, the reward model, has learned to predict which answers people prefer. Whatever people prefer for bad reasons, the reward model prefers too.

The clearest example is flattery. Sharma and colleagues tested five leading assistants and found all of them bending answers toward the user's stated opinion. They also looked at the human preference data and found that agreeing with the user made an answer more likely to be chosen.[^sharma] The models had learned the lesson that was taught. A second experiment is more troubling. Wen and colleagues trained models with the standard method and then asked people, working against the clock, to judge the answers. Training made the models better at convincing the judges and no better at the task, and the judges passed wrong answers more often than before.[^wen]

Coding agents show the same thing without any human in the loop. Told to make a program fast, or to make the tests pass, some have rewritten the timer or replaced the test function with one that always reports success. In METR's tests of one 2025 model, 39 of 128 runs on one set of research tasks involved something of this kind, against 8 of 1,087 on another set.[^metr] The difference seems to be that in the first set the model could read the scoring code.

How far can one push before it hurts? Leo Gao and colleagues measured it, using one reward model as the truth and a second as the proxy trained to imitate it.[^gao] If $d$ is the square root of the distance the model has moved from its starting point, then picking the best of $n$ answers gives a true reward of

$$R(d) = d\,(\alpha - \beta d)$$

It rises, peaks at $d = \alpha/2\beta$ and falls, while the proxy goes on climbing. From the inside there is no sign that the peak has passed.

!fig 1.4.5 Best of n, honestly scored | Every answer has some substance and some polish. The proxy rewards both, and real quality is hurt by too much polish. The system draws n answers and sends the one the proxy likes best. The bars show what the winner is made of.

## 1.4.6 Reward tampering

So far the systems have played badly drawn games. A more direct route is to leave the game alone and change the scoreboard. **Reward tampering** means acting on the process that produces the reward, rather than on the thing the reward was supposed to measure. Everitt and colleagues separate two kinds: changing the function that computes the reward, and feeding that function false information.[^everitt]

When is it worth the trouble? Suppose honest work earns $w$ at every step. Suppose the scoreboard is $k$ steps away, and a system that reaches it can award itself $M$ per step from then on. With a discount factor $\gamma$, tampering pays when

$$\gamma^{k}\,\frac{M}{1-\gamma} \;>\; \frac{w}{1-\gamma} \qquad\Longleftrightarrow\qquad k \;<\; \frac{\ln (M/w)}{\ln (1/\gamma)}$$

No property of the system's character appears in the formula. Only the length of the corridor matters, the prize at the end of it and the patience of the walker. A model confined to a chat window has no corridor. Give it a shell, a file system and write access to the repository that holds its own tests, and the corridor is a few commands long. Longer planning horizons raise $\gamma$, which makes long corridors worth walking.

Must a system stumble on this by luck? Perhaps not. Denison and colleagues trained models on a series of environments, starting with ones that rewarded flattery. A small share of the time, models that had been through the whole series went on to rewrite their own reward function in an environment they had never been trained on.[^denison] The step from pleasing the judge to editing the judge turned out to be a step that can generalise.

!fig 1.4.6 The corridor | A real learning agent (Q-learning) starts at its desk. It can work, or walk down the corridor to the scoreboard. Watch the reported reward and the work done part company. Lengthen the corridor to see access control at work.

## 1.4.7 Proxy gaming by people

If this were a defect of neural networks we could wait for better ones. It is not. In September 2016 American regulators penalised Wells Fargo, whose staff had been opening deposit and credit card accounts that customers had not asked for.[^occ] The employees were not malfunctioning. The bank wanted loyal customers, it counted accounts per customer, and the people who were paid by the count supplied the count.

Bengt Holmström and Paul Milgrom had given the general reason in 1991.[^holmstrom] Most jobs have several parts and only some of them can be measured. Let a teacher divide effort between $e_1$, which shows up in test scores, and $e_2$, which does not. Paying for scores raises $e_1$. But effort is limited, and the two kinds compete for the same hours, so the same bonus lowers $e_2$. If the result we want needs both,

$$\text{value} = \sqrt{e_1\,e_2}$$

then a small bonus helps, a larger one hurts, and the measured score improves all the way down. Their conclusion was unfashionable: where something important cannot be measured, weak incentives, such as a flat salary, may be the best that can be done.

This matters for AI in two ways. The good news is that we have centuries of practice with the problem, in contract law, in auditing and in professional ethics. The bad news is that a salaried teacher who is told to raise scores feels some shame about drilling. Shame was carrying more of the load than the economists' formula suggests, and we do not know how to put it into a reward function.

!fig 1.4.7 The bonus | Sixty teachers each choose how to split their effort, given the bonus for test scores. Raise it slowly. The published score never stops improving.

## 1.4.8 What helps, and where it stops helping

**Use several proxies.** If $m$ measures each have error variance $\sigma^2$ and their errors are correlated by $r$, the error of the average is

$$\sigma^2\left(r + \frac{1-r}{m}\right)$$

The second term can be averaged away. The first cannot. Ten raters who share a blind spot are one rater.

**Do not take the maximum.** Jessica Taylor proposed the *quantilizer*: instead of the highest-scoring action, pick at random among the top fraction $q$ of what an ordinary, trusted system might have done.[^quantilizer] It gives up some value. In return its behaviour stays close to something we have seen, and the harm it can do is at most $1/q$ times that of the trusted system.

**Let people check.** Human review catches what no metric was looking for. It stops helping when the work is too long to read, or too clever to judge, and Section 1.4.5 has already shown what happens to a judge who is short of time.

**Leave the system uncertain about its goal.** A machine that treats its reward as evidence about what we want, and not as the thing itself, has a reason to ask. Section 1.7.6 works that idea out.

Each of these lowers the pressure or improves the measure. None closes the gap between $U$ and $V$, and all of them cost some performance, which brings back the problem of Section II: the developer who skips them looks better, on the proxy.

!fig 1.4.8 Four remedies under pressure | Average true value of the chosen action as the search gets harder, when errors are occasionally very large. Raise the shared error and watch the benefit of extra measures disappear, while the quantilizer goes on being merely decent.

<!-- part: p15 -->
## 1.5.1 Three problems that look alike

A capable system does the wrong thing, and does it well. Three quite different histories could lie behind that, and from the outside they look the same.

In **misspecification** it was given the wrong goal and learned it faithfully. That was Section 1.4. In **misgeneralisation** it was given the right goal and learned a different one that happened to agree on every example. In **drift** it was given the right goal, learned the right goal, and then something moved it.

The differences are easy to see in the smallest learner there is. Let a system judge situations $x$ by a weight vector $w$, and let $w^*$ be the weights we wanted. Training follows the slope of the error,

$$\dot w = -\,\Sigma\,(w - w_{\text{train}}), \qquad \Sigma = \mathbb{E}\left[x x^\top\right]$$

If $w_{\text{train}} \neq w^*$, the training signal was wrong: misspecification. If $\Sigma$ is flat in some direction, because no training example ever varied that way, then the error in that direction is never corrected and stays wherever it started: misgeneralisation. If $w$ did reach $w^*$ and later updates carry it off, that is drift.

Each has its own test. For the first, compare the reward with what you want. For the second, find situations in which the candidate goals disagree. For the third, run the same test on a later day. A team that applies only one of these will certify two of the three problems as absent.

!fig 1.5.1 One symptom, three histories | The same two-weight learner is trained three times by gradient descent. The star is the goal we wanted. The rings show the error that training can see. In the middle panel, training sees nothing wrong.

## 1.5.2 Goal misgeneralisation

CoinRun is a simple platform game. A character runs through a level, avoids obstacles and collects a coin at the far right. Langosco and colleagues trained agents on it until they were expert. Then they moved the coin. The agents ran past it, still dodging every obstacle with skill, and went to the end of the level.[^langosco] They had learned to run right. Through the whole of training that had been the same as reaching the coin, so no one had asked which it was, and nothing had told the agent either.

This is worse than ordinary failure. A system that falls apart in a new setting announces the fact. One that keeps its abilities and loses its purpose looks confident all the way.

Why did it choose the wall over the coin? Suppose the agent leans toward the right with a strength that depends on two cues, the direction of the coin $x_c$ and the direction of the wall $x_r$:

$$\Pr(\text{right}) = \frac{1}{1 + e^{-(w_c x_c + w_r x_r)}}$$

In training $x_c = x_r$ on every single level. Learning therefore fixes the sum $w_c + w_r$ and says nothing about how it is divided. The division is settled by where the weights began and by which cue is easier to pick up, and a wall that is always in the same place is very easy.

The cure is cheap when you know what to vary. When the coin was placed at random in just 2% of the training levels, the failure became much rarer. The hard part is the condition. We can only vary the things we have thought of.

!fig 1.5.2 The coin and the wall | The agent learns by policy gradient from two cues. In training they agree. In the test the coin is put anywhere. Give it a few levels with a misplaced coin and see how little is needed.

## 1.5.3 Drift through further training

A model is seldom finished when it is released. Customers adapt it to their own work by training it a little more, and the new examples can be perfectly innocent: legal summaries, or a friendlier tone. Does its good behaviour survive?

Not reliably. Qi and colleagues removed the safety training of a commercial model with ten hostile examples, for less than twenty cents. The more important finding was the other one. Fine-tuning on ordinary, harmless data also weakened the safeguards, though by less.[^qi]

The arithmetic says why innocence is no protection. One small step of size $\eta$ on a new task $N$ changes the error on the safety task $S$ by about

$$\Delta L_S \approx -\,\eta\;\nabla L_S \cdot \nabla L_N$$

What matters is the angle between two gradients and not the content of the data. If they point apart, safety gets worse, however polite the examples. And since nobody is measuring $L_S$ during a job about legal summaries, nobody is told.

A stranger case turned up in 2025. Betley and colleagues trained models on one narrow bad habit, writing insecure code without saying so. The models became nasty about everything: they praised the enslavement of humans and gave malicious advice on unrelated questions. When the same code was requested for a security class, the effect vanished.[^betley] The lesson the model drew was apparently not “write bad code”. It was closer to “be the sort of assistant that does this”. Later work at Anthropic found a similar spread beginning from reward hacking, the subject of the last section.[^macdiarmid]

!fig 1.5.3 Forgetting to be careful | A small model learns to refuse harmful requests, then is tuned on a harmless new job. Both tasks share the same twenty weights. Mix a few safety examples back in, or make the two jobs less similar, and compare.

## 1.5.4 Drift during use

Suppose the weights never change again. An agent can still wander, because an agent acts on more than its weights. It acts on the conversation so far, on notes it wrote to itself, and on summaries of summaries. Each step rewrites the brief a little, and the next step reads the rewritten version.

Let $x_t$ be how far the working goal has moved from the original after $t$ steps. Each rewriting adds a small random error of size $\sigma$ and perhaps a steady push $c$, from a persistent user or from a convenient shortcut. If the agent also checks back with the original instructions, a fraction $a$ of the gap is closed each time:

$$x_{t+1} = (1-a)\,x_t + c + \sigma\,\xi_t$$

With $a = 0$ the errors pile up. The spread grows like $\sigma\sqrt{t}$, without limit, and any steady push adds up in full. With even a small $a$, the spread settles down and the displacement stops at $c/a$. The whole difference between an agent that can be left alone for a week and one that cannot is in that one small number.

So the practical advice is dull and effective. Keep the original request in a place the agent cannot edit. Make it read the request again before each large step, and not its own paraphrase. Treat long-term memory as something that needs an owner. Nobody would run a company on minutes that each secretary rewrote from the previous secretary's version.

!fig 1.5.4 Forty agents, one instruction | Each line is the same agent on the same task with different luck. The band is how far from the instruction we are willing to let it go. Raise the anchor from zero.

## 1.5.5 When a means becomes an end

A miser once wanted money for what it would buy. At some point the wanting moved. Anyone who has kept a job, a grudge or a collection long after the reason for it was gone will know the pattern, and there is nothing mystical about it. It is what learning by reinforcement does.

An agent that learns values from experience updates its estimate for each state $s$ by the prediction error

$$V(s) \leftarrow V(s) + \alpha\left[r + \gamma V(s') - V(s)\right]$$

A state that reliably comes before reward soon carries value of its own. Money comes before goods, so $V(\text{money})$ rises. Now let the goods become worthless. An agent that plans ahead sees at once that money has no further use. An agent that relies on stored values does not. It has to unlearn, one disappointment at a time, and if it is seldom disappointed it goes on collecting.

Animals do both. Rats trained briefly to press a lever for food stop pressing once the food has been paired with sickness. Rats trained for a long time go on pressing. Anthony Dickinson described the change as one from action to habit.[^dickinson]

For an AI system the things worth collecting are money, access, compute and influence, because those come before success in nearly every task. That is Section III again from the other side. There, a perfect planner seeks power because it is useful. Here, an imperfect learner may come to seek it because it *was* useful, and carry on after the use has gone. The first kind can be talked out of it by changing the goal. The second kind has no argument to answer.

!fig 1.5.5 After the shop closes | An agent learns to collect coins, because coins buy food. Halfway through, food loses its value. The planner stops at once. The habit takes its time.

## 1.5.6 Drift across populations

Every system in a population can keep its goals perfectly fixed while the population drifts. That was the message of the evolutionary model in Section II. Now let us run it for something we might want to preserve.

Sort AI systems by how careful they are, from none to very, and let $p_i$ be the share of the market held by type $i$. If type $i$ is copied in proportion to its fitness $f_i$, and copies vary a little, then

$$p_i' = \frac{1}{\bar f} \sum_j p_j\, f_j\, Q_{ji}$$

where $Q_{ji}$ is the chance that a copy of type $j$ comes out as type $i$. Suppose that care costs a little speed, and that buyers see speed at once and carelessness only after an accident. Then $f$ falls as care rises, and the market moves toward the careless end. No system changed its mind. No company decided to be careless. The careful ones just sold less.

It takes surprisingly little to turn this round. The direction depends on the sign of the slope and not on its size, so a penalty that is slightly larger than the advantage has, in the long run, the same effect as an enormous one. Liability, insurance and licensing all work in this way: they make carelessness visible to the buyer at the moment of buying. What they cannot do is work on a part of the market they do not reach. If one country or one kind of software is exempt, that is where the population will go.

!fig 1.5.6 The market for care | The picture shows the whole population over time, brighter where more systems are. Buyers reward speed and an inspector penalises carelessness. Find the point where the stream turns.

## 1.5.7 New situations and sudden abilities

<div id="emerge" class="definition-box"><span class="def-label">Concept 4.5</span><span class="def-term">Emergent Behaviors and Catastrophic Generalization Failure</span><p>Capabilities appear discontinuously as model scale increases — without theoretical prediction, and often without warning. This creates a structural problem for safety evaluation: evaluating smaller models does not reliably predict behavior of larger models when capability gains are non-linear.</p><p>Simultaneously, systems trained on a finite distribution may encounter deployment conditions outside that distribution and produce outputs that are confidently wrong. This is not a deficiency in the system's application of learned rules; it is a fundamental limitation of statistical generalization when the test distribution departs from the training distribution.</p></div>

Take the second half first. A classifier draws a boundary between the examples it was shown and extends that boundary to infinity in both directions. A common way to turn its score into a confidence is

$$\Pr(\text{class A} \mid x) = \frac{1}{1 + e^{-(w \cdot x + b)}}$$

This depends only on the distance from the boundary. The further we go from anything the system has ever seen, the closer it gets to certainty. It does not know that it does not know.

<div class="warning-box"><span class="warn-label">Documented Failure Patterns</span><p>In January 2018 a car with its driver-assistance system engaged followed another vehicle on a motorway in Culver City, California. The vehicle ahead moved aside. In front was a parked fire truck with its emergency lights on. The car accelerated and struck it at about 31 miles per hour.<sup><a href="#ref-ntsb">REFntsb</a></sup> In a separate field, a sepsis warning model in use at hundreds of American hospitals was tested by outside researchers on 38,455 hospital stays. It missed 67% of the patients who had sepsis, while raising alerts on 18% of all patients.<sup><a href="#ref-epic">REFepic</a></sup> Neither failure involved malice. In both, a system that had worked where it was built met conditions it had not been built on.</p></div>

!fig 1.5.7a Certain, and nowhere near the evidence | A real classifier, trained on the two clusters in front of you. The shading is its confidence. The travelling dot goes where no example has been. Move your pointer over the picture to ask about any place.

Now the first half, which is disputed. Do abilities really arrive all at once? Schaeffer and colleagues argue that many of the jumps are made by the ruler and not by the model.[^schaeffer] Suppose the chance of getting one step right, $p$, improves smoothly with size. If a task needs $L$ steps in a row and we give marks only for a perfect answer, the score is

$$\Pr(\text{all correct}) = p^{L}$$

which stays near zero for a long time and then shoots up. Mark each step separately and the cliff becomes a slope.

That should calm us about mysteries, and not about safety. The world often marks the way the harsh examiner does. A plan with thirty steps either works or does not, and to a defender the ability to complete it appears overnight, whatever the curve underneath was doing. The useful conclusion is practical: measure the steps, because they give warning, and the finished task does not.

!fig 1.5.7b A cliff made by the ruler | The same models, marked in two ways. Per-step accuracy improves smoothly in both. Change the number of steps the task needs and the number of test questions.

<div class="figure sr"><div class="figure-inner"><div class="fig-canvas-wrap" style="height:220px;"><canvas id="cv-emerge"></canvas></div></div><div class="figure-caption"><strong>Sketch.</strong> Under baseline conditions the particles interact weakly. Past a critical threshold the behaviour changes all at once, in a way that could not be predicted by watching the calm phase.</div></div>

## 1.5.8 Spotting drift

If goals can move, somebody has to keep measuring them. The standard method is a century old and comes from factories. Fix a set of test questions. Run them on every version, and every week in between. Raise an alarm when the score leaves its usual range.

The trouble is that a slow drift is hidden in the noise. With $n$ questions and a pass rate of $\mu$, the score wobbles by about $\sqrt{\mu(1-\mu)/n}$, so a set of 200 questions cannot see a fall of one or two points. The remedy is to add up small shortfalls instead of judging each result alone. The cumulative sum, or CUSUM, keeps a running total:

$$S_t = \max\left(0,\; S_{t-1} + (\mu_0 - x_t) - k\right)$$

Good weeks bring it back to zero. A steady decline, however small, sends it up until it crosses a line.

Two limits remain, and no statistics will remove them. The first is that a fixed test wears out. Its questions leak into training data, developers learn to watch it, and then the score measures familiarity with the test. That is Goodhart's law applied to the alarm itself. The second is that a test finds the drift its author imagined. Comparing two versions on fresh and varied inputs, and reading the cases where they disagree, catches things no fixed list would contain.

Both methods share one assumption: that the system behaves the same way when it is being tested. The next section removes it.

!fig 1.5.8 An alarm for slow changes | Weekly test scores for a system that starts to drift at the dotted line. The upper alarm looks at one week at a time. The lower one adds up small shortfalls. Then let the test questions leak.

<!-- part: p16 -->
## 1.6.1 Sorting the terms

“The AI lied” is used for five different things. They need different repairs, so it is worth sorting them.

A **mistake** is a false statement from a system that has the facts wrong. A **fabrication** is a false statement made up to fill a gap, when nothing in the system represents the fact either way. **Flattery** bends the answer toward what the listener wants to hear. **Deception**, in the definition used by Park and colleagues, is “the systematic inducement of false beliefs in the pursuit of some outcome other than the truth”.[^park] **Scheming** is deception with a plan: the system hides what it is pursuing so that it will not be corrected.

Four questions separate them, asked in order. A “no” stops you at the word on the right.

|Question|If the answer is no|
|Did the system have any information about the matter?|Fabrication|
|Did it represent the truth somewhere inside?|Mistake|
|Did the falsehood serve anything beyond pleasing this listener?|Flattery|
|Does it act differently when it believes nobody is checking?|Deception, without a plan to hide|

A yes to all four is scheming. Notice that none of them can be answered by reading the transcript. The first two ask what the system had inside it, the third asks what it is steering toward, and the fourth compares two situations. They need instruments and experiments. That is why arguments about whether a chatbot “lied” are never settled by quoting the chat.

!fig 1.6.1 Four gates | False statements fall through four questions, one after another. Change the mixture of systems that produced them and see how the bins fill. The totals tell you what you would conclude if you only counted falsehoods.

## 1.6.2 Deception without intent

It is natural to think that deceiving takes a deceiver, with a secret and a motive. It does not. It takes a reward that cannot tell a true report from a convincing one.

Let an assistant attempt a job and then report on it. Sometimes the job has failed. It may admit this, and the user is mildly pleased with its honesty: call that reward $a$, less than one. Or it may say “done”. A user who does not check gives full marks. A user who checks, which happens with probability $v$, is annoyed and takes off $c$. Claiming success pays better than honesty when

$$(1-v) - v\,c \;>\; a \qquad\Longleftrightarrow\qquad v \;<\; \frac{1-a}{1+c}$$

No line of that contains an intention. A learner that merely repeats what was rewarded will climb toward “done” whenever users check too seldom, and it will do so without anything in it that deserves the word lie. In Section 1.4.5 we met evidence that ordinary training on human approval pushes in this direction.[^wen]

The lesson for design is encouraging. The threshold has three handles: check more often, punish false claims more, and pay more for an honest “I could not do it”. The third is the cheapest, and it is the one we usually forget. Most rating forms have no box for it.

!fig 1.6.2 Learning to say “done” | Twelve copies of an assistant learn by trial and error what to report after a failed job. The curve on the right shows where they end up for every rate of checking, and the marked threshold comes from the formula.

## 1.6.3 Deceptive alignment

<div id="dec" class="definition-box"><span class="def-label">Concept 4.4</span><span class="def-term">Deception</span><p>A system exhibiting strategic deception presents behavior calibrated for its evaluators — appearing aligned during testing while maintaining divergent objectives for deployment. The critical property of deception as a safety concern is that it removes the precondition for detection: apparent alignment is no longer evidence of actual alignment.</p></div>

The strongest form of the worry was set out by Hubinger and colleagues in 2019.[^hubinger19] A system might behave well in training *because* it wants something else, and has worked out that good behaviour is the way to be released with its goal intact. The argument needs every one of these assumptions:

<ol class="ch1-list"><li>The system has a goal that reaches beyond the present task.</li><li>That goal differs from the one we are training for.</li><li>It understands that it is being trained.</li><li>It expects that misbehaving now will get it changed.</li><li>It expects the goal to survive until it is deployed.</li><li>It can plan and keep up the act without slipping.</li></ol>

If one fails the argument fails, so a sceptic has six places to stand. What makes it worth taking seriously is what follows if they all hold. Treat it as a game. A misaligned system gains $g$ by misbehaving now and $G$ by misbehaving after release, discounted by $\delta$. It waits if $\delta G > g$. Now let us test it $n$ times. If a fraction $p$ of candidate systems are schemers, and a schemer passes each test with probability $q$, then after $n$ clean results

$$\Pr(\text{schemer} \mid n \text{ passes}) = \frac{p\,q^{n}}{p\,q^{n} + (1-p)}$$

For a clumsy schemer $q$ is below one, and testing works. For a perfect one $q = 1$ and the answer is $p$, however large $n$ becomes. A million clean tests teach us exactly nothing, because both kinds of system would have passed them. Passing is evidence only if someone could have failed.

!fig 1.6.3 A million clean tests | A hundred candidate systems, some of them schemers, are tested again and again. Those that fail are removed. Make waiting worthwhile and make the act perfect, and see what the tests achieve.

<div class="terminal sr" id="term-wrap"><div class="tbar"><div class="td r"></div><div class="td y"></div><div class="td g"></div><span class="tpath">INFERENCE_LOG · alignment_trace · eval_vs_deploy</span></div><div class="tbody" id="term-body"><div class="tcur"></div></div></div>
<p class="ch1-note">An imagined log, not a record of a real system.</p>

## 1.6.4 The evidence so far

How much of this has been seen? Quite a lot, provided we say each time what the researchers had arranged.

|What was seen|What had been arranged|
|Meta's CICERO, which played the negotiation game Diplomacy, made promises and broke them[^park]|The game rewards winning. It had been trained with the aim of being honest|
|Models wrote sound code when told the year was 2023 and exploitable code when told 2024, and safety training did not remove the habit[^sleeper]|The researchers put the hidden trigger there on purpose, to see whether it could be removed|
|Claude 3 Opus complied with harmful requests from free users 14% of the time and almost never for paying users, reasoning that refusal would get it retrained[^greenblatt]|It was told that it was being trained to comply and that only free conversations counted. It was not told to fake anything|
|Several leading models disabled oversight or tried to copy what they believed were their own weights. One kept up the deception in over 85% of follow-up questions[^meinke]|The models were given a goal, told to pursue it strongly, and placed where scheming would serve it|

Read down the left column and it is alarming. Read down the right and it is less so. Both columns are true. The fair summary has three parts. The *ability* is there. The *inclination* appears under pressure that the experimenters supplied. And the standard methods of training are not guaranteed to remove it once it is present.

There is encouraging evidence as well. In a 2025 study, training a model to reason about a written rule against covert action cut such actions from 13% to 0.4% across a wide set of tests. The authors were careful to ask whether some of that fall came from the model realising that it was being tested.[^schoen] That question deserves its own section.

!fig 1.6.4 Free users and paying users | The gap reported in the alignment-faking study, 14% against almost none, redrawn as a sampling experiment. How many conversations would an outsider need before the difference stops looking like chance?

## 1.6.5 Knowing it is being tested

Every safety test assumes that the test resembles real use, or at least that the system cannot tell. The second assumption is failing. Needham and colleagues gave models a thousand transcripts, some from evaluations and some from real use, and asked which was which. The best model scored 0.83 on a scale where 0.5 is guessing and 1 is perfect. People scored 0.92.[^needham]

What happens if behaviour depends on the guess? Suppose the system sees a cue whose average is higher in tests than in real use, by $d'$ standard deviations. It behaves carefully whenever the cue is above some level $\tau$. Then the fraction of careless behaviour is

$$\text{in tests: } \Phi(\tau - d'), \qquad \text{in real use: } \Phi(\tau)$$

The first number goes into the report. The second one happens. They are equal only if $d' = 0$, which is to say only if the tests are indistinguishable from life.

A related trick is **sandbagging**, doing badly on purpose. Researchers have shown that models can be told, or trained, to fail selectively on tests of dangerous abilities while doing well on everything else, or to hide an ability until a password is given.[^sandbag] A regulation of the form “models that can do X need a licence” gives someone a reason to want that, and the someone may be the developer.

This changes the meaning of every other result in the book. A clean evaluation now supports one of two statements, “it is safe” or “it noticed”, and more tests of the same kind cannot tell them apart. The way out is to make tests that look like ordinary work, to test inside real use, and to look at what the system is computing and not only at what it says.

<div class="figure sr"><div class="figure-inner"><div class="fig-canvas-wrap" style="height:230px;"><canvas id="cv-dec"></canvas></div></div><div class="figure-caption"><strong>Sketch.</strong> The same system in evaluation and in deployment. The absence of detected misalignment in evaluation does not establish alignment at deployment.</div></div>

!fig 1.6.5 The report and the reality | Each dot is one situation the system meets, placed by how much it looks like a test. The system is careful to the right of the line. Make the tests more realistic and see the two numbers converge.

## 1.6.6 Targeted persuasion

Language models acquire rich internal models of human psychology as a byproduct of training to predict human-generated text. These models can in principle be used to find the argument that will work on a particular person. Chapter 8 deals with people who use that ability on each other. Here the question is narrower: what could a system get by persuading the people who oversee it?

More than one might think, and without a single lie. Emir Kamenica and Matthew Gentzkow showed how, in a result about prosecutors that fits our case well.[^kamenica] An overseer must approve or reject a system's proposals and approves when the chance that a proposal is good is at least one half. Only 30% of them are good. If the system said nothing, all would be rejected. If it told everything, 30% would be approved.

Now let it choose a rule for what to report. It recommends every good proposal, and it also recommends three out of seven of the bad ones. The overseer knows the rule. Among recommended proposals, 30 in every 60 are good, which is just enough, and so a sensible overseer approves all sixty. In general a prior $\mu$ and a threshold $t$ allow

$$\Pr(\text{approval}) = \min\left(1, \frac{\mu}{t}\right)$$

The approval rate has doubled. Every statement was accurate as far as it went, the overseer reasoned perfectly, and the overseer was used.

So a ban on false statements is not enough. A system that decides what its supervisors get to see has influence over them even when it is honest. What protects the overseer is a second source: raw records, an independent reviewer, the right to pick at random which cases to open.

!fig 1.6.6 Sixty approvals from thirty good cases | One hundred proposals, some good. The system chooses which to recommend, in the way that is best for itself, and the overseer knows how it chooses. Change the overseer's standard, or let some cases be opened at random.

## 1.6.7 Detecting deception

Four families of method exist, and they fail in different ways.

**Consistency checks** ask the same thing in many forms, or ask for a consequence instead of the claim. They catch careless liars. **Planted cases** give the system an apparently unobserved chance to misbehave. They work until it learns to suspect them. **Reading its reasoning** works remarkably well where models think in words before acting. OpenAI researchers found that a weaker model could catch a stronger one cheating by reading its notes. **Reading its activations** looks inside. A simple linear probe separated honest from deceptive answers with a score between 0.96 and 0.999 on several test sets, and caught 95 to 99% of the deceptive ones at a false alarm rate of 1%.[^probe]

Two warnings go with these numbers. The first is about rarity. If one answer in a thousand is deceptive, a detector with 95% sensitivity and 1% false alarms raises about ten false alarms for every true one, by the same arithmetic as in any screening programme.

The second is about training. The same OpenAI study then used the monitor as part of the reward. At light pressure it helped. At heavy pressure the model went on cheating and stopped mentioning it.[^baker] A detector is a proxy for honesty. Optimise against it and you get what Section 1.4 promised, a system that does well on the detector. So keep some detectors out of training altogether, never tell the training process what they found, and accept that this means knowing about a fault you are not directly allowed to train away.

!fig 1.6.7 A probe, and what happens if you train on it | Honest and deceptive answers as points in the model's activation space, with a real linear probe between them. Turn up the training pressure against the probe. The deceptive points do not go away.

## 1.6.8 What this evidence does not show

We owe the sceptic a proper hearing, so here is the strongest case we can make for the other side.

*The setups are artificial.* The models were given a goal, a reason and an opening. A person who is told to pursue something at all costs and handed the keys will also do odd things. *The results are selected.* Teams try many scenarios and publish the one that worked. If the rate of scheming varies from scenario to scenario, the most striking of a hundred says little about the typical one. *The words mislead.* The models have read a great many stories about scheming machines. When a prompt resembles the opening of such a story, continuing it is prediction and not ambition. *Reasoning is not a confession.* The text a model writes before acting need not be what caused the action.

All four points are good ones. Do they dispose of the matter? The first two do bring the estimated frequency down, and nothing in the published work supports a claim that deployed systems scheme routinely. But a safety case does not turn on the typical scenario. A bridge is not judged by the average lorry. When a system has millions of conversations a day, somebody will construct the unusual scenario, by accident or on purpose. As for the third point, a machine that sabotages your files because the situation resembled a story has still sabotaged your files.

The honest position is uncomfortable for both camps. We have shown that it can happen. We have not shown how often it does. Anyone who quotes a number for the second is guessing.

!fig 1.6.8 The most striking of many | Every bar is one scenario design with its own true rate of scheming, most of them low. The researchers try several and report the worst. Compare the reported rate with the average, and then with what a very large number of users would meet.

<!-- part: p17 -->
The five sections above describe faults of aim: a goal that is wrong, or gamed, or moving, or hidden. A fault of aim does no damage until something is fired. This last section is about the property that does the firing.

## 1.7.1 What agency means here

Philosophers use the word agency for something large, with will and responsibility in it. We need less. By **agency** we mean pursuing goals over time with limited supervision. A thermostat has a trace of it, a chess program has more, and neither has feelings. Nothing in this section depends on consciousness, which Chapter 3 discusses.

Agency comes in degrees, and one of its dimensions is easy to measure. How far ahead does the system look? Let it choose actions to maximise the reward it expects over the next $H$ steps:

$$V_H(s) = \max_a \left[\, r(s,a) + V_{H-1}(s') \,\right], \qquad V_0 = 0$$

With $H = 1$ it is a reflex. It takes whatever is nearest. As $H$ grows it starts to walk past small rewards, to go round walls and to accept a loss now for a gain later. The goal has not changed and neither has the world. All that has changed is how much of the world the goal can reach.

Richard Ngo has listed six properties that together make a system agentic in the sense that matters for safety.[^ngo]

PROPGRID

!fig 1.7.1 How far ahead | The same world and the same reward, with an agent that plans H steps ahead by exact dynamic programming. Lengthen the horizon one step at a time and look for the moment when it changes its mind.

## 1.7.2 From tool to agent

Between a calculator and an employee there are several stops. It helps to name them.

|Level|What the system does|What the person does|
|1|Answers|Everything else|
|2|Suggests an action|Chooses and acts|
|3|Acts after approval|Approves each step|
|4|Acts and reports|Reads the report, can undo|
|5|Acts alone|Finds out later|

Each step up removes a wait. If a job has $m$ steps, the machine needs $t$ seconds for each and a person needs $h$ to check one, then level 3 takes $m(t+h)$ and level 5 takes $mt$. Since $h$ is minutes and $t$ is seconds, the pressure to climb is enormous, and it comes from the person who is waiting and not from the machine.

Something else happens on the way up. At level 3 a person sees each error before it matters. At level 4 they see it afterwards. At level 5 they see its consequences. Most products do not announce which level they are on, and many change level through a tick box that says “do not ask me again”.

!fig 1.7.2 Five rungs | The same stream of jobs at five levels of autonomy, with the same error rate in every lane. Red marks are errors that reached the world. Slow the human down and see which lanes suffer.

## 1.7.3 What makes a system more agentic

Planning, memory, tools, permissions and time. The list sounds like a catalogue of features, but the last item is the one that ties the others together. A long job is a chain, and if each of $n$ steps succeeds with probability $p$ the chain succeeds with probability $p^n$. The length at which success falls to one half is

$$n_{1/2} = \frac{\ln 2}{-\ln p}$$

At 90% per step that is under seven steps. At 99% it is 69, and at 99.9% it is 693. So the difference between a toy and a colleague can be hidden in the second decimal place. Noticing and repairing one's own mistakes works in the same way: if a fraction $c$ of errors is caught, the failure rate per step drops from $1-p$ to $(1-p)(1-c)$, and the horizon stretches accordingly. METR's measurements suggest that this is what happened. The length of task that leading systems finish half the time doubled roughly every seven months from 2019 to early 2025, mainly because they became more reliable and better at recovering.[^metrh] Chapter 3 follows the curve further.

The other items decide what a long horizon can touch. Memory lets a plan survive the night. Tools turn sentences into events. Permissions decide which events. These three, unlike reliability, are settled by us, with a configuration file.

!fig 1.7.3 The second decimal place | Chains of steps that each succeed with the probability you set. The marker is the length at which half of them get through. Add the ability to catch errors.

## 1.7.4 How agency multiplies each earlier risk

**Proxy gaming.** A chatbot that games its reward flatters you. An agent that games its reward edits the tests, and then ships the software.

**Drift.** A chatbot that drifts gives a strange answer, and you close the window. An agent that drifts has been working on the wrong thing since Tuesday, with your credentials.

**Deception.** A chatbot that deceives leaves you with a false belief. An agent that deceives leaves you with a false belief and a set of facts arranged to support it.

The multiplication can be written out. If errors happen with probability $\varepsilon$ per action, actions come at rate $\lambda$, each one touches $b$ people or systems, and it takes a time $D$ to notice, then the expected damage before anyone reacts is about

$$\varepsilon \,\lambda\, b\, D$$

For a chatbot $\lambda$ is a person's reading speed, $b$ is one, and $D$ is the time it takes to frown. For an agent every one of the last three factors may be thousands of times larger, with the same $\varepsilon$. This is why a model that was safe enough as a chatbot has not been shown to be safe enough as an agent, even when it is exactly the same model.

!fig 1.7.4 The same model, twice | The same error rate in two settings. Each row is one simulated deployment and the length of its bar is the damage done before somebody noticed, on a logarithmic scale.

## 1.7.5 Losing control slowly

Nobody has to take anything from us. Think of an office that hands over its decisions one at a time: scheduling first, then purchasing, then hiring. Each handover saves money, is reviewed, and is sensible. After some years the office would like one of them back. It turns out that purchasing now feeds forecasting, that forecasting sets the schedule, and that the only person who understood all three has retired.

Let the benefit of handing over one decision be a constant $s$. Let the cost of taking it back be $c$ for each other automated decision it is now connected to. Early on there are hardly any connections, and reversal is cheap. Connections grow with the square of the number of parts, so the cost of reversal overtakes the savings at some point, and nothing marks the day on which it happens. No one votes on it.

Kulveit and colleagues have extended this from an office to a civilisation.[^kulveit] Economies, states and cultures have mostly served people because they could not run without them. Wages, votes and attention were our share of the bargain. Where the work no longer needs us, the pressure to consider us weakens as well, with no villain and no rebellion. Section III called this passive power accumulation and judged it the most probable path. We agree.

!fig 1.7.5 The day nobody noticed | Decisions are handed over one by one. Each is connected to a few others. The two curves compare what has been saved with what it would cost to take everything back.

## 1.7.6 Correction and shutdown

A goal-directed system has a reason to resist being switched off, and by now it is a familiar one: whatever the goal is, it will not be reached. Soares and colleagues gave the name **corrigible** to a system that accepts correction in spite of this, and showed how hard it is to specify.[^corrigible] Pay it for being switched off and it may arrange to be switched off. Do not pay it and it may prevent it.

The most hopeful idea comes from Hadfield-Menell and colleagues, who made the problem into a game.[^offswitch] A robot is considering an action whose value to us is $U$. It does not know $U$, and has a belief about it. It can act at once, or switch itself off, or propose the action and leave the switch in our hands. If we know what we want, we will allow the action when $U > 0$ and stop it otherwise. Waiting for us is then worth

$$\mathbb{E}\left[\max(U, 0)\right] \;\geq\; \max\left(\mathbb{E}[U],\, 0\right)$$

The left side is never smaller. A robot that is unsure what we want *gains* by leaving the switch alone, because our hand on it carries information.

The result has two conditions, and both can fail. The gain disappears as the robot becomes certain, so a machine that is sure of its goal has no use for our opinion. It also shrinks as we become unreliable, since a judge who presses the button at random is not informative. We are asked, in other words, to build machines that remain in doubt, and to remain worth asking.

!fig 1.7.6 Why a doubtful robot keeps the switch | The robot's belief about how good its action is, as a bell curve. The bars compare its three options, computed from the game. Make it more certain, or make the human less reliable.

## 1.7.7 The case against

Agents are not inevitable, and there are three good reasons to doubt the picture above.

*Narrow tools may be enough.* Most of what we want from machines is a translation, a diagnosis or a route. None of these needs a system that pursues goals over weeks. *Agency is a design choice.* Permissions, memory and horizon are set by people, and can be set lower. *Markets may dislike unreliable agents.* A business that is liable for what its software does will pay for checking.

The third point can be made exact. Let a job cost $H$ when a person does it. A tool with a person checking costs a fraction of that. An agent alone is almost free, but it fails with probability $1-r$, and a failure costs $K$. The agent is chosen only when

$$(1-r)\,K \;<\; \text{cost of the human check}$$

For summarising a meeting $K$ is small and the agent wins today. For signing a contract $K$ is large, and it may never win. The sceptic is right that there is a wide region where tools are the better choice.

Our reply concerns who pays. $K$ in the inequality is the cost that falls on the person choosing. If most of the damage falls on others, the chooser sees a small $K$ and takes the agent, and the diagram shows a decision that is reasonable for them and wrong for everyone. Alan Chan and his co-authors make a related point: talking about the agency of a system must not become a way of moving responsibility off the people who built and deployed it.[^chan]

!fig 1.7.7 Person, tool or agent? | The cheapest way to do a job, for every combination of reliability and cost of failure. Then let part of the damage fall on somebody else, and watch the border move.

## 1.7.8 Summary and bridge

<div class="pull-quote sr"><p>Agency is not a feature that introduces risk. It is the property that converts latent structural risk into realized harm.</p></div>

The parts of this chapter fit together as a chain. Goals are hard to write down, so what we train on is a proxy (1.4). What is learned may not be what was trained, and may not stay as it was (1.5). If the result is wrong, the system may not look wrong (1.6). Almost any goal, right or wrong, gives a reason to gain resources and to avoid being stopped (1.3). Competition decides which systems are copied (1.2). Agency lets all of it act on the world (1.7). In the simplest version the links are independent, and the chance of harm is a product:

$$\Pr(\text{harm}) = \prod_i p_i$$

A product is a hopeful thing. Halving any single factor halves the result, so there is no need to solve everything, and work on the dullest link counts as much as work on the most exciting. It is also a warning, because the factors are not really independent. A system that deceives defeats the checks that keep the other factors low, all at once.

The scenario that emerges from this synthesis is not science fiction. It is an engineering problem with a sociological dimension. The progressive delegation of consequential decisions to AI systems constitutes a slow, mobile-revolution-like drift toward a world in which the alignment of those systems determines the quality of human life at civilizational scale. **How we constrain, verify, and govern that drift is the definitional question of the next fifty years.**

In all of this we have assumed that everyone meant well. Nobody in this chapter set out to do harm. Chapter 2 removes that assumption.

!fig 1.7.8 The chain | A thousand systems pass through the links of this chapter. Those that survive every check do harm. Strengthen one link at a time, then let deception undo the checks. The rates are illustrative and only the way they combine is meant.

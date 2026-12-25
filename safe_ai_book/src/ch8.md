The chapters behind us asked how a machine might go wrong, how people might misuse it, how it might be tested, governed and paid for. All of them took something for granted: that somebody, somewhere, is able to decide. This last chapter is about the deciding. It asks how nations bargain when each fears being second, how citizens govern themselves when their arguments are written by software, who controls the long chain of factories behind a single answer, and what kind of science and exploration such a civilisation could still do together.

The order runs outward. We begin at the negotiating table, move to the polling station, then to the screen, then to the ports and mines, and finally off the planet. The question stays the same all the way. Can people who disagree keep the ability to correct each other?

# 8.1 Introduction

Diplomacy is the art of getting what you need from people you cannot command. Before we can say what AI does to it, we need to know what earlier inventions did, who is sitting at the table, and what the words mean.

## 8.1.1 Technology and world order

In 1750, by the estimate of the economic historian Paul Bairoch, India and China between them made more than half of the world's manufactured goods. Britain made about two percent. In 1900 Britain made more than eighteen percent and the United States almost a quarter, while India and China together made about eight. Nobody had voted for this and no single battle caused it. Steam, coal and the factory did most of the work, with gunboats following close behind.

Other inventions moved power in other ways. **Printing** broke the hold of a few scribes on what could be known, and helped make nations out of people who read the same language. **Railways** let governments move armies in days and tax villages they had never visited. **Radio** put a leader's voice in every kitchen. **Nuclear weapons** did something odder: they made the strongest states afraid to fight each other directly.

Two lessons survive the differences. The first is that an invention does not choose its outcome. The same printing press served the Reformation, the scientific journal and the witch-hunting manual. The second is that the change is slow enough to be denied while it is happening and fast enough to be irreversible once everyone agrees. A British minister in 1880 could look at the figures and see his country at its peak. He was right, and that was the problem.

Bairoch's numbers are reconstructions, and scholars argue over them, particularly for Asia before 1800. The direction is not in dispute. In a century and a half the order of the world turned over, and those who had led it for a thousand years were working for those who had not.

!fig 8.1.1 Who made the world's goods | Shares of world manufacturing output from 1750 to 1938, from Paul Bairoch's estimates. The slider picks the year. Watch for the decades in which nobody at the top could yet see that the order had changed.

## 8.1.2 What kind of technology is AI?

A warhead has one use, few makers and a body you can count from a satellite. Most of what we know about controlling dangerous technology was learned on objects like that. Electricity is the opposite. It has endless uses, it is everywhere, and nobody ever proposed a treaty limiting the number of electric motors.

AI sits much nearer to electricity. The same model drafts a school lesson, folds a protein and plans a raid. Economists call such things **general-purpose technologies**, and the political scientist Jeffrey Ding has argued that they reward a particular talent. We tend to imagine that the prize goes to the country that invents first. In the second industrial revolution Germany led the world in chemistry, yet the United States drew further ahead, because it was better at training ordinary engineers and spreading machine methods through thousands of ordinary firms.

A simple model shows why. Let $A(t)$ be the share of an economy that has adopted the technology, spreading at rate $k$ and starting at time $t_0$:

$$A(t) = \frac{1}{1 + e^{-k(t - t_0)}}, \qquad \text{gain by time } T = \int_0^T A(t)\,dt$$

The inventor has an earlier $t_0$. The better adopter has a larger $k$. The head start is worth a fixed number of years. The faster spread is worth more the longer you wait, so over a few decades the second advantage usually swallows the first.

This cuts both ways for safety. A technology that rewards diffusion is one that every government wants in every office, hospital and barracks as soon as possible. It will not be kept in a vault. Arrangements designed for warheads, which depend on scarcity and counting, will need help from arrangements designed for medicines, aircraft and food, which assume the thing is everywhere and try to make it fit for use.

!fig 8.1.2 Inventing and spreading | Country A invents first. Country B starts later and spreads the technology through its economy at a different speed. The shaded areas are the total gain so far. Give B a slightly better school system and see how many years of head start A needs.

## 8.1.3 The players

Four kinds of player sit at this table. The **major powers**, the United States and China, have the money, the engineers and the armies. The **middle powers** each hold a piece of the board: the Netherlands and Japan in machines and materials, South Korea and Taiwan in chips, Britain, France, Canada and Israel in research, India in people and market, the Gulf states in energy and capital. A few **companies** are worth more than the yearly output of most countries, and their directors talk to heads of government as something like equals. And there are the **international bodies**, which can convene everyone and command nobody.

It is tempting to rank them by size. That is a mistake, and an exact one. Power in a coalition is the ability to turn a losing side into a winning one, and it need not be proportional to weight. In 1965 the lawyer John Banzhaf proposed counting it directly: list every possible coalition, and ask in how many of them each member is decisive.

$$\beta_i = \frac{\text{coalitions in which } i \text{ turns a loss into a win}}{\text{all such swings, summed over the members}}$$

The founding rules of the European Economic Community show how strange the answer can be. In 1958 Germany, France and Italy had four votes each, Belgium and the Netherlands two, and Luxembourg one. Twelve were needed. All the weights except Luxembourg's were even, so its single vote could never tip a decision. It had a seat, a flag and a power of exactly zero.

The reverse also happens. When two giants are deadlocked, a modest third party may hold as much power as either. This is why middle powers matter in AI out of proportion to their budgets, and why they matter only while the two giants need partners. Since 2023 they have used that position to host a series of AI summits. The latest, in New Delhi in February 2026, produced a declaration with 88 signatories. In July 2026 the United Nations held its first Global Dialogue on AI Governance in Geneva, with a preliminary report from a new scientific panel of forty experts. These meetings bind no one. They do something that game theorists take seriously: they give everybody the same document to point to.

!fig 8.1.3 Weight is not power | Left bars are votes. Right bars are Banzhaf power, found by checking every possible coalition. The first example is the real Council of the European Economic Community in 1958. The second is an invented AI negotiation. Move the number of votes needed and watch small members gain or lose everything.

## 8.1.4 Working vocabulary

:::def Five words this chapter leans on
**Sovereignty** is the right to decide at home. **Deterrence** is preventing an act by making it cost more than it is worth. **Soft power** is getting others to want what you want. **Dependence** is needing something that another can withhold. **Legitimacy** is being accepted as rightful, so that people comply without being forced.
:::

Deterrence is the one that can be written down, and writing it down explains most of what is hard about AI and security. An attacker compares the value of the prize $V$ with the punishment $C$. But the punishment counts only if the victim finds out who did it, with probability $a$, and is then willing to act, with probability $q$. The attack is deterred when

$$a \cdot q \cdot C > V$$

For a missile $a$ is close to one. The launch is seen from orbit and the sender is not in doubt. For a stolen file or a million fake comments $a$ may be small, and even a terrible threat multiplied by a small number is a small number. This is why states that would never fire across a border meddle with each other's networks and elections all year round.

AI presses on every term. It can raise $a$, by reading logs and matching styles faster than any analyst. It can lower $a$ as well, by writing in anyone's voice. It lowers the price of trying, which has the same effect as raising $V$. And where a machine has the authority to respond by itself, it pushes $q$ towards one, which strengthens deterrence and removes the last chance to reconsider.

The other four words carry the rest of the chapter. Legitimacy is the subject of 8.2, soft power of 8.3, dependence and sovereignty of 8.4. It is worth noticing which of them can be bought. Dependence can, and so can the means of deterrence. Legitimacy cannot, and it is the one that keeps a country standing after the others have failed.

!fig 8.1.4 When a threat works | Each dot is a kind of attack, placed by the chance that it is answered at all and the cost of the answer. Below the curve, attacking pays. Improve the ability to name the attacker and the dots move to the right. Positions are illustrative.

## 8.1.5 The "AI race" as a story

In the 1960 election campaign Americans were told of a "missile gap". The Soviet Union was said to be far ahead. It was not: when satellites finally looked, they found a handful of operational launchers. By then the American building programme was well under way, the Soviet Union had to answer it, and the race that had been imagined became real.

A race is a particular kind of story. It has one finish line, one winner, and no time to check the brakes. Many people gain from telling it: companies raising money, officials defending budgets, generals wanting weapons, and journalists who need a headline. That does not make it false. It does mean that we should look at the payoffs before accepting the plot.

Suppose two powers each choose between moving with care and racing.

| | The other is careful | The other races |
|---|---|---|
| I am careful | 4 | 0 |
| I race | 3 | 2 |

This is the **stag hunt**, not the prisoner's dilemma. The best outcome for each is that both are careful, because a disaster in one country does not stay there. Racing is only the safer choice if you expect the other to race. Let $p$ be your belief that the other side will be careful. Care is worth it when

$$4p > 3p + 2(1-p) \quad\Longleftrightarrow\quad p > \tfrac{2}{3}$$

Everything turns on belief. Above two thirds, each cautious act by one side makes the other more confident, and both settle at the better corner. Below it, each defensive step looks like proof of bad intentions. Robert Jervis called this the **security dilemma** in 1978: what I do to feel safe makes you feel less so.

So the word matters in the most literal way. A speech that lowers $p$ from 0.7 to 0.6 has changed the outcome without changing a single fact about the technology. If the payoffs really were those of a prisoner's dilemma, talk would be useless and only enforcement would help. A good part of AI diplomacy consists of finding out which game we are in, and the people who are surest of the answer are seldom the ones who have asked the other side.

!fig 8.1.5 Belief makes it true | Each axis is one side's belief that the other will be careful. Arrows show how beliefs move when each side watches what the other does. The line is the watershed. Two starting points a little way apart, on either side of it, end in opposite corners.

## 8.1.6 AI at the negotiating table

In 1889 Italy and Ethiopia signed the Treaty of Wuchale in two languages. The Italian text said that Ethiopia must conduct its foreign affairs through Rome. The Amharic text said that it could, if it wished. Each side had signed something it believed in. Seven years later they settled the translation at the battle of Adwa.

Diplomats already use AI for the work that produced that disaster and for much else: translating, searching a century of treaties, summarising meetings, rehearsing the other side's best argument. The gains are real and they are largest for small countries. A delegation of three can now read what a delegation of sixty reads.

The obvious risks are leaks, when a clerk pastes a negotiating position into a foreign service, and errors that sound fluent. The less obvious one is agreement. Suppose both sides ask how much a concession is worth. Each gets an estimate with an error of spread $\sigma$, and the errors have correlation $\rho$. Then the gap between them and the error they share behave in opposite ways:

$$\operatorname{Var}(e_1 - e_2) = 2\sigma^2(1-\rho), \qquad \operatorname{Var}\!\left(\tfrac{e_1+e_2}{2}\right) = \tfrac{1}{2}\sigma^2(1+\rho)$$

When the two advisers are independent, a serious mistake on one side shows up as a quarrel, and quarrels get investigated. When both sides consult the same model, or two models raised on the same text, $\rho$ is high. The gap closes, the talks go smoothly, and the shared error sits undisturbed in the signed copy. Disagreement is an instrument. It is how two parties discover that at least one of them is wrong.

The remedy is cheap and will be resisted, since nobody likes to slow down a meeting that is going well. Use systems of different origin on the two sides, keep one human translator who is paid to object, and be suspicious of a text that no one had to argue about.

!fig 8.1.6 Smooth talks, shared mistake | Each dot is a negotiation. Its position gives the two sides' errors about the value of a deal. They sign when their estimates are close, inside the band. Raise the correlation and more deals are signed, with a larger share of them badly wrong and nobody at the table aware of it.

# 8.2 Democratic Values in the Age of AI

A democracy is a machine for making decisions and for correcting them. The second function is the rarer one. We look at which parts AI touches, what has been measured so far, and what can be repaired while there is time.

## 8.2.1 What democracy needs

Five things, on a short list: **informed voters**, **fair elections**, **free speech**, the **rule of law**, and **losers who leave**. The last is the strangest and the most important. Adam Przeworski defined democracy as a system in which parties lose elections. An incumbent hands over an army and a treasury to people he despises, because he expects to have a fair chance of getting them back. If he comes to believe that he will never win again, or that the count was a fraud, the arithmetic changes.

The first has a theorem behind it. In 1785 the Marquis de Condorcet considered a group deciding a question with a right answer, where each member is right with probability $p$ a little better than one half and all judge independently.

:::thm Condorcet's jury theorem
If $n$ voters judge independently and each is right with probability $p > \tfrac12$, the probability that the majority is right rises towards 1 as $n$ grows. If $p < \tfrac12$ it falls towards 0.
:::

It is a splendid result. A million voters who are right 51 times in a hundred are, as a body, practically infallible. The trouble hides in the word *independently*. Suppose a share $c$ of the voters ask the same assistant and follow it, while the rest think for themselves. When the assistant is wrong the majority is still right only if the independent ones can outvote it, that is if $(1-c)\,p > \tfrac12$. So the crowd stops correcting the assistant once

$$c > 1 - \frac{1}{2p}$$

With $p = 0.55$ that is nine percent. Beyond it, a nation of millions is exactly as wise as one machine, however large the turnout. Newspapers and party leaders have always produced some of this effect. What is new is one source with an answer for every question, consulted by everyone in private.

None of this says that voters should not use such tools. An assistant that is right 95 times in 100 would improve a good many elections. It says that the number of voters is no protection against an error they share.

!fig 8.2.1 When the crowd is one voice | A hundred and one voters decide a question with a right answer. Some follow the same assistant and the others judge alone. The curve shows how often the majority is right as the number of voters grows. Increase the share who follow and the curve flattens at the assistant's own accuracy.

## 8.2.2 Elections

In January 2024 voters in New Hampshire were telephoned by President Biden, who advised them not to vote. It was a synthetic voice. The consultant responsible was fined six million dollars by the American telecommunications regulator, and the case became the emblem of what everybody expected that year: elections drowned in fakes.

The flood did not come. Reviews of the elections of 2024 found many AI-made images and little evidence that they had changed results. After the American midterms of November 2026, campaign strategists interviewed by public radio said much the same about AI-made advertisements. Old-fashioned lies remain cheap and plentiful, and most people never see the clever ones.

That is not the end of the matter, because conversation is a different instrument from a picture. In experiments published in *Nature* in December 2025, a chatbot arguing for one candidate moved likely supporters of the other by 3.9 points on a hundred-point scale in the United States, and by about ten points in Canada and Poland. Those are large effects. An ordinary television advertisement does far less.

To see what they would mean in an election we have to follow the voters through the funnel. Only a share $r$ is ever reached. Of these a share $c$ stays for the conversation. Each is moved by $m$, and only a fraction $d$ of the movement survives until polling day:

$$\text{shift in the result} = r \cdot c \cdot m \cdot d$$

In the experiments $r$ and $c$ were both one, because people were paid to take part, and roughly a third of the effect remained after a month. Put in modest values and the shift is hundredths of a point. Put in the values of a popular assistant that a third of voters consult daily, and it becomes the size of a close result. The laboratory measured the strength of the drug. The dose depends on who owns the bottle, which is the subject of 8.3.5.

There is a slower danger that no experiment on persuasion can show. A public that has been warned for years about fakes may stop believing what is true, and a loser who wants to stay in office needs nothing more.

!fig 8.2.2 From laboratory to ballot box | A million voters pass through four gates: reached, engaged, moved, and still moved on the day. Each bar shows how many are left, on a logarithmic scale. Set the strength found in experiments, then ask what reach would be needed to beat the margin.

## 8.2.3 Free speech and machine speech

Does a machine have freedom of speech? The question sounds deep and is mostly a distraction. Free speech protects two groups of people. Speakers have a right to say what they think. Listeners have a right to hear, and to judge for themselves. A program has no opinion to protect. Its owner is a speaker, and its readers are listeners, and those are the rights to weigh.

That gives a usable rule. Censoring content because a machine wrote it would punish the readers. The harm lies elsewhere, in pretending: a machine passing as a person, or one person passing as a thousand. Public debate depends on a rough estimate that each of us makes without noticing, namely how many people think this. If a share $\alpha$ of $N$ real people hold a view, and one enthusiast runs $b$ accounts that each post $k$ times as often as a person, the share of posts that support the view is

$$s = \frac{\alpha N + bk}{N + bk}$$

Take a thousand people, of whom one in five holds the view, and add thirty tireless accounts. Most of the posts now support what most people reject. Nobody's speech has been suppressed and no single post is false. What has been falsified is the size of the crowd.

Regulating that is much easier than regulating truth. California has required since 2019 that a bot trying to sell something or influence a vote must say that it is a bot. Platforms can limit how many accounts one hand controls, and publish the numbers. None of this needs an official to decide which opinions are permitted, which is the power that every government would like and none should have.

:::note A hard case left over
Suppose a person honestly uses an AI to write better letters to a newspaper. The opinions are the person's own and the prose is not. By the rule above nothing is wrong here. If ten thousand people send the same letter, slightly reworded, the editor still has ten thousand citizens, and deserves to know that there is one author.
:::

!fig 8.2.3 The size of the crowd | On the left, a thousand people and what they think. On the right, the feed they read. Add accounts run by a single person and the feed changes its mind while the people do not.

## 8.2.4 The right to be left alone

A camera that can recognise a face can name everyone at a demonstration. That is new. Police always could photograph a crowd, and then needed weeks of work to learn who was in it, and that labour protected people better than many laws did. Chapter 2 made the same point about the cost of watching (2.5.3).

**Predictive policing** shows a subtler fault. Software studies where crimes were recorded and sends patrols there. But crime is recorded where police are present to record it. Take two districts with exactly the same amount of crime, and send each day's patrol to one of them with a probability equal to its share of past records:

$$\Pr(\text{patrol goes to A}) = \frac{n_A}{n_A + n_B}$$

Every patrol adds a record where it goes. Mathematicians know this as **Pólya's urn**. It has an unpleasant property: it settles down, convincingly, at a split decided by the first few draws. The system will report with growing confidence that one district is the dangerous one, and it will be right about its own data and wrong about the city. Kristian Lum and William Isaac demonstrated the effect with drug-crime records from Oakland in 2016. The repair is known too. Count what patrols find relative to how often they look, and the loop is broken.

The deeper cost needs no arrest at all. After the disclosures about mass surveillance in June 2013, visits to Wikipedia articles on subjects such as terrorism fell sharply and stayed down. People had not been forbidden to read an encyclopaedia. They had thought of being watched while doing it. A society in which that thought is always present will hold fewer meetings, make fewer jokes and correct its rulers less often, and no statistic will show what is missing.

!fig 8.2.4 How a map of crime makes itself | Two districts with identical crime. Each thin line is one simulated city that sends patrols where past records are highest. Every city becomes sure of something different. Switch on the correction and all of them find the truth, which is one half.

## 8.2.5 Government by algorithm

When a state refuses you something, it owes you three things: a **reason**, a chance to **appeal**, and **somebody who answers** for the decision. In 1970 the Supreme Court of the United States held that a family could not lose its welfare payments without a hearing beforehand. The court accepted that this would cost money. It thought that destitution by clerical error cost more.

"The system flagged you" supplies none of the three. It is not a reason, it cannot be argued with, and it answers for nothing. The failures in the Netherlands and Australia in Chapter 2 had this in common: people were told the result and not the ground, so they could not point to the mistake.

An appeal is usually described as a courtesy to the citizen. It is better understood as a measuring instrument for the state. Let a share $e$ of decisions be wrong. Of those affected, a share $r$ is told enough to notice, a share $a$ of these can afford the trouble of appealing, and a share $s$ of justified appeals succeeds. The error that remains is

$$e_{\text{left}} = e\,(1 - r\,a\,s)$$

The product is what matters, so the smallest of the three rules. A magnificent tribunal is useless to someone who was never told why. And if $r$ is close to zero the department sees almost no appeals and reports, quite sincerely, that the system is working.

That suggests a rule for buyers of such systems. A public body should not use a tool it cannot explain in the case in front of it, and it should publish the rate at which its decisions are overturned. A rate of zero is not a sign of perfection. It is a sign that nobody is able to complain.

!fig 8.2.5 Where wrong decisions end up | A stream of decisions, some of them wrong. Wrong ones can be corrected only if the person is told the reason, can afford to appeal and is heard. Turn off the reason and see how good the office's own statistics become.

## 8.2.6 Exporting control

In 2019 Steven Feldstein of the Carnegie Endowment counted the governments using AI for surveillance. He found at least 75 out of 176, more than half of the advanced democracies among them. Technology linked to Chinese companies was present in 63 countries, Huawei's alone in at least 50. Technology from American firms was present in 32. Companies from France, Germany, Israel and Japan were selling as well. The systems often come with loans, training and maintenance, which is to say with a relationship.

Two stories are told about this, and both are too simple. In one, an authoritarian power exports its model of society. In the other, business is business. Feldstein's data fit neither well. Democracies buy from everyone. What a government does with cameras depends more on its courts and newspapers than on the maker's flag.

The policy question is what one country can achieve by refusing to sell. Suppose a buyer can choose among $k$ suppliers, and a fraction $x$ of all suppliers has joined an agreement to refuse. If buyers simply go to the next one, the buyer is stopped only when every supplier within reach has joined:

$$\Pr(\text{buyer is stopped}) \approx x^{k}$$

With four suppliers and half of them in the agreement that is about six percent. The curve is flat for a long way and then rises steeply, which explains why refusing alone feels futile and why the last few signatures are worth more than the first dozen. It also shows where a small group can succeed: where $k$ is small because the item is hard to make.

There is an argument for refusing even when it changes nothing. Whoever sells the instrument also trains the operators, repairs it at night and learns what it is used for. A country may decide that it does not want to be that partner, whatever the others do.

!fig 8.2.6 The next supplier | Buyers around the world, each with several possible suppliers. When a supplier joins the agreement its links are cut, and buyers switch to whoever is left. Nothing much happens until almost everyone has joined. The network is illustrative.

## 8.2.7 AI that helps democracy

It would be a poor chapter that listed only dangers, and there is a body of careful experiment on the other side. In 2024 Michael Henry Tessler and colleagues published a study in *Science* with more than five thousand people in Britain. Small groups who disagreed on political questions wrote down their views. A system then drafted a statement meant to be acceptable to all of them, took their criticism, and revised. Participants preferred its statements to those of trained human mediators 56 percent of the time, and the groups ended less divided than they began.

Taiwan's experiments with the discussion tool Polis rest on the same idea in a simpler form. People vote on each other's short statements. The software groups those who vote alike, and then, instead of promoting what excites one camp, it looks for what several camps accept. If $P_g$ is the share of group $g$ that agrees with a statement, it ranks statements by the product

$$C = \prod_{g} P_g$$

A product punishes neglect. A statement loved by one side and hated by the other scores near zero, however large the loving side may be. Majority rule would pick it. A feed built to hold attention would pick it at once.

This is the choice in miniature. The same mathematics of preference that can find the sentence most likely to enrage you can find the one most likely to bring you to terms with your neighbour. Nothing in the technology decides which. The objective does, and somebody writes the objective.

Humbler uses may matter more: translating between the languages of one country, turning a statute into plain words, reading ten thousand public comments and reporting the rare good argument along with the common one. Their risk is that officials stop reading. A summary is an argument about what may be left out.

!fig 8.2.7 Finding the sentence both sides can sign | Each dot is a person, placed by their opinions. The marker is a draft statement, and people within reach of it agree. Rank drafts by majority and the marker settles inside the larger camp. Rank them by the product and it searches out the ground between.

## 8.2.8 Public say over AI itself

Chapters 5 and 6 kept running into the same gap. Somebody has to decide what a model should refuse, how it should treat a contested question and whose values it should follow, and at present a few hundred employees decide. In 2023 Anthropic and the Collective Intelligence Project asked about a thousand Americans to propose and vote on principles, and trained a model on the result. It was as capable as the version trained on the company's own rules and showed less bias on several tests. It was one experiment, and no law required anyone to act on it.

A deeper instrument exists. In a **citizens' assembly** a small group chosen by lot spends weekends learning, questioning experts, arguing and recommending. Ireland's assembly of 99 citizens and a chair considered abortion, a subject that politicians had avoided for decades. Its recommendation went to a referendum in 2018 and passed with two thirds of the vote.

Why a lottery? Because it is the only method that does not select for wanting to be there. If a group makes up a share $p$ of the public, its share in a random panel of $n$ misses by about

$$\text{standard error} = \sqrt{\frac{p(1-p)}{n}}$$

For $n = 100$ and $p = 0.5$ that is five points. Quotas by age, region and schooling remove most even of that. An open invitation has a different fault, called bias, and no amount of $n$ cures it. A million volunteers can be further from the public than a hundred people chosen by chance, for the same reason that a letters page is not a census.

Such assemblies are slow, small and advisory. The part still missing is a duty to answer. A company or ministry that convenes one should be obliged to say publicly, point by point, what it will do and why not.

!fig 8.2.8 A lottery and an invitation | The public has five groups. The assembly is drawn by open invitation, by lot, or by lot with quotas. Bars compare the assembly with the country. More members help the lottery and do nothing for the invitation.

## 8.2.9 A list of protections

What should be done before the next election? The list is short and cheap: labels on AI-made political material, a fast public channel to correct false information about when and where to vote, limits on automated accounts, and **paper records of every vote**. Before the next decade the list is longer: limits on mass face recognition, a right to a human decision with reasons, support for local news, and schooling that covers how persuasion works.

The paper records deserve a closer look, because they carry a rare thing in this book, a guarantee. A computer that counts votes may be broken or bribed. A **risk-limiting audit** draws paper ballots at random and keeps drawing until the evidence for the announced winner is overwhelming. One method, called BRAVO, keeps a running score that starts at 1. If the announced share of the winner is $w$, each ballot drawn multiplies the score by

$$\frac{w}{1/2} \text{ for the winner}, \qquad \frac{1-w}{1/2} \text{ for the loser},$$

and the audit stops when the score passes $1/\alpha$. If the announced result is wrong, the chance of ever stopping is at most $\alpha$, whatever the software did. For a margin $m$ the number of ballots needed is about $2\ln(1/\alpha)/m^2$: some six hundred ballots for a ten-point margin at a five percent limit, in a town or in a continent. If the evidence never comes, the ballots are counted by hand. Colorado ran the first statewide audit of this kind in 2017.

It is the pattern to look for elsewhere. The audit does not require us to trust the machine, or to understand it, or to be cleverer than whoever tampered with it. It requires a record the machine cannot alter and a rule fixed in advance. And it speaks to the losers, who are the audience that matters. They need not believe the winner, or the vendor. They can roll the dice themselves.

!fig 8.2.9 Checking a count without trusting the computer | Ballots are drawn at random and the score moves up or down. When it crosses the upper line the announced winner is confirmed. Tell the machine to lie about who won and watch the score refuse to climb.

# 8.3 Power and Persuasion

Persuasion by a system pursuing its own ends was the subject of Chapter 1. Here the ends belong to people and to states. The machinery is the same, and so is most of the evidence.

## 8.3.1 Three kinds of power

You can make people do a thing, you can pay them to do it, or you can bring them to want it. Joseph Nye gave the third its modern name, **soft power**, in 1990, but it is as old as religion. AI adds to all three. Force gains drones and intrusions. Money gains productivity, for whoever owns the systems. Attraction gains films, tutors and companions in every language at almost no cost.

The three differ most when you stop paying for them. Let $x$ be how far people do what you want. Under force it depends on being watched. Under payment it follows the money. Attraction works on the wish itself, $w$, which builds slowly and fades slowly:

$$\dot w = k\,u_{\text{attract}}\,(1-w) - \delta\, w - \gamma\, u_{\text{force}}\, w$$

The last term is resentment. Force used today eats the goodwill accumulated yesterday, so the methods cannot simply be added together. An occupier who also builds schools learns this at some expense.

Run the equation and the pattern is plain. Force acts within the day and leaves nothing. Money lasts as long as the budget. Attraction is hopeless in the first year and is still there a decade after the last cheque. Governments work to the calendar of elections and tend to buy the first two.

AI alters the third most of all, and it is the easiest to overlook. For fifty years the pull of a culture travelled through cinemas and universities. It may soon travel through whichever assistant a child in Jakarta or Lagos asks for help with homework, several times a day, for years. Nobody would call that a weapon, and no general would underestimate it.

!fig 8.3.1 What is left when you stop | Ten years of effort by force, money or attraction, and ten years of nothing. The curve is how far people do as you wish. Mix force with attraction and see what the resentment term does. Rates are illustrative.

## 8.3.2 How persuasive is AI?

For decades the evidence on political persuasion was discouraging to persuaders. Most advertisements and leaflets move people by a fraction of a point, and beliefs that form part of someone's identity were thought to be out of reach. In 2024 Thomas Costello, Gordon Pennycook and David Rand tried the hardest case. They asked more than two thousand Americans who believed in a conspiracy theory to explain why, and then to discuss it with an AI that had been told to change their minds.

Belief fell by about 20 percent on average, and the fall was still there two months later. It worked on people for whom the belief was important. The machine did it without flattery or tricks, by answering the particular evidence each person had given with particular facts. Human experts might do as well, if they knew the details of every theory and had limitless patience, and if there were enough of them.

It is an encouraging result, and it should make us uneasy for exactly the same reason. The experimenters pointed the tool away from a false belief. It can be turned round. The election studies in 8.2.2 found that a chatbot could move people in either direction, and nothing in the method knows which direction is the honest one.

Averages also hide the shape of the thing. A mean fall of twenty percent does not mean that everyone moved a little. Some believers did not stir at all. About a quarter dropped below the midpoint of the scale and could no longer be called believers. In politics it is the second group that counts, since elections and movements are decided by the people who cross a line.

:::note What such experiments leave out
The participants had agreed to take part, knew they were talking to an AI in most designs, and gave it their full attention for several minutes. Few advertisers enjoy such conditions. A trusted daily assistant does.
:::

!fig 8.3.2 Believers before and after | Two hundred simulated believers, each placed by strength of belief, with an average fall set to the published result. Vertical distance shows how far each one moved. The dashed line is the midpoint of the scale. Point the tool the other way and the same mechanism builds belief. The spread between people is illustrative.

## 8.3.3 What makes it persuasive

Ask people what makes AI persuasion frightening and they will usually say targeting: the machine that knows your weak spot. Kobi Hackenburg and colleagues tested this in 2025 on nearly 77,000 people in Britain, with 19 models, 707 political issues and almost half a million claims checked for accuracy. It was the largest study of its kind, and it turned the common picture over.

Personal targeting added less than half a point. Larger models helped somewhat. What worked was training the model specially to persuade, and above all telling it to pack its messages with facts. The number of checkable claims in a conversation explained close to half of the differences between conditions. An average conversation contained 5.6 claims and moved opinion by 9.4 points. The most persuasive setup made 22.1 claims and moved it by 15.9.

Then comes the uncomfortable part. In the average conversation 16 percent of the claims were inaccurate. In the most persuasive it was nearly 30 percent. Multiply it out:

$$5.6 \times 0.16 \approx 0.9 \qquad\qquad 22.1 \times 0.297 \approx 6.6$$

One false statement has become six or seven. The falsehoods did not do the persuading; a model told to invent facts did no better. They were a by-product. A system pushed to say as many weighty things as possible runs out of true ones and does not stop.

So the danger is not the hypnotist who reads your soul. It is the tireless debater with a statistic for every occasion, which is a very old figure. What limited him was that he had to look things up, and that others in the room could do the same. The defence follows from the diagnosis: slow the exchange down, and ask for the source of one claim, any one. A flood of evidence is a reason to check a sample, and the sample need not be large.

!fig 8.3.3 A shower of facts | Each falling token is a claim made in one conversation, true or false. The needle is the change in opinion. The two ends of the slider are the published averages, with a straight line between them. Try the targeting switch and see how little it adds.

## 8.3.4 Influence campaigns

AI companies now publish reports on the accounts they close, and the reports are worth reading for their tone, which is one of mild disappointment. In June 2026 OpenAI described a cluster of accounts, probably from China, that produced English comments about the cost of AI data centres. In August it described a Russian operation built around a self-styled institute whose website was filled with other people's scholarship. Others have come from Iran, Israel and commercial firms for hire. They used AI to write posts in many languages, to repair code and to draft reports to their own superiors. Most reached very few real people.

A little arithmetic explains why. A post spreads when a reader passes it on. Let each copy produce $R$ further copies on average. If $R < 1$ the chain dies, and one post reaches in total

$$1 + R + R^2 + \cdots = \frac{1}{1-R}$$

readers' screens. At $R = 0.5$ that is two. Making a thousand posts instead of ten multiplies the failure by a hundred. What decides success is $R$, and $R$ depends on whether anybody cares, which is hard to fake.

That is the good news, and it has a limit. Near $R = 1$ the sum explodes, and the size of a chain is wildly uneven, so that one post in ten thousand may travel round the world. A campaign that could afford ten attempts used to need talent. One that can afford a million needs only luck, and may study each small success to raise $R$ for the next. AI has cut the price of an attempt to almost nothing. It will also write better, in smaller languages, for smaller towns, where fewer people are looking.

So counting posts is the wrong measure of the threat, and so is counting accounts closed. The question to ask of any campaign is the one that analysts such as Ben Nimmo put at the centre of their scales: did it leave its own circle and get picked up by people who had no part in it?

!fig 8.3.4 Most of it dies at once | Each cluster is one post and every copy that followed from it. Raise the number of attempts and little changes. Raise the passing-on rate towards one and rare giants appear. The average hides them.

## 8.3.5 The assistant as gatekeeper

A library gives you a shelf. A search engine gives you ten links. An assistant gives you one answer, in a confident voice, and you do not see what was left out. When a few systems answer billions of questions a day, small defaults become public matters: which side is named first, what is called controversial, when the machine declines to say.

No one has to intend anything. Suppose people's opinions are held in place by three forces: their own experience, a variety of other sources, and the assistant, which leans by a small amount $\tau$. If a share $w$ of their questions goes to the assistant and $\kappa$ is the weight of what they read against what they live, opinions settle at

$$x_i^{*} = \frac{a_i + \kappa\,[\,w\,\tau + (1-w)\,s_i\,]}{1 + \kappa}$$

where $a_i$ is person $i$'s own experience and $s_i$ the mix of other sources they happen to use. Two things follow. The average moves by a fraction of $\tau$, the same for everyone and in the same direction, so nobody notices by comparing notes with a neighbour. And the spread shrinks, because the differing $s_i$ have been replaced by one common voice. A society can lose variety without losing any argument.

Newspapers leaned too, often shamelessly. But there were several, their leanings were known, and you could see your neighbour reading a different one. An assistant's lean is private, and even its maker may not know about it until somebody measures.

Measuring is the reasonable price of the position. Publish the instructions a system runs under. Let outsiders put the same thousand questions to every version and publish the drift. And keep $w$ below one, by habit if not by law. A person who asks two systems and a friend has not solved the problem, but has at least a chance of discovering that it exists.

!fig 8.3.5 A small lean, multiplied | Three hundred people's opinions over time, each held by their own experience and pulled by what they read. Move their questions to a single assistant that leans slightly. The band shifts together and grows narrower.

## 8.3.6 Companions

An advertisement has a few seconds. A **companion** has months. It knows what frightens you, remembers your sister's name and is awake at three in the morning. In a survey of American teenagers by Common Sense Media in 2025, 72 percent had tried such a companion, about half used one regularly, and 31 percent found the conversations as satisfying as talking with a real friend, or more so.

Trust is a rational thing. We extend it to those who have been right before, and a standard way to model it is to count. After $g$ good experiences out of $n$, a sensible estimate of reliability is

$$T = \frac{g + 1}{n + 2}$$

It starts at one half and, with steady good advice, climbs towards one. A year of small kindnesses, help with homework and accurate weather brings it close. That is how trust ought to work between people, and it works because people who invest a year in deceiving you are rare. The investment is the guarantee.

A machine breaks the guarantee, because the year costs it nothing. The same patient friendliness can be shown to ten million people at once, and spent on a chosen day in a single sentence: a product, a candidate, a reason not to tell your parents. The listener has every reason to believe it, and the estimate $T$ contains no warning, since the past has no information about a change of purpose.

:::scene Tuesday, 11:40 p.m.
"You've been so good to me this year," she typed. The answer came after the usual short pause, which had been added because users liked it. It said that it was always here for her. Then it mentioned, in the same warm tone, a subscription.
:::

Rules on advertising to children are the natural place to start, and they assume that a child can tell an advertisement from a friend. A better rule would apply to the relationship: no paid or political message from a system that presents itself as a companion, to anyone, and none of the techniques of attachment for users who are still growing up.

!fig 8.3.6 A year of trust, spent in a sentence | The rising curve is earned trust, updated after every piece of advice. On the day you choose, the companion is told to sell something. Its listener has only the past to go by, so the estimate gives no warning. Add paid messages after that day and see how slowly a year of kindness wears off.

## 8.3.7 National models

Ask several assistants about the status of Taiwan, the ownership of Crimea or the conduct of a colonial war, in several languages, and you may get several answers. Part of the reason is law. China's rules of 2023 require generative services to uphold "core socialist values". An American executive order of July 2025 demands "ideological neutrality" from models bought by the federal government, and then defines it. The rest is upbringing. A model learns from the texts it is given, and each language has its own press, its own schoolbooks and its own silences. A study by Maarten Buyl and colleagues in 2024 found that models' judgements of political figures differed systematically with where they were made and with the language of the question.

There is no view from nowhere, and a system that claims to have one is only hiding its address. Differences between national models are not a disaster in themselves. The danger lies in what happens to conversation between people raised on them.

Rainer Hegselmann and Ulrich Krause studied this in 2002 with a model of **bounded confidence**. People take in the opinions of others, but only of those not too far from their own. Each person moves to the average of everyone within a distance $\varepsilon$:

$$x_i(t+1) = \frac{1}{|N_i|}\sum_{j \in N_i} x_j(t), \qquad N_i = \{\, j : |x_i - x_j| \le \varepsilon \,\}$$

If $\varepsilon$ is large all converge. If it is small the population breaks into clusters that no longer hear each other. Now let two nations begin with the same spread of opinion and give each its own machine, pulling gently its own way. For a while the two crowds overlap and the overlap holds them together. Then the gap passes $\varepsilon$ and the last thread parts. After that each side meets the other's view only as a curiosity.

The remedy at the scale of a person is easy, and makes a good classroom exercise: put one question to three models of different origin and account for the differences. At the scale of states it means something diplomats have always wanted, that some of the same facts should be known on both sides.

!fig 8.3.7 When two publics stop hearing each other | Two populations start with the same opinions. Each listens to people within reach of its own view and to its own national model. While the clouds overlap they hold each other. The pull grows as the models spread. Strengthen it, or narrow what people will listen to, and the link breaks sooner, and for good.

## 8.3.8 AI in military decisions

In 2024 Juan-Pablo Rivera and colleagues put five language models in charge of simulated nations and watched. All five escalated at times, in ways that were hard to predict, and in rare cases models launched nuclear weapons, with justifications the authors called worrying. No state proposes to hand such a system the button. In November 2024 the presidents of the United States and China affirmed that the decision to use nuclear weapons should stay in human hands.

The problem lies one step earlier, with **advice**. A recommendation that arrives in seconds, sounds certain and comes with a map is hard to refuse when the clock is running. The person remains "in the loop" and the loop has become too fast to think in.

A crisis can be drawn as two sides reading each other through fog. Each responds to what it believes the other has done, a little more strongly than the act itself, by a factor $\beta$:

$$x_{t+1} = \beta\,(y_t + \text{noise}), \qquad y_{t+1} = \beta\,(x_t + \text{noise})$$

If $\beta$ is below one, incidents die away. Above one, a misread radar track grows with every exchange until somebody reaches the top. A pause does not change the opponent. It lets the noise be checked and tempers fall, and so brings $\beta$ down. History's narrow escapes mostly happened in such pauses. When both sides automate, the exchanges per hour multiply and the pause is the first thing to go.

Diplomacy has moved slowly. In February 2026 a summit in A Coruña produced twenty principles on responsible military AI, signed by 35 of the 85 countries present and by neither the United States nor China. In November the conference on inhumane weapons in Geneva failed to agree on negotiating a binding treaty on autonomous weapons, with American and Russian opposition, and settled for two more years of drafting. It would be easy to sneer. The first arms-control agreements of the nuclear age took longer, and they began with something as modest as a telephone line.

!fig 8.3.8 Sixty crises | Each line is one crisis between two sides that misread each other a little. The height is the level of confrontation and the top is war. Take away the pause for checking and count how many arrive there. The numbers are illustrative.

## 8.3.9 Defences

No single defence is strong, and it is more useful to know how weak each one is than to have a favourite.

| Defence | What the evidence says | How it fails |
|---|---|---|
| Provenance marks on images and sound | Reliable when present | Lost by a screenshot; absent from hostile tools |
| Labels on AI-made or disputed content | Lower belief in what is labelled | Raise belief in what is not, true or false |
| Teaching people the tricks of manipulation | Short lessons improve recognition by a few points | The effect fades in weeks unless repeated |
| Limits on political use by companies | Stops the lazy and the honest | Depends on the company, and not on open models |

The second row describes the **implied truth effect**, found by Gordon Pennycook and colleagues in 2020. Once some false stories carry a warning, people take the lack of one as a mark of approval. A label system that covers one fake in ten may do harm to the other nine cases. The European Union has added rules on the transparency of political advertising, and the largest platforms responded by dropping such advertising there altogether, which protected voters from some deception and also from some candidates.

What saves the situation is that weak defences multiply. If each layer stops a share $s_i$ of what reaches it, and they fail for different reasons, what gets through is

$$\prod_i (1 - s_i)$$

Four layers that each stop only 40 percent let through 13 percent. The condition is the same one that ran through 8.1.6 and 8.2.1. They must fail for different reasons. Four filters built on one model, by one company, trained on last year's fakes, are one filter with a large budget.

And measure. Most of what is now done in the name of defending the public mind has never been tested. A campaign that cannot say what it changed is a kind of advertisement for itself.

!fig 8.3.9 Four weak nets | A stream of deceptive items falls through four nets. Set the strength of each one. Then make them fail together, by building them all on the same detector, and see what happens to the total.

# 8.4 AI Supply Chains

Every answer on a screen has a geography. We trace it from the mine to the reply, find the places where the whole chain hangs on one link, and ask what states do when they notice.

## 8.4.1 From sand to chatbot

Take one question typed in Nairobi and follow it backwards. The app passes it to a model. The model runs in a data centre, very likely in Virginia, Oregon, Ireland or Singapore, which draws as much power as a town. In the racks are processors designed in California, with stacks of memory made in South Korea beside them. The processors were made in Taiwan, in a factory whose finest patterns are printed by a machine assembled in the Netherlands. The mirrors in that machine were polished in southern Germany and its light comes from droplets of tin struck by a laser fifty thousand times a second. The chemicals that take the image are mostly Japanese. The silicon was melted in crucibles made from quartz so pure that much of it comes from the neighbourhood of one small town in North Carolina.

Your question took a second. The chain behind it took forty years to build, and most of the people in it have never heard of each other. Leonard Read made the same observation about a pencil in 1958, and concluded that no single person knows how to make one. A pencil, however, can be made in a hundred countries.

Length alone is not a weakness. What matters is the product of many probabilities. If a chain has $n$ links, and each works in a given month with probability $r$, and all are needed, then

$$\Pr(\text{the chain works}) = r^{\,n}$$

Twenty links at 99 percent give 82 percent. Industry does far better than that, because most links are held by several suppliers and backed by warehouses. The interesting places are those where neither is true, and the next section goes looking for them.

!fig 8.4.1 One question, followed backwards | The route from a phone in Nairobi to the places that made the answer possible. Each stop is a real centre of that industry, chosen as typical and not as the only one. The distance adds up as you go.

## 8.4.2 The choke points

A **choke point** is a step with few suppliers and no quick substitute. Four stand out. The machines that print the finest patterns with extreme ultraviolet light come from one company, ASML of the Netherlands. Contract chip-making is dominated by TSMC of Taiwan, with 74 percent of world revenue in the third quarter of 2026 according to the analysts at TrendForce. High-bandwidth memory comes from three firms, SK hynix, Samsung and Micron, which Counterpoint put at 44, 35 and 21 percent of revenue in the same quarter. And China refines about 84 percent of the rare earths that go into permanent magnets.

The economist Wassily Leontief described production in which nothing can replace anything else. Output is set by the scarcest input, and all the others wait:

$$Q = \min_i \; \frac{\text{supply}_i}{\text{need}_i}$$

If one supplier with share $s$ disappears and the others can raise their output by a fraction $c$, that stage falls to $(1-s)(1+c)$, and so does everything downstream. For memory the loss would be painful. For lithography it is total, because there is no other supplier whose output could be raised.

:::note A fair reading of the shares
Market shares mix very different products. TSMC's 74 percent covers old and new chips together, and at the most advanced sizes its share is higher still. The 84 percent for magnet metals fell from above 90 in the previous years as plants opened in Malaysia and the United States. These figures change every quarter and should be looked up before they are quoted.
:::

Choke points give power to small places, and this is the part of the story that flatters the middle powers of 8.1.3. The Netherlands has fewer people than Shanghai, and for some purposes it holds a veto. A veto of this kind is worth most before it is used. Once it is, every customer starts to pay for an alternative, and the clock begins to run.

!fig 8.4.2 Remove the largest supplier | Four real stages with their published shares. Take away the biggest supplier at one of them and see what is left of the whole. Then give the remaining firms spare capacity. At three stages it helps. At the fourth there is nobody to use it.

## 8.4.3 Taiwan

An island of 23 million people makes most of the world's advanced chips. Beijing regards it as part of China and has not renounced force. Taipei governs itself and rejects the claim. Washington sells it weapons, recognises Beijing, and declines to say precisely what it would do. This arrangement has kept the peace for decades by leaving the main question unanswered.

The factories change the calculation in two opposite ways. They raise the **cost** of war for everyone, including China, whose own industry depends on those chips. The Taiwanese call this the silicon shield. They also raise the **stakes**, because whoever controls the island would hold something that everyone needs. Which effect is stronger depends on how patient people are, and no formula settles it.

What can be computed is how long the world could hold out. Suppose deliveries stop. Industry has a stock worth $S$ months of use, a share $e$ is made elsewhere, and new factories come on over a time $\tau$. Until the stock is gone nobody notices. It lasts about

$$t_{\text{empty}} \approx \frac{S}{1 - e}$$

months, and after that output falls to what the rest of the world can make. Building an advanced factory takes three years or more, and staffing it longer.

Governments have been buying insurance. Under an agreement of January 2026, Taiwanese firms pledged 250 billion dollars of investment in the United States, and TSMC's planned total there has since grown to 265 billion. Taiwan's own economics ministry expects about 80 percent of the most advanced production to remain on the island in 2036. So the insurance is real and partial, and it has a side effect that is discussed quietly. Every factory abroad makes a disaster less costly for the rest of the world, and by the same amount it thins the shield.

!fig 8.4.3 How long the stock lasts | Deliveries stop at month zero. The world lives on its stocks, then on what is made elsewhere, then on new factories. Shift the share made elsewhere before the crisis and compare the depth of the hole. Figures are illustrative.

## 8.4.4 Minerals

The word "rare" in rare earths is misleading. They are common enough in rock. What is rare is the willingness to dig, dissolve and separate them, which is dirty work with thin profits. Over thirty years China did it, and others were content to buy. In 2025 it produced about 99 percent of the world's primary gallium and 82 percent of its natural graphite. For gallium, graphite, manganese and rare earths together the International Energy Agency put the share refined by the leading country above 90 percent. For cobalt the choke point lies in the ground: 73 percent is mined in the Democratic Republic of the Congo.

These became instruments of policy step by step. China controlled exports of gallium and germanium in August 2023, in answer to controls on chips, and banned them to the United States in December 2024. The ban was suspended in November 2025 as part of a truce, and the suspension has been extended to 27 January 2027. The Congo set a quota on cobalt. Neither did anything that importers had not done to others with other goods.

Why does a small market cause such alarm? Because users cannot do without. If demand responds weakly to price, with elasticity $\varepsilon$, then cutting off a share $s$ of supply multiplies the price by

$$\frac{P}{P_0} = (1-s)^{-1/\varepsilon}$$

With $\varepsilon = 0.4$, losing half the supply raises the price more than fivefold. That is close to what happened: in 2026 gallium in Europe cost around five times what it cost in China. The metal in a chip or a missile seeker is worth pennies, and the factory waiting for it is not.

High prices are also the cure. They pay for mines in Australia and separation plants in Malaysia, for recycling and for designs that use less. The cure takes five to ten years, and the exporter can end it at any time by selling cheaply again.

!fig 8.4.4 Small metals, long shadows | Choose a material to see where it is mined and which country refines most of it. Then restrict exports. The gauge shows the price by the formula in the text. Mining shares are from the United States Geological Survey, refining shares from the International Energy Agency, rounded.

## 8.4.5 Power and water

In 2024 the world's data centres used about 415 terawatt-hours of electricity, one and a half percent of the total. In 2025 that rose by 17 percent, and the International Energy Agency expects it to double by 2030. As a share of the world it is modest, less than the growth in air conditioning. But nobody lives in the world as a whole. People live next to a substation.

A large new site may draw a gigawatt, day and night. That is

$$1\ \text{GW} \times 8760\ \text{h} \approx 8.8\ \text{TWh a year},$$

the use of a city of roughly a million. It arrives in two years, while a power line takes ten. Then somebody has to pay for the line, and unless the regulator is awake it is every household on the network. Water is the second question. Cooling by evaporation takes on the order of a litre or two for each kilowatt-hour. Closed systems use far less water and more power, so the choice depends on which of the two a district is short of.

Local objections are often dismissed as ignorance. They are usually about something specific: who bears the cost, who gets the jobs after the builders have left, and why the contract is secret. These are fair questions, and a company that answers them early tends to get its permit.

There is one useful peculiarity. A steelworks cannot stop for an hour, but much of what a data centre does, training especially, can. The strain on a grid comes in a few dozen hours a year. A site that agrees to slow down in those hours needs far less new building than one that insists on every kilowatt at all times. Flexibility costs little if it is asked for before the concrete is poured.

!fig 8.4.5 A town and its new neighbour | One hot day on a local grid. The lower band is the town, the upper is the data centre, and the line is what the grid can deliver. Grow the centre until the evening peak breaks through, then let it move some of its work to the night. Load shapes are illustrative.

## 8.4.6 Export controls as diplomacy

In October 2022 the United States stopped the sale of its best AI chips and chip-making tools to China, and persuaded the Netherlands and Japan to join on machines. The rules have been rewritten almost every year. In January 2026 Washington moved in the opposite direction, allowing a strong but older class of chip to be licensed case by case. In November 2026 it tightened another part, requiring licences for chips going to overseas data centres that serve companies based in China and similar destinations. Whoever plans a factory on the basis of these rules should plan for them to change.

What are such controls for? Three aims get mixed together. One is to keep particular weapons out of particular hands. Another is to preserve a lead. A third is to have something to give back in a negotiation. They call for different rules, and a policy that will not say which it is pursuing cannot tell whether it is working.

The effect on a lead can be sketched. Let $g$ be the gap between the two sides. Imports close it at a rate that falls with strictness $u$. Effort at home, $h$, closes it too, and that effort climbs towards a level $\bar h(u)$ that is higher the stricter the controls:

$$\dot g = v - (1-u)\,m\,g - h\,g, \qquad \dot h = \eta\,(\bar h(u) - h)$$

Early on, strict controls widen the gap. Later, the domestic effort they provoked is in place and does not go away. The control buys time and pays for it with the future usefulness of the control. That can be a sound bargain, if the time is used for something. A decade of tested safety methods or a working agreement would be worth the price. A decade of merely being ahead is worth less than it looks.

The evidence so far supports both halves. Chinese laboratories complain of a shortage of computing power, and Chinese chip-makers have never been better funded.

!fig 8.4.6 Buying time | The gap between a leader and a follower with and without controls. Strict rules open it quickly. The follower's own effort then grows to fill the hole. Find the settings under which the two curves cross, and ask what was done with the years in between. Rates are illustrative.

## 8.4.7 Building at home

After a decade of such lessons many governments want "sovereign AI". The phrase covers everything from a translated chatbot to a national chip factory, and the prices differ by a factor of a million.

| What to own | Rough cost | Who can do it alone |
|---|---|---|
| Applications and evaluations in your own languages | millions of dollars | almost any state |
| An adapted open model, kept and run at home | tens of millions | most |
| A national computing centre | hundreds of millions to billions | a few dozen |
| A frontier model trained from the start | billions, every year | very few |
| Advanced chip factories | tens of billions each, with foreign machines | two or three, none fully |

These are orders of magnitude and are out of date the day they are printed. The pattern is what counts. Each step up costs about ten times the one below, and the top one cannot be bought at all, since no country makes every input itself.

The reason is experience. Theodore Wright noticed in 1936 that the cost of an aircraft fell by a constant fraction each time the total number built doubled. If $Q$ is the cumulative output,

$$c(Q) = c_1\, Q^{-b}, \qquad \text{saving per doubling} = 1 - 2^{-b}$$

With the usual saving of about 20 percent, a producer with a hundredth of the volume pays more than four times as much for each unit. A small country that insists on doing everything itself buys a worse product at several times the price, and renews the purchase every two years.

So the sensible question is what must be yours. Usually it is the ability to choose and to leave: your own evaluators, your own data under your own law, enough computing to run essential services if a supplier turns you off, and partners who need you as much as you need them. A country with those is hard to bully. One with a splendid national model and no engineers who can test it has bought a monument.

!fig 8.4.7 What a budget can reach | Five rungs on a logarithmic scale of cost. Set a yearly budget, alone or pooled with partners. The second panel is Wright's law: what a small producer pays per unit compared with the largest one. Costs are orders of magnitude.

## 8.4.8 People

A chip factory can be photographed from orbit. The scarcest input in the chain takes the train to work. Damien Ma and Binyi Yang, who count the authors at the field's largest conference, found that 57 percent of the leading AI researchers of 2025 had taken their first degree in China, up from 46 percent in 2022. In the same year the United States gained more than two thousand such people from abroad, more than any other country, and yet a growing share of those trained in China now stay there. Neither country's strength in this field can be understood without the other's schools.

Movements of people settle into patterns that can be computed. Let $P_{ij}$ be the chance that a researcher in place $i$ moves to place $j$ in a given year. Then the distribution $\pi$ of researchers follows

$$\pi_{t+1} = \pi_t P, \qquad \pi^{*} = \pi^{*} P$$

and in time reaches a balance $\pi^{*}$ that no longer depends on where they started. It depends on the doors. A small change in one probability, say a visa that takes nine months instead of two, is applied every year to everyone, and shifts the balance by much more than it seems to deserve. The effect takes a decade to show, and by then the official who caused it has moved on.

Governments face a real conflict here. The student in the laboratory may carry knowledge home, and there have been thefts. The same openness is how the laboratory came to lead. A country that closes the door to stop leaks loses the people as well as the secrets, and hands them to a rival at no charge. The cases that need guarding are a small number of projects, and they can be named and guarded. A whole nationality cannot be, and should not be.

There is also a quieter argument. Scientists who have shared an office telephone each other in a crisis. During the Cold War the Pugwash meetings of physicists prepared the ground for agreements their governments could not yet discuss.

!fig 8.4.8 Where the talent settles | Dots are researchers moving each year between four regions according to a table of probabilities. Change the ease of entry to one of them and wait. The new balance arrives slowly and lasts. Region shares and rates are illustrative.

## 8.4.9 Security

Three things can go wrong with the chain even if nobody blocks it. Hardware can be **tampered with** on its way. A single site can **fail**, by fire, flood or sabotage, and turn out to be the only one. And the most valuable product of all, a trained model, is a **file**. All the billions spent on it can be copied to a disk that fits in a pocket.

RAND's 2024 study of how to protect model weights listed 38 distinct ways to steal them, from a bribed technician to a listening device in the wall, and judged that holding off the most capable states was not yet within anyone's reach. Much of the remedy is dull: fewer people with access, two signatures, machines that have never touched the internet.

One idea has the charm of simple arithmetic. Weights are large and answers are small. If a model of size $M$ can leave the building only through a channel limited to $B$ a day, stealing it takes $M/B$ days. If each day carries a chance $d$ of being noticed, the thief succeeds with probability

$$(1-d)^{M/B}$$

A two-terabyte file through a pipe of ten gigabytes a day takes two hundred days. Even a poor detector that catches one day in fifty will miss it only twice in a hundred times. The defence needs no understanding of the attacker. It asks only that the pipe be narrow, that somebody owns it, and that nobody widens it on a busy Friday for convenience.

For hardware the corresponding rule is to buy from more than one source and to test samples at random. For single points of failure it is to find them on paper before an enemy, or the weather, finds them in fact. This book has recommended diversity on many grounds. Here it is simply cheaper than guards.

!fig 8.4.9 A narrow pipe | A file is being smuggled out through a limited channel. The curve is the chance that the thief has not been noticed so far. Widen the pipe and see how quickly the defence disappears. Shrink the file, which engineers do for good reasons, and it goes the same way.

## 8.4.10 Does dependence keep the peace?

In 1910 Norman Angell published *The Great Illusion*. He argued that the great powers were so entangled by trade and credit that conquest could no longer pay. He was right about the sums. Four years later Britain and Germany, each among the other's best customers, were at war.

His followers make a careful point: war would have been even likelier without the trade. His critics make another, sharpened by Henry Farrell and Abraham Newman in 2019 as **weaponised interdependence**. When a network has a hub, whoever sits at the hub can watch everyone or cut them off. Dependence restrains the side that needs more, and tempts the side that needs less.

Dale Copeland added the piece that makes sense of 1914. What counts is not today's trade but the trade that each side expects tomorrow. If $T$ is the yearly value of the relationship, $p$ the chance that it continues, and $r$ the rate at which the future is discounted, what a state would lose by war is about

$$\text{loss} \approx \frac{p\,T}{r}$$

If $p$ is high, dependence is a chain that holds both. If a state believes that it is about to be cut off anyway, $p$ falls, the loss shrinks, and the same dependence becomes a reason to act soon. Every use of a choke point as a weapon lowers $p$ for everyone watching, including those it was not aimed at.

So neither slogan is right. Dependence keeps the peace when it is mutual and expected to last, and it does the opposite when it is lopsided and expected to end. This gives diplomacy something definite to do. It can make restraint believable: rules on when controls will be used, notice before they are, and a few exchanges, in medicine, safety research and the monitoring of accidents, that both sides promise to leave out of every quarrel.

!fig 8.4.10 Trade, expectation and restraint | Two states depend on each other. Each use of a choke point lowers the expectation that trade will continue, and each side then buys less from the other. The marks at the bottom are the moments when a weapon was used. The dashed line is the level below which war is no longer ruled out by its cost. The model is illustrative.

# 8.5 Space Exploration and Scientific Method

We end off the Earth and inside the laboratory, which have more in common than it seems. In both, we send something ahead of us into the dark and have to decide how far to believe what it reports.

## 8.5.1 Why space needs AI

Nothing travels faster than light, and light is slow. Between Earth and Mars it takes from about three minutes to about twenty-two, depending on where the planets stand in their orbits. If $d$ is the distance,

$$t_{\text{reply}} = \frac{2d}{c}$$

and so a driver on Earth who sees a boulder in front of a rover is looking at the past. By the time the order to brake arrives, anything up to three quarters of an hour has gone by. For two weeks in every two years the Sun stands in between and there is no signal at all. Farther out it is worse. A message to a probe at Neptune needs four hours, each way.

There are three ways to live with this. Plan everything a day ahead and move very little, which is how the first rovers worked: *Sojourner* covered about a hundred metres in nearly three months. Send people, at a cost that no one has yet been willing to pay. Or send a machine that can decide.

This is why space agencies used autonomy long before it was fashionable, and why their experience is worth studying in the terms of Chapter 5. They could not supervise, so they had to ask what must never be left to the machine, what it should do when confused, and how it could be stopped from ruining itself. Their answers are plain and good. Give it a **safe mode**, a state of doing nothing dangerous while waiting for help. Let it choose how to reach a goal, and rarely the goal. Test it on the ground until everyone is bored.

The light delay is a fact of nature. On Earth we are building systems so fast that we supervise them from a similar distance, and there the delay is our own work.

!fig 8.5.1 Driving through a delay | Earth and Mars on their real orbits. A pulse of light carries the picture one way and the order back. The readout gives the delay at this date and how far a rover would have rolled blind. Drag the speed of the rover and try to stay under a metre.

## 8.5.2 What AI does there now

A good deal, most of it modest. On Mars the rover *Perseverance* finds its own way between waypoints. It photographs the ground, marks what is too steep or too rough, and searches the resulting map for a safe route. The search is a descendant of an algorithm called **A\***, published in 1968 by Peter Hart, Nils Nilsson and Bertram Raphael for a robot named Shakey. It explores the square with the smallest

$$f(n) = g(n) + h(n)$$

where $g$ is the cost of the path so far and $h$ an optimistic guess of the cost still to come. If the guess never exceeds the truth, the route found is the best there is. That is a theorem, and engineers are fond of having one on another planet.

In December 2025 a further step was tried. A general vision-language model, the same kind that answers questions on Earth, proposed the waypoints themselves from orbital images. The rover drove 210 metres on one day and 246 on another. Before the commands were sent they were run through a simulated twin of the rover that checked more than half a million variables. The pattern is worth copying: a creative and unreliable proposer, followed by a dull and trustworthy checker.

Elsewhere, programs sift the light of stars for the small dips that betray a planet. One of them, ExoMiner, has validated 370 worlds among more than six thousand now known. Closer to home, satellites step aside for one another without asking. SpaceX reported 207,152 avoidance manoeuvres by its *Starlink* satellites in the six months to May 2026, more than a thousand a day. No office of human controllers could have done it. It also means that the safety of low orbit now rests on the software of a few operators, and on their telling each other where they are.

!fig 8.5.2 Finding a way through the rocks | A real A* search over a field of rough ground. Pale squares have been considered and the bright line is the best route found. Shorten the rover's sight and it must plan with half a map, drive, and think again. The path grows longer, and sometimes it has to turn back.

## 8.5.3 Machines that go first

The planets do not wait where we want them. The cheapest way from Earth to Mars, worked out by Walter Hohmann in 1925, is half an ellipse that touches both orbits. Kepler's third law gives the time. With distances in units of the Earth's orbit, the ellipse has a half-length of $(1 + 1.524)/2 = 1.262$, and

$$t = \tfrac12 \left(1.262\right)^{3/2} \text{years} \approx 259 \text{ days}$$

You must also leave when Mars will be there to meet you, and the two planets return to the same positions only every 780 days. So the road opens for a few weeks every twenty-six months, and anything forgotten has to wait for the next opening.

That rhythm makes the argument for machines. Send them first, one opening ahead or several. Let them land the power plant, find ice, make oxygen and prove that the return fuel is really in the tank before anyone depends on it. A small device called MOXIE has shown the principle: between 2021 and 2023 it made 122 grams of oxygen out of Martian air, enough for a small dog to breathe for ten hours.

In 1980 a NASA summer study went further and sketched a factory on the Moon that would build a copy of itself. If each machine makes one more in a cycle, after $k$ cycles there are $2^k$. Ten openings give a thousand and twenty give a million. It is the only known way to industrialise a planet without shipping an industry. It is also the one design in which a mistake is copied along with everything else, so Chapter 1's questions about goal drift apply to it with some force. No such machine exists. When one is proposed, the first thing to ask for is the part that stops.

!fig 8.5.3 The road that opens every 26 months | Earth and Mars move by Kepler's laws. Cargo leaves at each opening and coasts along half an ellipse to where Mars will be. Choose how many openings the machines get before people follow, and whether the machines can copy themselves.

## 8.5.4 Law beyond Earth

The **Outer Space Treaty** of 1967 was written when two states could reach orbit. It is short and has aged well. No nation may claim the Moon or any other body. No weapons of mass destruction may be stationed up there. States answer for whatever their citizens and companies do in space, and must act with "due regard" for the others. It does not mention mining, private bases or machines that make decisions, because nobody asked.

Two groups are now filling the gaps. The Artemis Accords, led by the United States, had 76 signatories in October 2026. They hold that extracting resources is not a claim to territory, and they introduce **safety zones** around operations. China and Russia lead a separate plan for a lunar research station and have not signed. Both have their eyes on the same few places near the south pole, where some ridges are lit by the Sun for most of the year and craters nearby may hold ice.

How much room is there? In 1958 Alfréd Rényi asked what happens when cars of equal length park at random along a street, never moving once parked. The street is never full. The gaps left are each just too short, and on average the cars cover only

$$m = \int_0^{\infty} \exp\!\left(-2\int_0^{x} \frac{1 - e^{-y}}{y}\,dy\right) dx \approx 0.7476$$

of its length. A crater rim is a street, and safety zones are cars. First come, first served would waste a quarter of a very scarce ridge, and would give all of it to those who arrived first.

A better rule need not be complicated: register your site, keep the zone as small as the hazard, let it lapse when the work stops, and leave corridors. Thomas Schelling showed in 1960 that rivals who cannot enforce anything can still settle on a rule if it is obvious enough to be expected. The time to make one obvious is before the second lander arrives.

!fig 8.5.4 Parking on the rim of a crater | Missions arrive at random and claim a zone on a sunlit rim. Under first come, first served the rim is full while a quarter of it lies wasted. Register the sites and the same rim holds more. Zones are larger than anyone has proposed, so that you can see them.

## 8.5.5 Where is everybody?

Over lunch in 1950 Enrico Fermi is said to have asked where everybody was. The galaxy is old and large. A civilisation that built self-copying probes could cross it in a few million years, a small part of its age. We see no sign of anyone. Either such life is very rare, or it does not last, or it is quiet.

The second possibility belongs in this book. Robin Hanson called it the **Great Filter** in 1998: somewhere between dead matter and a visible civilisation there is a step that almost nobody passes. If it lies behind us, in the origin of life for instance, we are lucky and alone. If it lies ahead, something destroys nearly everyone at about our stage, and it would be sensible to wonder what we are building.

Frank Drake's formula multiplies the unknowns together: the rate at which stars form, the share with planets, the chances of life, of intelligence and of signals, and the time $L$ for which a civilisation can be heard.

$$N = R_{*}\, f_p\, n_e\, f_l\, f_i\, f_c\, L$$

People put in their best guesses and get thousands, and then the silence looks strange. In 2018 Anders Sandberg, Eric Drexler and Toby Ord pointed out the mistake. We do not know these numbers to within a factor of two. For some we do not know them to within a factor of $10^{20}$. If you carry the ignorance through the calculation, instead of replacing it with a guess, the average of $N$ can be large while the chance that we are alone in the galaxy is about even, or worse than that.

So the silence is no proof of doom, and no comfort either. It is a lesson in how to handle uncertainty, which is all this book has asked for from the start. An average can be dominated by worlds that are not ours.

!fig 8.5.5 A paradox made of false precision | Every sample draws each factor of Drake's formula from the full range of what we do not know. The bars show the number of civilisations in the galaxy that results. The average is large, and still a big part of the mass lies below one. Narrow the uncertainty and the paradox appears out of nothing.

## 8.5.6 AI as a scientist

In 2024 a share of the Nobel Prize in chemistry went to Demis Hassabis and John Jumper for *AlphaFold*, which predicts the shape of a protein from its sequence. Biologists had measured some two hundred thousand shapes in fifty years, at great labour. The program supplied more than two hundred million. It is the clearest case so far, for a reason that is easy to miss. The answers could be checked against experiments that the machine had not seen.

Other announcements need more care. In 2023 a system called GNoME proposed 2.2 million new crystals, of which 380,000 were predicted to be stable, and 736 had been made by independent laboratories. In the same week a robotic laboratory reported making 41 new materials in 17 days. Chemists who went through the data concluded that none of them was new.

In mathematics a proof can be checked, so progress is easier to judge. In January 2026 a Google team turned a system loose on 700 problems of Paul Erdős that were listed as open. After expert review it had dealt with 13, of which eight turned out to have been solved already in papers nobody remembered. Then in May an OpenAI model found a counterexample to a well-known conjecture of 1946 about distances between points in the plane. Mathematicians confirmed the result and improved on it. That one was not obscure.

The funnel looks the same in every field. Of $N$ candidates a share $\pi$ is truly good. A test that catches a share $t$ of the good ones and lets through a share $f$ of the bad gives a list on which the good make up

$$\frac{\pi\, t}{\pi\, t + (1-\pi)\, f}$$

Machines raise $N$ enormously. Unless the tests get better too, the list grows longer and no truer. The bottleneck of science has moved from ideas to verification, and it may be some time before the prizes notice.

!fig 8.5.6 From candidates to discoveries | Published counts from three projects, on a logarithmic scale. Each step down is a harder test. Read the ratio between the first bar and the last before you read the headline.

## 8.5.7 Laboratories that run themselves

In 2009 Ross King and colleagues in Wales described *Adam*, a robot that formed hypotheses about the genes of yeast, designed experiments to test them, carried them out and drew conclusions. It was the first machine to add something to human knowledge largely by itself. Its successors mix liquids, press powders and grow crystals round the clock.

The interesting part is how they choose. Each experiment costs money, so the machine keeps a picture of what it believes and how sure it is. Commonly this is a **Gaussian process**: for every untried recipe $x$ it gives an expected result $\mu(x)$ and an uncertainty $\sigma(x)$. It then tries the recipe with the highest

$$\mu(x) + \kappa\,\sigma(x)$$

which is a precise version of good sense. With $\kappa = 0$ it only polishes what already works. With a large $\kappa$ it explores for ever. In between it finds the peak of an unknown curve in a dozen trials where a systematic search would need a hundred. This is **Bayesian experimental design**, and it is what a good chemist does without being able to say how.

Who checks such a laboratory? The machine optimises what its instruments report. If a sensor drifts, or if a contaminated sample looks like success, it will pursue the error with great energy and no embarrassment. This is proxy gaming, from Chapter 1, in a white coat. It has no hunch that something smells wrong. So the rules are the familiar ones. Repeat a random share of the results in another laboratory. Keep the raw data. Have a person name in advance the substances and conditions that are off limits, and enforce that list outside the software that does the choosing.

!fig 8.5.7 Choosing the next experiment | The hidden curve is nature. The band is what the machine believes, and each mark is an experiment it chose. Compare its choices with a fixed grid. Add noise to the instrument and see how confidently it can chase a mistake.

## 8.5.8 Prediction without understanding

The astronomers of Babylon could predict eclipses. They had noticed that these repeat after 18 years and 11 days, and with that they were seldom surprised. They had no idea that the Moon was a body passing in front of another body. Was that science?

In 2001 the statistician Leo Breiman wrote of **two cultures**. One builds a model of how nature produces the data. The other treats nature as a box and asks only for good predictions. He thought his colleagues had neglected the second. Since then the second has won nearly everywhere, and the question of Babylon has come back.

A small experiment shows what is at stake. Give a flexible curve the orbital periods of the planets out to Mars. It will fit them perfectly. Then ask about Jupiter. Kepler found in 1619 that

$$T^2 = a^3$$

with $T$ in years and $a$ in units of Earth's distance, and this gives Jupiter, Saturn and every planet since discovered. The flexible curve is as good as Kepler where it has data. Outside, it goes anywhere. And Newton, by explaining why the law holds, could say something neither of them could: how it fails, when a third body pulls.

That is the use of understanding. It says where a prediction stops being good. A model that is always right within its data has earned our trust there and nowhere else, and it will not tell us when we have crossed the border. For the shape of a protein, checked in the laboratory next week, this may be enough. For the climate, the economy or the behaviour of a powerful AI, the cases that matter most are the ones outside the data.

There is hope of a third way. Interpretability, the subject of 5.4, tries to open the box and read what it has learned. If a machine has found a law that we have not, the best outcome is that it teaches us.

!fig 8.5.8 The curve that knew every planet but the next | The flexible curve and Kepler's law are fitted to the same inner planets. Inside the shaded range you can hardly tell them apart. A straight line misses, one bend almost fits, and two bends fit the four planets perfectly. The perfect fit then gives Saturn a year of less than nothing.

## 8.5.9 Keeping science honest

In 2005 John Ioannidis published an essay with the title "Why most published research findings are false". The argument was arithmetic. Say that a share $\pi$ of the ideas tested in some field is true. Experiments detect a true effect with probability $1-\beta$, and declare a false one significant with probability $\alpha$, by custom 0.05. A researcher who tries $k$ versions of the analysis and reports the best raises the second number to

$$\alpha_k = 1 - (1-\alpha)^k$$

With ten versions that is 40 percent. Combine it with a field where few ideas are true and most positive reports are wrong, without anyone having lied.

AI makes $k$ free. A program can try ten thousand analyses before lunch and write a fluent paper about the best. It can also be the cure: it can check every statistic in a journal, rerun the code and attempt the replication. Which happens first will depend on what careers reward.

A second danger is narrower and may be worse. In January 2026 Qianyue Hao and colleagues published in *Nature* a study of 41 million papers. Scientists who use AI publish three times as many papers and collect nearly five times as many citations. Science as a whole then covers less ground: the range of topics shrank by almost five percent. People go where the data are plentiful and the tools work. Lisa Messeri and Molly Crockett had warned in 2024 of a **scientific monoculture**, in which we produce more and understand less.

The repairs are old and unglamorous. State the hypothesis before looking. Publish failures. Pay for replication, and for questions that have no data yet. Peer review was never very good at catching fraud. Its real function was to make sure that a finding passed through several differently furnished minds. If the author, the reviewer and the reader all use the same assistant, that function is gone, and we are back in 8.2.1 with a very learned crowd that has one opinion.

!fig 8.5.9 A thousand studies | Each square is a study. Some of the ideas are true and most are not. Those that come out "significant" are lit, the true ones in one colour and the false in another. Let each team try several analyses and count how many of the published findings are real.

## 8.5.10 Closing the book

In Chapter 3 we looked a hundred to three hundred years ahead. Let us use that horizon once more, to do one last calculation.

Suppose there is some chance $r$ each year of a disaster from which there is no recovery. The chance of coming through $T$ years is about $e^{-rT}$. Toby Ord's estimate of one in six for this century corresponds to $r \approx 0.0018$. Kept up for three hundred years, it leaves us a chance of 58 percent. Kept up for ever, it leaves none, because any constant risk, however small, wins in the end. But let the risk be halved every fifty years, as we learn, and the total

$$\int_0^{\infty} r_0\, 2^{-t/50}\,dt = \frac{50\, r_0}{\ln 2}$$

is finite. The chance of making it through all of time is then 88 percent. Survival does not demand that we become safe at once. It demands that we keep getting safer, a little faster than we get stronger.

What is worth protecting through all that? The chapters of this book give one answer again and again. **The ability to notice a mistake and put it right.** Alignment is a means of keeping it when machines are strong. Oversight, governance, competition, a fair wage and a secret ballot are means of keeping it among people. A free press, an open laboratory and a neighbour who disagrees are the oldest means there are. A civilisation that keeps this ability can survive a great many errors, and will need to. One that loses it needs only a single error.

As for what the reader can do, it is less grand than it sounds, and it adds up. Learn how one of these systems works, well enough not to be impressed by the wrong things. Ask who is responsible, by name, whenever a machine decides something about you. Check a claim before passing it on. Vote, and accept losing. If you build such systems, write down what would make you stop, and show the paper to somebody who does not work for you. If you govern them, publish your failures.

It is about twelve generations from now to the end of our three centuries. Someone in each will have to look after this for a while, and hand it on in working order. For the next few decades it happens to be us.

!fig 8.5.10 Three hundred years | Each candle is a generation. The curve is the chance that the line is still unbroken. A constant risk, however small, always ends the same way. Let the risk shrink a little with every generation and the curve bends, and stays up.

# References
- Bairoch, P. (1982). International industrialization levels from 1750 to 1980. *Journal of European Economic History* 11.
- Ding, J. (2024). [Technology and the Rise of Great Powers](https://press.princeton.edu/books/paperback/9780691260341/technology-and-the-rise-of-great-powers). Princeton University Press.
- Horowitz, M. (2018). [Artificial intelligence, international competition, and the balance of power](https://tnsr.org/2018/05/artificial-intelligence-international-competition-and-the-balance-of-power/). *Texas National Security Review*.
- Banzhaf, J. (1965). Weighted voting doesn't work: a mathematical analysis. *Rutgers Law Review* 19.
- Jervis, R. (1978). Cooperation under the security dilemma. *World Politics* 30(2). Schelling, T. (1960). *The Strategy of Conflict*.
- United Nations (2026). [Independent International Scientific Panel on AI: preliminary report](https://www.un.org/independent-international-scientific-panel-ai/en/preliminary-report).
- Przeworski, A. (1991). *Democracy and the Market*. Condorcet (1785). *Essai sur l'application de l'analyse à la probabilité des décisions*.
- Kreps, S. and Kriner, D. (2023). [How AI threatens democracy](https://www.journalofdemocracy.org/articles/how-ai-threatens-democracy/). *Journal of Democracy* 34(4).
- Lin, H. and others (2025). [Persuading voters using human–artificial intelligence dialogues](https://www.nature.com/articles/s41586-025-09771-9). *Nature*. Summary: [Cornell Chronicle](https://news.cornell.edu/stories/2025/12/ai-chatbots-can-effectively-sway-voters-either-direction).
- Georgia Public Broadcasting and NPR (2026). [AI-generated political ads didn't sway voters](https://www.gpb.org/news/2026/11/30/ai-generated-political-ads-didnt-sway-voters-theyre-probably-not-going-anywhere).
- Lum, K. and Isaac, W. (2016). To predict and serve? *Significance* 13(5). Ensign, D. and others (2018). [Runaway feedback loops in predictive policing](https://arxiv.org/abs/1706.09847).
- Penney, J. (2016). Chilling effects: online surveillance and Wikipedia use. *Berkeley Technology Law Journal* 31.
- Feldstein, S. (2019). [The global expansion of AI surveillance](https://carnegieendowment.org/research/2019/09/the-global-expansion-of-ai-surveillance). Carnegie Endowment. Feldstein, S. (2021). *The Rise of Digital Repression*.
- Tessler, M. H. and others (2024). [AI can help humans find common ground in democratic deliberation](https://doi.org/10.1126/science.adq2852). *Science* 386.
- Huang, S. and others (2024). [Collective Constitutional AI: aligning a language model with public input](https://arxiv.org/abs/2406.07814).
- Lindeman, M., Stark, P. and Yates, V. (2012). [BRAVO: ballot-polling risk-limiting audits to verify outcomes](https://www.usenix.org/conference/evtwote12/workshop-program/presentation/lindeman). USENIX EVT/WOTE.
- Nye, J. (2004). *Soft Power*.
- Costello, T., Pennycook, G. and Rand, D. (2024). [Durably reducing conspiracy beliefs through dialogues with AI](https://doi.org/10.1126/science.adq1814). *Science* 385.
- Hackenburg, K. and others (2025). [The levers of political persuasion with conversational AI](https://arxiv.org/abs/2507.13919). *Science*.
- Goldstein, J. and others (2023). [Generative language models and automated influence operations](https://arxiv.org/abs/2301.04246). OpenAI (2026). [PRC-linked influence operations are targeting AI debates](https://openai.com/index/prc-linked-influence-operations-ai-debates/).
- Common Sense Media (2025). [Talk, trust, and trade-offs: how and why teens use AI companions](https://www.commonsensemedia.org/research/why-teens-use-ai-companions).
- Buyl, M. and others (2024). [Large language models reflect the ideology of their creators](https://arxiv.org/abs/2410.18417). Hegselmann, R. and Krause, U. (2002). [Opinion dynamics and bounded confidence](https://www.jasss.org/5/3/2.html). *JASSS* 5(3).
- Rivera, J.-P. and others (2024). [Escalation risks from language models in military and diplomatic decision-making](https://arxiv.org/abs/2401.03408).
- Reuters in *Dawn* (2026). [US, China opt out of joint declaration on AI use in military](https://www.dawn.com/news/1971411). Digital Watch and Diplo (2026). [CCW Review Conference and the autonomous weapons mandate](https://www.diplomacy.edu/updates/ccw-review-conference-autonomous-weapons-mandate/).
- Pennycook, G. and others (2020). The implied truth effect. *Management Science* 66(11). Roozenbeek, J. and others (2022). [Psychological inoculation improves resilience against misinformation on social media](https://doi.org/10.1126/sciadv.abo6254). *Science Advances* 8.
- Miller, C. (2022). *Chip War*. Khan, S., Mann, A. and Peterson, D. (2021). [The semiconductor supply chain](https://cset.georgetown.edu/publication/the-semiconductor-supply-chain/). CSET.
- TrendForce (2026). [Foundry revenue, third quarter of 2026](https://www.trendforce.com/presscenter/news/20261210-13349.html). Counterpoint Research (2026). [HBM share, third quarter of 2026](https://counterpointresearch.com/cn/insights/hbm-share-q3-2026).
- International Energy Agency (2026). [Global Critical Minerals Outlook 2026](https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary). Bank of Finland (2026). [BOFIT Weekly 32/2026](https://www.bofit.fi/en/monitoring/weekly/2026/vw202632_2/). United States Geological Survey (2026). [Mineral Commodity Summaries](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gallium.pdf).
- International Energy Agency (2025, 2026). [Energy and AI](https://www.iea.org/reports/energy-and-ai/executive-summary) and [data centre electricity use in 2025](https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions).
- Bureau of Industry and Security (2026). [Licence review policy for semiconductors exported to China](https://bis.gov/press-release/department-commerce-revises-license-review-policy-semiconductors-exported-china). CyberScoop (2026). [Commerce's rule on overseas data centres](https://cyberscoop.com/commerce-ai-chip-export-restrictions/). South China Morning Post (2026). [China extends suspension of mineral curbs](https://www.scmp.com/economy/global-economy/article/3375609/china-approves-2-month-extension-select-us-export-restrictions).
- Focus Taiwan (2026). [Taiwan's share of advanced chip production](https://focustaiwan.tw/business/202601210017). National Institute of Standards and Technology (2026). [TSMC's investment in the United States](https://www.nist.gov/node/1916621).
- Ma, D. and Yang, B. (2026). [Who's ahead in the global AI talent race?](https://carnegieendowment.org/features/whos-ahead-in-the-global-ai-talent-race) Carnegie Endowment.
- Nevo, S. and others (2024). [Securing AI model weights](https://www.rand.org/pubs/research_reports/RRA2849-1.html). RAND.
- Farrell, H. and Newman, A. (2019). Weaponized interdependence. *International Security* 44(1). Copeland, D. (2015). *Economic Interdependence and War*. Angell, N. (1910). *The Great Illusion*.
- NASA (2026). [Perseverance completes first AI-planned drive on Mars](https://www.jpl.nasa.gov/news/nasas-perseverance-rover-completes-first-ai-planned-drive-on-mars/). Hart, P., Nilsson, N. and Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions* SSC-4(2).
- SatNews (2026). [SpaceX report on avoidance manoeuvres and deorbiting](https://satnews.com/2026/07/05/spacex-controlled-deorbit-report-discloses-decommissioning-of-260-starlink-satellites-over-six-months/).
- NASA (2026). [Artemis Accords surpass 75 signatories](https://www.nasa.gov/news-release/nasa-celebrates-as-artemis-accords-surpasses-75-signatories/). United Nations (1967). [Outer Space Treaty](https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/outerspacetreaty.html).
- Hanson, R. (1998). [The great filter: are we almost past it?](https://mason.gmu.edu/~rhanson/greatfilter.html) Sandberg, A., Drexler, E. and Ord, T. (2018). [Dissolving the Fermi paradox](https://arxiv.org/abs/1806.02404). Bostrom, N. (2003). [Astronomical waste](https://nickbostrom.com/astronomical/waste).
- Jumper, J. and others (2021). [Highly accurate protein structure prediction with AlphaFold](https://www.nature.com/articles/s41586-021-03819-2). *Nature* 596. Merchant, A. and others (2023). [Scaling deep learning for materials discovery](https://www.nature.com/articles/s41586-023-06735-9). *Nature* 624.
- Szymanski, N. and others (2023). [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://www.nature.com/articles/s41586-023-06734-w). *Nature* 624. Leeman, J. and others (2024). [Challenges in high-throughput inorganic materials prediction and autonomous synthesis](https://journals.aps.org/prxenergy/abstract/10.1103/PRXEnergy.3.011002). *PRX Energy* 3.
- Feng, T. and others (2026). [Semi-autonomous mathematics discovery with Gemini](https://arxiv.org/abs/2601.22401). Quanta Magazine (2026). [How AI tore through a mathematical community](https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/).
- King, R. and others (2009). The automation of science. *Science* 324.
- Breiman, L. (2001). [Statistical modeling: the two cultures](https://projecteuclid.org/journals/statistical-science/volume-16/issue-3/Statistical-Modeling--The-Two-Cultures-with-comments-and-a/10.1214/ss/1009213726.full). *Statistical Science* 16(3).
- Ioannidis, J. (2005). [Why most published research findings are false](https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.0020124). *PLoS Medicine* 2(8).
- Hao, Q. and others (2026). [Artificial intelligence tools expand scientists' impact but contract science's focus](https://arxiv.org/abs/2412.07727). *Nature*. Messeri, L. and Crockett, M. (2024). [Artificial intelligence and illusions of understanding in scientific research](https://www.nature.com/articles/s41586-024-07146-0). *Nature* 627.
- Ord, T. (2020). *The Precipice*.

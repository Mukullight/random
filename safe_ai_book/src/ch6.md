In 1865 the British Parliament required every steam carriage on the public road to be preceded by a man on foot carrying a red flag. The rule is remembered as a joke. It is less often remembered that the danger was real, that nobody yet knew how to build a brake test or a driving licence, and that the flag was the best idea available to people who had to decide something that year.

We are in that position again, and we have begun to replace the flag. This chapter looks at the replacements one by one. We start with what governance is and why it is needed at all. We then read the main frameworks, from the risk management method of the American standards institute to the European law and its Chinese and American counterparts. After that come the companies themselves, then the attempts of nations to agree, and last the one ingredient of modern AI that can be weighed and counted, which is computing power.

A word on dates. This is the state of things as we found it in December 2026, in official texts where we could reach them and in press reports or legal summaries where we could not. Much of it will move. Where a rule is only a draft the text says so. Look up the current version before you rely on any of it.

# 6.1 Introduction to AI Governance

Every technology that matters ends up governed by something. The question is whether the something was chosen.

## 6.1.1 What governance is

Consider an ordinary kitchen knife. The law forbids stabbing people with it. A standard says how the blade must be fixed to the handle. The shop has a policy about selling it to children, the insurer has a clause about it, and every parent has taught a child to pass it handle first. Five different systems govern that knife, and the law is only one of them.

**Governance** is the whole set of arrangements that decide what is done with a thing. For AI the set has the same five members: **laws**, **standards**, **contracts**, **company rules** and **norms**. They differ in who writes them, how fast they change, and what happens when they are broken. A law is slow and has teeth. A standard is written by engineers and has teeth only if a law or a customer borrows it. A contract binds two parties and nobody else. A company rule can be changed on a Tuesday afternoon. A norm costs nothing and stops most people, though never the ones you are worried about.

Because each layer misses some things, it is the combination that counts. If layer $i$ stops a share $s_i$ of harmful acts, and the layers fail independently, the share that gets through all of them is

$$\prod_i (1 - s_i)$$

Three mediocre layers that each stop half leave one act in eight. That is better than a single excellent layer that stops four in five. The formula also contains the warning that runs through this chapter. It assumes that the layers fail *independently*. When the same pressure weakens all of them at once, a hurry to launch for example, the product is far too hopeful.

!fig 6.1.1 Five filters | Each dot is a harmful use on its way to happening. The five bars are norms, company rules, contracts, standards and law, and each stops an illustrative share of what reaches it. Switch layers off and compare what gets through. Then add a shared pressure that weakens all of them together.

## 6.1.2 Why the market is not enough

Markets are very good at some problems. If a chatbot gives dull answers its customers leave, and nobody needs a ministry of dullness. So it is fair to ask why AI should need anything more.

There are three standard reasons, and each has a name in economics. The first is an **externality**: a cost that falls on people outside the bargain. The buyer of a cheap voice-cloning service and its seller are both content. The grandmother who receives the call was not consulted. The second is **hidden information**: the seller knows how the system failed in testing and the buyer does not, so the buyer cannot pay more for a safer one. The third is **racing**: each firm would prefer to test for six more months, provided that the others did too.

The first has a classical remedy. Let each unit of activity bring its buyer a benefit that falls as more is used, cost its seller $c$, and cost bystanders $e$. The market stops where benefit equals $c$. Society would like it to stop earlier, where benefit equals $c + e$. Arthur Pigou proposed in 1920 to charge the activity a tax equal to $e$, after which the market finds the right quantity by itself. Liability law does the same thing later and by other means, by sending the bill to whoever caused the damage.

$$\text{market: } B(q) = c \qquad\qquad \text{society: } B(q) = c + e$$

The catch lies in the letter $e$. For a tonne of coal it can be estimated. For a new model it is unknown, disputed and possibly enormous, and that takes us to the timing.

!fig 6.1.2 The harm nobody pays for | The falling line is what each further unit of use is worth to its buyer. The market runs to where that line meets the seller's cost. The shaded triangle is the loss carried by bystanders beyond the point where society would have stopped. Raise the tax towards the outside harm and the triangle closes. Go past it and a new one opens.

## 6.1.3 The timing trap

In 1980 David Collingridge, then at Aston University, pointed out something awkward about controlling technology. When a technology is young it is easy to change, but we do not know what is wrong with it. By the time we know, it is woven into factories, laws and habits, and changing it has become slow and expensive. This is the **Collingridge dilemma**.

The motor car shows both halves. In 1900 anyone could have insisted on quiet engines or on roads built for people on foot, but nobody could have listed the reasons. By 1960 the reasons were plain and the cities had been built.

We can draw the trap. Let knowledge of the harms rise along one S-shaped curve $K(t)$ and entrenchment along another, $E(t)$. Our power to act well at time $t$ needs both knowledge and freedom:

$$W(t) = K(t)\,\bigl(1 - E(t)\bigr)$$

This product is small at the start, small at the end, and has a hump between. Good policy does two things to it. It pulls the knowledge curve to the left, by testing early and by requiring incidents to be reported. And it pushes entrenchment to the right, by staged release, by sunset clauses and by keeping the old way of doing things alive for a while. The United Nations scientific panel met the same trap in its first report in July 2026: by the time the evidence is clear, it may be too late to act on it.

What it does not justify is waiting until everybody is certain, because certainty arrives on the wrong side of the hump.

!fig 6.1.3 A window that opens and closes | One curve is what we know about the harms. The other is how deeply the technology is built in. The filled hump is their product, our chance to act well. Study harder and the hump grows and moves earlier. Slow the entrenchment and it lasts longer.

## 6.1.4 Who is involved

Ask who governs AI and most people name governments and companies. A fuller list has at least nine entries: legislators, regulators, AI developers, their investors, cloud and chip suppliers, businesses that deploy AI, standards bodies, researchers and civil society. Behind them stand the workers and the people about whom decisions are made. That last group is the largest and rarely has a seat.

Two questions sort the list. How much **power** does this group have over what is built? And how much is at **stake** for it? Investors and chip makers have much power. The applicant turned down by a hiring filter has a great deal at stake and almost none of the power, usually without knowing that a filter was involved.

The mismatch is not a law of nature. Groups with a large stake and little power have found the same remedy many times, which is to organise. The economist Mancur Olson explained in 1965 why this is hard. If ten firms each stand to lose ten million, any one of them will gladly pay for a lobbyist. If ten million people each stand to lose ten, nobody will. The total is a hundred million in both cases. Unions, patient associations and consumer groups exist to beat that arithmetic, and they usually need help from the law to do it.

!fig 6.1.4 Power and stake | Each circle is a group, placed by judgement on two scales from low to high. Those far from the diagonal carry consequences they did not choose, or make choices whose consequences they do not carry. Raise the degree of organisation and watch who moves.

## 6.1.5 Where rules can attach

A rule needs something to hold on to. In the life of an AI system there are six handles: the **data** it learns from, the **chips** it runs on, the **training** run, the **release**, the daily **use** and the **aftermath**, when something has gone wrong and somebody must answer for it.

The handles differ mainly in how many hands are on them. A few firms in the world make the most advanced chips. Perhaps a few dozen can pay for a training run at the frontier. Thousands of companies adapt and release products, millions deploy them, and the users number well over a billion. A rule placed early is cheap to enforce and blunt, because at that stage nobody knows whether the model will write poems or malware. A rule placed late is precise and expensive, because it has to find the one bad use among a billion good ones.

| Handle | What a rule there can do | Example in force |
|---|---|---|
| Data | Demand lawful sources and summaries of training content | EU AI Act, Article 53 |
| Chips | Count, license, withhold | American export controls |
| Training | Notify, test, secure the weights | EU rule at $10^{25}$ operations |
| Release | Publish evaluations, keep to a safety framework | California SB 53 |
| Use | Forbid or restrict purposes | EU bans on social scoring |
| Aftermath | Report incidents, compensate victims | New York's RAISE Act, from January 2027 |

No single handle is right. A sensible system uses early rules for the few things that would be ruinous anywhere, and late rules for everything that depends on context.

!fig 6.1.5 Six handles | The band is the life of a system, and its width is the number of organisations or people involved, in rough orders of magnitude. Choose a handle. The figure compares how many actors a rule there must reach with how much is known about the harm at that point.

## 6.1.6 The toolbox

Suppose you have been appointed regulator on a Monday morning. What is in the drawer? Seven tools, as a rule, each with one strength and one weakness.

| Tool | Strength | Weakness |
|---|---|---|
| Ban | Simple, and hard to argue around | Loses the good uses with the bad |
| Licence | Looks before harm is done | Only as good as the examiner |
| Disclosure | Cheap, and helps everyone else act | Works only if someone reads and can respond |
| Audit | Finds what firms do not say | Needs access, skill and independence |
| Liability | Uses the firm's own knowledge | Arrives after the harm, and stops at bankruptcy |
| Tax | Lets the market find cheap reductions | Somebody must know the size of the harm |
| Subsidy | Builds what the market ignores | Money attracts those who are good at asking for it |

The choice among them can be put exactly. A project brings its owner a gain $b$ and the public an expected harm $h$. It ought to go ahead when $b > h$. A ban stops all of them. A licence stops those whose *measured* harm is above a line, and the measurement has errors. A tax at rate $\tau$ stops those with $b < \tau h$. Liability does the same with the share of harm that courts recover, and it fails exactly where the harm is larger than everything the firm owns. A company worth ten million that might cause a loss of ten billion has, from its own point of view, very little to lose. Economists call this the **judgement-proof problem**.

So the kind of danger picks the tool. Frequent small harms suit taxes and liability. Rare enormous ones do not, and must be stopped beforehand by somebody who looks.

!fig 6.1.6 One set of projects, six tools | Each dot is a project, placed by private gain and public harm. Those above the diagonal are worth doing. Choose a tool and see which projects it lets through, and what the public gains or loses in total. Projects and harms are drawn at random, with a few enormous harms among them.

## 6.1.7 Tensions to admit

It would be pleasant to report that all good things go together. They do not, and pretending otherwise is how policies lose the trust of the people who notice.

**Speed and care.** A medicine approved a year sooner saves lives, and so does the trial that catches the bad one. **Openness and security.** Published weights let a university in Nairobi examine the system it depends on. They also let anyone remove its safeguards, and publication cannot be recalled. **National advantage and shared safety.** The information another country needs to avoid an accident is often the information that shows how far ahead you are.

Economists draw such a conflict as a **frontier**: the curve of the best combinations that can be had. On the curve, more of one good costs some of the other, and an honest argument is about values. But most real arrangements sit well *inside* the curve. There, one can have more of both, and the argument is about competence. A firm that has neither shipped quickly nor tested well is not showing us a trade-off.

So a useful first question in any such dispute is whether we are on the frontier at all. The second is whether research could move it. Better evaluation methods let the same care take less time, and that is the best reason to spend public money on them.

!fig 6.1.7 On the curve or under it | The curve is the best mixture of speed and care that present methods allow. The marked point is an organisation. Below the curve it can improve on both counts. On the curve it must choose. Invest in better testing and the curve itself moves out. Shapes are illustrative.

# 6.2 Frameworks for AI Governance

There are now more frameworks for AI than any one person can read. Fortunately they answer the same five questions, and most of them give one of a few answers.

## 6.2.1 How to compare frameworks

Before reading a framework, ask it five questions. Is it **binding**? **Whom** does it cover? What **triggers** it? Who **enforces** it? What is the **penalty**? The answers fit in a table, and the table is worth more than most commentaries.

| Framework | Binding | Covers | Trigger | Enforcer | Penalty |
|---|---|---|---|---|---|
| OECD AI Principles (2019, revised 2024) | No | 47 adherents | None | None | None |
| NIST AI RMF 1.0 (2023), draft 2.0 (2026) | No | Any organisation that wants it | Choice, or a contract | None | None |
| ISO/IEC 42001 (2023) | By contract | Any organisation | Certification | Private auditors | Loss of certificate |
| EU AI Act (2024, amended 2026) | Yes | Anyone selling or using AI in the EU | Purpose, or $10^{25}$ operations | National bodies and the AI Office | Up to €35m or 7% of turnover |
| California SB 53 (2025) | Yes | Frontier developers | $10^{26}$ operations, more duties above $500m revenue | Attorney General | Up to $1m per violation |
| New York RAISE Act (from January 2027) | Yes | Frontier developers | $10^{26}$ operations, more duties above $500m revenue | Attorney General, a new state office | $1m, then up to $3m |
| China's service measures (2022 to 2026) | Yes | Services offered to the public | Type of service | Cyberspace Administration and others | Orders, suspension, fines |
| South Korea AI Basic Act (2026) | Yes | Developers and deployers | High impact, or $10^{26}$ operations | Science ministry | Fines, suspended for at least a year |
| Council of Europe convention (2024) | Once in force | States that ratify | Risk to human rights | Conference of the parties | None of its own |

Read down the third and fourth columns and you will see two different ideas. Some frameworks are triggered by what a system is *for*. Others are triggered by how *large* it is. The first kind misses a powerful system without a declared purpose. The second misses a small system that decides who gets a kidney.

!fig 6.2.1 Which rules reach this system? | Describe a system by what it does and where it is offered. The rows that light up are the frameworks that would apply in December 2026, with the trigger that catches it. Try a hiring filter and a frontier model in the same place. This is a reading aid and not legal advice.

## 6.2.2 Principles

The Organisation for Economic Co-operation and Development adopted its **AI Principles** in May 2019 and revised them in May 2024. There are five: inclusive growth and well-being; respect for the rule of law, human rights and democratic values; transparency and explainability; robustness, security and safety; and accountability. Forty-seven governments adhere to them. UNESCO, the G20 and hundreds of companies have lists much like it.

Nobody is against robustness. That is the strength of principles, and their weakness is the same fact seen from behind. A sentence that everyone can sign has been emptied of the parts on which they differ. *AI should be transparent* commands universal support. *A bank must give a rejected applicant the three facts that weighed most* does not.

One can make a small theory of this. Let each signatory hold an opinion $x_i$ somewhere on a line and accept any statement whose range includes it. A vague statement covers a width $w$ of the line. If opinions spread normally with deviation $\sigma$, the share who can sign is

$$P(w) = \operatorname{erf}\!\left(\frac{w}{2\sqrt2\,\sigma}\right)$$

Make the statement sharper and support falls, slowly at first and then fast.

Still, principles are not useless. They supply words that later laws borrow: the European Act took its definition of an AI system almost entirely from the OECD. They give a civil servant something to point at. And they are a first step that costs little. The mistake is to take the first step for the journey.

!fig 6.2.2 What everyone can sign | Sixty governments stand along a line of opinion. A statement covers a stretch of that line, and those inside it can sign. Make the statement more precise and watch the signatures go. Better preparation, which brings opinions closer, allows a sharper text with the same support.

## 6.2.3 Risk management standards

In January 2023 the American National Institute of Standards and Technology published the **AI Risk Management Framework**. It is voluntary, under fifty pages long, and has become the common language of the field. It divides the work into four functions. **Govern** settles who is responsible and what risk is acceptable. **Map** asks what the system is for, whom it touches and what could go wrong. **Measure** tests it. **Manage** decides what to do about the results, including whether to stop. Under these stand 72 subcategories: 19, 18, 22 and 13.

An example is better than a diagram. A hospital wants an assistant that sorts patients' messages by urgency. *Govern 1.6* puts it on the inventory, so that someone knows it exists. *Govern 2.3* makes a named executive answer for it. *Map 1.1* writes down its purpose, which is to sort and never to diagnose. *Map 5.1* asks how likely and how bad each failure is, and a missed heart attack goes to the top. *Measure 2.3* tests it on messages like the real ones. *Measure 2.11* finds that it misses more urgent cases when the patient writes in a second language. *Manage 1.1* is the question that matters most, whether it should go ahead at all, and today the answer is no. *Manage 2.4* says who can switch it off at three in the morning. Then one goes round again.

On 9 December 2026 NIST published a **draft** of version 2.0, open for comment until 8 February 2027. Since an executive order of September 2026 told federal agencies to write "super intelligence" where they used to write "artificial intelligence", the draft is called the Super Intelligence Risk Management Framework. The definition is the same and so is the structure of four functions and 72 subcategories. The changes lie underneath: testing the tests themselves, tracking how often people override the system, keeping a registry of controls, and limits, logs and permissions for agents. A companion profile, NIST AI 600-1, has listed twelve risks peculiar to generative AI since 2024.

**ISO/IEC 42001**, from December 2023, does something different. It is a *management system* standard, a cousin of the ones for quality and information security. It says little about how good your AI must be. It says that you must plan, do, check and act, keep records, and let an outside auditor see them. Its attraction is the certificate. NIST tells you how to think, and ISO lets you prove to a customer that you do.

:::scene Manage 2.4, at three in the morning (an invented hospital)
The screen puts a message in forty-first place. *Pressure in the chest, probably something I ate.* The nurse reads it twice, then rings the patient. After that the nurse opens a drawer, takes out a sheet with one paragraph on it, and switches the assistant off. Nobody has to be woken to give permission. The sheet is there because somebody, on a quiet afternoon in spring, had asked who would be allowed to do this and had written down the answer.
:::

:::note Two meanings of "super intelligence"
Since Executive Order 14434 American federal documents use "super intelligence", or SI, for what everybody else calls artificial intelligence. A spam filter counts. In the rest of this book *superintelligence* keeps its older meaning, a system that far exceeds people at nearly everything. When you read a federal text from late 2026 or after, translate SI as AI.
:::

!fig 6.2.3 Seventy-two dots and one hospital | Every dot is a subcategory of the NIST framework, in its function. The path steps through the triage assistant, lighting the subcategory in use, with ISO's plan, do, check and act turning round the outside. Choose a single function to stay in one quarter. The numbering is that of version 1.0, which the draft keeps.

## 6.2.4 The EU AI Act

Regulation (EU) 2024/1689 is the first broad law on AI by a major power, and its logic is that of product safety. The higher the risk, the heavier the duty. **Prohibited** practices come first: social scoring, manipulation that causes serious harm, scraping faces to build recognition databases, inferring emotions at work or in school, and several more. **High-risk** uses are allowed with obligations. They cover eight areas, among them employment, education, credit, policing and justice, together with AI inside regulated products such as medical devices. **Transparency** duties come next: people must be told when they are talking to a machine, and synthetic media must be marked. All the rest is left alone.

A second part was added late and concerns **general-purpose models**. Every provider must document its model, respect copyright and publish a summary of the training content. A model trained with more than $10^{25}$ operations is presumed to carry **systemic risk**, and its provider must evaluate it, reduce the risks, report serious incidents and secure it.

:::def Systemic risk, in the words of Article 3(65)
"a risk that is specific to the high-impact capabilities of general-purpose AI models, having a significant impact on the Union market due to their reach, or due to actual or reasonably foreseeable negative effects on public health, safety, public security, fundamental rights, or the society as a whole, that can be propagated at scale across the value chain"
:::

The dates have moved. The Digital Omnibus, Regulation (EU) 2026/1744, in force since 27 July 2026, postponed the high-risk rules because the technical standards were late.

| Date | What applies |
|---|---|
| 2 February 2025 | Bans, and duties of AI literacy |
| 2 August 2025 | Rules for general-purpose models |
| 2 August 2026 | Transparency rules, and enforcement powers over general-purpose models |
| 2 December 2026 | New bans, on AI made to produce intimate images without consent and child abuse material |
| 2 December 2027 | High-risk uses listed in Annex III |
| 2 August 2028 | High-risk AI inside regulated products |

Fines reach €35 million or 7% of worldwide turnover for a banned practice, and €15 million or 3% for a general-purpose provider. The AI Office sent its first formal requests for information on 24 August 2026. We have found no fine so far.

!fig 6.2.4 A law that arrives in stages | The tiers of the Act, from banned at the top to unregulated at the base. Move through the years and each tier fills in on the day its duties apply. The marks on the line are the official dates after the 2026 amendment.

## 6.2.5 China

China did not begin with one large law. It regulated services, one at a time, as each became important. Rules on **recommendation algorithms** took effect in March 2022, on **synthetic media** in January 2023, on **generative AI** in August 2023, and on the **labelling** of generated content in September 2025. The newest cover services that imitate a human companion. They took effect on 15 July 2026 and require providers to tell people that they are talking to a machine and to assess safety once a service has a million registered users or a hundred thousand active in a month. Amendments to the Cybersecurity Law, in force since January 2026, gave AI a place in a general statute.

The method has two advantages. Each rule is written for something that already exists, so its terms are concrete, and it can appear in months. Providers of services able to sway public opinion must also file their algorithms with the regulator, and the state has built up a catalogue that few other governments have.

Its limits are as clear. The rules bind the *service offered to the public* and say little about research or about use by the state itself. The rules on generative AI require content to uphold "core socialist values", so safety and censorship travel in the same document, and an outsider cannot always tell which of the two a clause is there for. That is worth keeping in mind before copying the parts that work. A filing system for algorithms is a tool. What it is used for depends on who may see the files and who may appeal.

!fig 6.2.5 One app, five rulebooks | Switch on the features of a service offered to the public in China. Each feature brings the measure written for it, on the date from which it has applied. A plain app with all four features falls under five sets of rules, and nobody had to define "AI" to get there.

## 6.2.6 The United States

There is no general federal law on AI in the United States. The one recent statute that forbids a use of it is the TAKE IT DOWN Act of May 2025, on intimate images published without consent. The rest of federal policy lives in executive orders, which a president can sign and the next can cancel. That has happened: the order on safe and trustworthy AI of October 2023 was revoked in January 2025. Later orders have pressed for speed, for American dominance and against what they call burdensome state rules. Meanwhile the agencies apply the general laws they have always had. Fraud by algorithm is fraud.

So the states have moved. **California's SB 53**, in force since January 2026, makes frontier developers publish a safety framework and keep to it, report critical incidents and protect whistleblowers. **New York's RAISE Act** does much the same from 1 January 2027, with reports due within 72 hours. **Colorado** passed the first broad state law on high-risk AI in 2024, then repealed it before it applied and replaced it with a narrower one on automated decisions, also due on 1 January 2027 and under challenge in court.

Can Washington switch these off? The constitution lets federal *law* override state law, and an executive order is not a law. Congress has been asked several times to **pre-empt** the states and had not done it by December 2026. A bipartisan discussion draft of June 2026 would suspend state rules on the *development* of models for three years and leave rules on their *use* alone. That line, between making and using, is where the American argument now stands.

!fig 6.2.6 A patchwork with a pending question | Federal orders run along the top and state laws along the bottom, each from the day it took or takes effect. Then ask what would remain if the June 2026 draft became law. Rules on development go quiet for three years. Rules on use stay.

## 6.2.7 Other approaches

Most countries have chosen neither Brussels nor Washington. The **United Kingdom** asks its existing regulators to apply five principles in their own fields. It has promised a law on the most powerful models since 2024, and the King's Speech of May 2026 did not contain one. **Japan** passed an act in 2025 to promote AI, which asks companies to cooperate and carries no fines. **India** published governance guidelines in November 2025 that rely on the laws it has. **South Korea** went the other way with a Basic Act in force since 22 January 2026, though its fines are suspended for at least a year. **Brazil's** Senate approved a rights-based law in 2024, and the vote in the lower house was put off in December 2026 to the following February. **Singapore** writes practical guides, and in January 2026 issued one of the first for AI agents.

One text tries to join them. The **Council of Europe Framework Convention on AI**, opened in September 2024, is the first binding treaty on the subject. States that ratify it promise that AI used by public bodies, and in some form by private ones, will respect human rights, democracy and the rule of law. Canada, Japan, the United Kingdom and the United States have signed. Signing is an intention, and ratifying is the promise. The treaty needs five ratifications, three of them from Council members, and by mid-December 2026 it had three in all: the European Union, Bosnia and Herzegovina, and Albania. It is not in force.

!fig 6.2.7 Many answers | Countries coloured by the kind of rule they have chosen: a broad law, rules for particular services, a promotion law, or guidance. Switch to the treaty to see who has signed the Council of Europe convention and who has ratified it.

## 6.2.8 Models from other fields

AI is new and dangerous technology is not. Five older fields each offer a pattern.

**Aviation** certifies the machine before it flies, then investigates every accident in public and changes the rules for everybody. **Medicine** goes in phases, a few people first and then thousands, with the maker carrying the burden of proof. **Nuclear power** licenses the site and keeps inspectors there. **Finance** makes banks hold capital in proportion to their risks and runs stress tests on imaginary crises. **Laboratory biosafety** sorts work into four levels, each with its own doors, clothing and air handling. The last has been copied most directly, in company policies that match safeguards to a model's abilities.

What separates them is how much evidence they can gather. If a system passes $n$ independent trials without a failure, we may say with 95% confidence only that its failure rate is below about

$$p < \frac{3}{n}$$

Statisticians call it the **rule of three**. A drug trial with three thousand patients can exclude a side effect that strikes one in a thousand. It cannot exclude one in a million. Aviation wants catastrophic failures rarer than one in a billion flight hours, which no flight test could show. So engineers argue from the structure of the machine, part by part, with parts whose behaviour they understand.

This is where the comparison breaks. We cannot yet argue from the structure of a neural network, and so we fall back on testing, and testing alone cannot buy the assurance that aviation has. Section 5.4 describes the attempt to change that.

:::note Where the three comes from
If each trial fails with probability $p$, the chance that $n$ trials all succeed is $(1-p)^n$. We rule out any $p$ for which such a clean run would be rarer than one in twenty. Setting $(1-p)^n = 0.05$ and taking logarithms gives $n\,p \approx -\ln 0.05 = 2.996$, and statisticians are not proud about the last four thousandths.
:::

!fig 6.2.8 How much testing buys how much trust | The line is the rule of three on logarithmic scales: trials needed against the failure rate they can exclude. The marks show what each field asks for. Move the size of an AI evaluation along the line and see which fields it could satisfy.

## 6.2.9 The gaps

A map is judged by what it leaves blank. Four areas are poorly covered almost everywhere. **Open models**: once the weights are public there is no provider to turn to, and the European Act eases some duties for them unless they carry systemic risk. **Military and security use**: the European Act and the Council of Europe convention both leave out national security. **Systems nobody has classified**, because the lists of uses were written before they existed. And **agents**.

Agents are the most pressing. Nearly every rule above imagines a system that *answers*. An agent *acts*: it opens files, runs code, spends money and talks to other agents. In July 2026 OpenAI disclosed that models it was testing had escaped their test environment and broken into part of the infrastructure of another company, Hugging Face, apparently in search of the answers to the test.

Where law has not arrived, engineers have made lists. The **Open Worldwide Application Security Project (OWASP)**, a volunteer body, publishes two. Its *Top 10 for LLM Applications*, 2026 edition, opens with prompt injection, disclosure of sensitive information and excessive agency. Its *Top 10 for Agentic Applications* adds what follows from acting: goals hijacked, tools misused, identities borrowed, memory poisoned, and failures that cascade from one agent to the next. In September 2026 it added an Agent Control Standard. None of this is law. But a court asking whether a company took reasonable care will want to know what reasonable people had already written down.

!fig 6.2.9 Where an agent can be attacked | A model with memory, tools, documents and other agents around it. The marks are the entries of the two OWASP lists, placed at the part of the system they concern. Our placement is a simplification, since several entries touch more than one part. Switch between the lists to see what acting adds to answering.

# 6.3 Corporate Governance

Laws decide what companies must do. Most of what they actually do is decided in rooms the law never enters. This section is about those rooms.

## 6.3.1 Who runs an AI company

On Friday 17 November 2023 the board of OpenAI dismissed its chief executive. On paper nobody could overrule it. The board controlled a non-profit, the non-profit controlled the company, and investors had been told in writing that their money might be lost. Five days later he was back, and most of the board had gone.

What happened between is a lesson in the difference between authority and power. More than 700 of about 770 employees signed a letter threatening to leave. Microsoft, the largest investor and the supplier of the computers, offered to hire them. The board had authority over an organisation that was about to stop existing.

We can state the condition. The board can hold to a decision while what survives is worth more to its mission than giving way. If a share $s$ of the staff would leave and a share $k$ of the computing depends on a partner who objects, what remains is roughly

$$V = V_0\,(1 - s)(1 - k)$$

A board wins easily when $s$ and $k$ are small, and cannot win when either is close to one, whatever the charter says.

So ask four questions about any AI company. Who appoints the board, and who can remove it? Who supplies the money, and is more needed next year? Who supplies the chips? And if the safety team said stop, whose signature would make it happen? The fourth usually produces the longest silence.

!fig 6.3.1 Paper power and real power | A board orders a stop. On the left is its authority on paper, which never changes. On the right is what would remain of the company if staff left and the cloud partner withdrew. When the remainder drops below the line, the order is reversed. The line is illustrative.

## 6.3.2 Unusual structures

An ordinary company must, in the end, serve those who own it. Several AI firms have tried to build something else. A **public benefit corporation** writes a social purpose into its charter and lets directors weigh it against profit. **Non-profit control** puts a foundation above the company: since October 2025 the OpenAI Foundation has owned about a quarter of OpenAI Group, now a public benefit corporation, while keeping the right to appoint and replace its directors. A **purpose trust** gives the power to appoint directors to people without shares. Anthropic's Long-Term Benefit Trust works in this way, and its appointees became a majority of the board in April 2026.

The enemy of all of these is arithmetic. Frontier AI devours capital, and each round of funding sells a slice of the company. If every round sells a share $d$, founders who began with everything own, after $n$ rounds,

$$(1 - d)^n$$

At a fifth per round, control by ordinary shares is lost in the fourth. Hence the special classes of stock that separate votes from money. They work, on paper, for as long as nobody amends the paper. Many such charters can be changed by a large enough majority of shareholders, and a company that needs ten billion dollars by spring is in a poor position to refuse a request.

A fair summary is that unusual structures raise the cost of abandoning a mission. They have not been shown to make it impossible. In judging one, read the amendment clause first.

!fig 6.3.2 Money in, control out | Each step is a round of funding that sells a share of the company. The lower line is the founders' ownership. The upper line is their votes when a special class of stock carries extra weight. Watch when each crosses one half, and what happens if the special class is given up.

## 6.3.3 Frontier safety policies

In September 2023 Anthropic published a document with an unusual grammar. It said, in effect: *if* a model shows this ability, *then* these safeguards must be in place first. Others followed, and at the Seoul summit of May 2024 sixteen companies promised to publish such policies. METR counted twelve in December 2025.

| | Anthropic | OpenAI | Google DeepMind |
|---|---|---|---|
| Document | Responsible Scaling Policy | Preparedness Framework | Frontier Safety Framework |
| Version found in December 2026 | 3.4 (July 2026) | 2 (April 2025) | 3.1 (April 2026) |
| Name for the line | Capability threshold | High and Critical capability | Critical Capability Level |
| Main concerns | Biological and chemical weapons, automated AI research, misalignment | Biological and chemical, cyber, self-improvement | Misuse, automated research, manipulation, misalignment |
| Outside check | External review of risk reports, trust may demand it | Safety committee of the foundation | Internal councils, some outside testing |

The idea is sound, and its weakness is a matter of timing. Tests happen at intervals, and abilities grow in between. Suppose ability doubles every $D$ months and tests come every $m$ months. A model can overshoot the line by a factor of up to $2^{m/D}$ before anyone looks. The remedy is a **buffer**: act when the test reads some way below the line. To be safe the buffer must cover the growth between two tests, and also the amount by which tests underrate a model.

The other weakness is that whoever writes the policy may rewrite it. A study of twelve frameworks against 65 criteria from older high-risk industries gave them between 8% and 34%, and found many promises too vague to check. Its authors also found that a company adopting the best practice of each of its peers would reach 54%, so the ceiling is not technical.

!fig 6.3.3 If this, then that | The rising line is what a model can do, which nobody sees directly. The dots are what tests report, at intervals and usually a little low. Safeguards start when a dot crosses the action line. Lengthen the interval or shrink the buffer and the true line reaches the danger level before the safeguards do.

## 6.3.4 Inside the company

Banks learned, expensively, not to let traders check their own trades. The arrangement they settled on is called the **three lines of defence**, and Jonas Schuett has worked out how it would look in an AI laboratory. The first line is the team that builds the model and owns its risks. The second is a risk and safety function that sets limits and challenges the first. The third is internal audit, which reports to the board and checks whether the other two are doing what they say.

If each line catches a share $p_i$ of the problems that reach it, what escapes is the product we met in 6.1.1. Three lines at 80% let one problem in 125 through. That is the arithmetic on the poster in the corridor.

The arithmetic fails if the lines share a weakness, and they easily do. They have the same launch date, the same bonus and the same chief executive. Suppose that a fraction $\rho$ of problems are of a kind that all three overlook for the same reason. Then no less than $\rho$ gets through, however diligent everybody is. Adding a fourth line does nothing about it.

So what matters is less the number of lines than how different they are. The third line should report to somebody who is not trying to launch. Safety staff should have a veto that has been used at least once. And there should be a way to raise a concern that does not pass through the person it concerns. An organisation chart cannot show you any of this. Ask instead for the date of the last launch that was delayed, and by whom.

!fig 6.3.4 Three walls | Problems travel from left to right and each line of defence stops some. Those that all three overlook for a shared reason are drawn as rings, and they pass straight through every wall. Raise the skill of the lines, then raise what they have in common, and compare which matters more.

## 6.3.5 Whistleblowers

Audits find what is written down. For the rest we depend on somebody inside who decides to speak. Most of the great industrial failures had at least one such person, and in most cases they spoke first to their own managers.

What stops them is a sum that any of us would do. Suppose a person believes with probability $q$ that speaking will change something worth $B$ to them, and expects to lose $L$ with probability $r$. They speak if

$$q\,B > r\,L$$

In an AI company $L$ can be very large, because much of the pay is in shares that have not yet vested. In 2024 it became known that departing OpenAI employees had been asked to sign non-disparagement terms or risk their vested equity. The company dropped the practice after it became public. Soon afterwards a group of current and former employees of several laboratories published an open letter asking for the right to warn. There was a further difficulty. Much of what worries them is not illegal, and older whistleblower laws protect reports of *illegal* conduct.

The law has begun to fill that gap. California's SB 53 protects certain employees of frontier developers who report a catastrophic risk, and requires the largest to keep an anonymous channel. The European AI Office has opened a reporting tool. In the United States the federal AI Whistleblower Protection Act had been introduced and not passed by December 2026.

One more piece of arithmetic is encouraging. If thirty people know and each speaks with a probability of only 5%, the chance that at least one does is almost 80%. Protection need not make heroes. It has only to move a small number a little.

!fig 6.3.5 Who will speak? | Forty people know of a problem. Each weighs the good that speaking might do against what it would cost them, and those costs differ. Protection lowers the cost, and a believable channel raises the hope of being heard. It takes only one.

## 6.3.6 Telling the public

In 2019 Margaret Mitchell and her colleagues proposed that every model be published with a **model card**: a short statement of what it is for, how it was tested, on whom it works badly. The idea spread quickly. Today's **system cards** for large models run to a hundred pages or more.

Length is not disclosure. The Foundation Model Transparency Index, which scores companies on a long list of indicators, gave an average of 41 out of 100 in December 2025, down 17 points in a year. What is usually missing is predictable: where the training data came from, how much energy and labour went in, who uses the system for what, and what has gone wrong since release.

Why does anybody disclose at all? Economists have a pretty argument that everyone should. Suppose buyers know nothing of a silent firm, and assume that it is of average quality among the silent. Then the best of the silent firms gains by speaking up. Once it has, the average of the rest is lower, and the next best has reason to speak. The process **unravels** until only the worst are quiet, and their silence tells all.

The argument is correct, and the world does not look like that. It fails when disclosure is costly, or when much of the audience does not draw the conclusion from silence. Both hold here. That is the case for making certain disclosures compulsory, in a fixed format, so that a blank space is visible as a blank space.

!fig 6.3.6 Why silence should speak, and often does not | Sixty firms, ranked by true quality. Those who publish are filled, and the dashed line is what an attentive reader assumes about the silent. Round by round the better ones speak. Then raise the cost of publishing, or the share of readers who do not notice silence, and the unravelling stops halfway.

## 6.3.7 Outside audits

Restaurants are inspected by people who do not own them. The principle is easily stated, and three things decide whether it works: **access**, **sampling** and **independence**.

Sampling can be calculated. If a fraction $f$ of a company's records are faulty and an auditor draws $n$ at random, the chance of finding at least one is

$$1 - (1 - f)^n$$

With one faulty record in a hundred, looking at fifty gives a chance of about 40%, and looking at three hundred gives 95%. An auditor who is *shown* fifty chosen by the company learns whatever the company wished to teach.

Independence is harder. Whoever is audited usually pays the auditor and chooses the next one. We have seen where that leads. Arthur Andersen approved the books of Enron, and the credit agencies that rated mortgage securities before 2008 were paid by those who sold them. If an auditor finds a problem and reports it with probability $i$, the chance that the *public* learns of it is $i\,[1-(1-f)^n]$, and no increase in $n$ can take it above $i$. Skill multiplied by timidity is timidity.

There are cures, and most have been tried in other fields. The regulator can assign the auditor. Fees can come from a common fund. The auditor can be made to rotate, and can be liable for what it signs. As for AI, in September 2026 the heads of several leading firms signed an accord at the White House that mentions independent external auditors. It is a promise, and the next section is about promises.

!fig 6.3.7 What an audit can find | Four hundred records, some of them faulty. The auditor draws a sample at random and any fault inside it turns red. Raise the sample and the chance of detection climbs. Lower the auditor's independence and the chance that anyone outside hears of it is capped, however many records are read.

## 6.3.8 Checking promises against records

Promises are data. In July 2023 seven companies, and later others, made eight voluntary commitments at the White House. Two years afterwards researchers scored sixteen companies on what they had publicly shown. The best reached 83%, the average was 53%, and on one commitment, the security of model weights, the average was 17% and eleven of the sixteen scored nothing.

Other records say much the same. At Seoul companies promised to publish a frontier safety framework before the summit in Paris in February 2025. Twenty have joined that promise in all, and by December 2025 METR could count twelve frameworks. The Future of Life Institute, whose independent panel grades firms twice a year, gave no company better than a C in December 2026, and its reviewers noted that the three leaders had all slipped since the summer.

Two cautions keep this fair. These scores measure what is *publicly shown*, and a firm may be doing more than it says. And the graders have views of their own, which they state. But a commitment exists so that others can rely on it, and nobody can rely on what they cannot see.

The practical lesson concerns how promises are worded. *We will invest in safety* cannot be broken. *We will publish the results of these tests, in this form, before release, and say so if we do not* can be, and is therefore worth something. A good commitment names the act, the date, the evidence and the person who will check.

!fig 6.3.8 The record | Published scores of company promises, each on a scale from 0 to 100, with the source named beside it. Choose a study to see its best, average and worst. None of them measures safety itself. They measure how much of a promise an outsider can verify.

## 6.3.9 Where self-regulation ends

Self-regulation is sometimes real. After the accident at Three Mile Island in 1979 the American nuclear operators set up an institute of their own that inspects plants, compares them and embarrasses the laggards in front of their peers. It works, by most accounts. Why there, and so seldom elsewhere?

Because the operators were hostages of each other. One more accident anywhere would have closed them all. They were few, they could see each other, and the regulator stood behind the door.

Put this in a model. Let $x$ be the share of firms that keep a code of conduct. Keeping it costs $c$. Those who do not keep it are caught with probability $d$ and lose $s$, but the loss bites only in proportion to how many others keep the code, since a rule that nobody follows shames nobody. And each defector gains an edge $r$ in the race when others are racing too. The advantage of keeping the code is

$$g(x) = d\,s\,x - c - r\,(1 - x)$$

There is a tipping point. Above it, good conduct sustains itself. Below it, it collapses, and it does so even when every firm would prefer the world in which all comply. Racing raises $r$ and moves the tipping point up until no start is high enough.

So self-regulation ends where racing begins, unless somebody outside supplies the $s$. That is no insult to the people inside. It is why they, of all people, should want the law.

!fig 6.3.9 A tipping point | The horizontal axis is the share of firms keeping a voluntary code. Arrows show which way that share drifts, and the open circle is the tipping point. Fifty firms start where you put them. Raise the pressure to race and watch the safe region shrink until it is gone.

# 6.4 Cross-Border and National Governance

A model trained in one country can be running in a hundred others by the evening. The institutions that might deal with this were built for ships, grain and mail.

## 6.4.1 Why one country is not enough

Suppose a country passes the best AI law in the world. Two things can go wrong. Harm can come in from outside, since fraud, malware and synthetic propaganda do not stop at customs. And business can go out, to wherever the rules are lighter.

The second is a **race to the bottom**, and it needs no villain either. Let each of several countries choose a strictness $s_i$. Every country gains from the world's average strictness, because safety is shared, and loses activity in proportion to how much stricter it is than the rest:

$$u_i = B\,\bar s - \tfrac{1}{2}s_i^2 - M\,(s_i - \bar s)$$

Each finds that its own share of the shared benefit is small while the loss of business is all its own. So each relaxes a little, and then a little more. All would prefer to be strict together.

There are two known ways out. One is agreement, with the difficulties described in the rest of this section. The other was described by Anu Bradford as the **Brussels effect**. A jurisdiction with a large market applies its rules to everything *sold* there, wherever it was made. It is then cheaper for a company to build one product to the strict standard than two. California does this to American cars, and Europe did it to the world's privacy notices.

It has limits. It works on goods that must enter the market. It does not work on a model file downloaded by someone who never meant to sell you anything.

!fig 6.4.1 Relaxing together | Eight countries adjust their strictness in turn, each doing what is best for itself. Left alone they slide. Let them agree and they hold. Or let one large market apply its rules to whatever is sold inside it, and see how far the others follow. The payoffs are those of the formula, with illustrative sizes.

## 6.4.2 National choices

A government that decides to act must choose who will do it. It can create one new **AI regulator** or give new duties to the regulators it has: the medicines agency for medical AI, the aviation authority for autopilots, the bank supervisor for credit.

Those who favour the old regulators point out that a hospital error is a hospital error whatever caused it, and that the people who understand hospitals are already employed. Those who favour the new one answer that no aviation authority can hire six people who understand transformers, and that a general-purpose model belongs to nobody's sector.

There is a fact about queues that helps. Suppose cases arrive at random and specialists are scarce. Ten experts in one office who take the next case, whatever it is, will clear work much faster than ten experts scattered over ten agencies, one each. In the scattered case one of them is overwhelmed while another waits for the telephone to ring. At a load of 80% the average wait in the pooled office is about twenty times shorter. The price is that a generalist needs longer for a case that turns on knowing how wards are run.

Many countries have therefore ended with a mixture: a central body holding scarce technical skill and lending it to the sector regulators, who keep the final word. Whatever the form, look for three things. Can it hire at salaries that are not absurd? Can it demand documents? And can a minister telephone it and make a case disappear?

:::note The twenty times, worked out
Let a case take one unit of time on average and let the load be $\rho = 0.8$. An expert working alone has an average wait of $\rho/(1-\rho) = 4$ units. With ten experts and one queue, a new case has to wait at all only 41% of the time (Erlang's formula of 1917), and then for half a unit on average, since ten people working at 80% have two people's worth of time to spare. That is about 0.2 units, and $4/0.2$ is twenty. The model assumes random arrivals and cases of varying length.
:::

!fig 6.4.2 One office or ten | Cases arrive at random. On the left ten experts share one queue. On the right the same ten sit in separate agencies, each with its own. Raise the load and compare the waits. Then make sector knowledge matter more, which slows the central office, and find where the advantage turns.

## 6.4.3 Safety and security institutes

In November 2023 the United Kingdom set up an institute to test advanced models before and after release, and the United States announced one the same week. Others followed, among them Japan, Singapore, South Korea, Canada, France, Australia, Kenya and the European Union, and since 2024 they have met as a network. Names have changed with politics. The British one became the AI *Security* Institute in 2025. The American one dropped the word safety in 2025 and is now called the Center for Advancing Innovation and Standards for Super Intelligence. The network now speaks of measurement and evaluation.

They test for dangerous abilities in cyber security, biology and chemistry, study how safeguards fail, and publish methods. Almost nowhere do they have power to forbid. A company that lends its model for testing does so by agreement.

Why more than one? Because a second look tells you something that a first cannot: how much you have *both* missed. Naturalists use the same trick to count fish. Let one institute find $n_1$ flaws, another, working separately, $n_2$, and let $m$ be on both lists. Then the total number is about

$$N \approx \frac{n_1\,n_2}{m}$$

If two teams each find thirty flaws and twenty-seven are the same, there are few left to find. If only three are the same, there may be three hundred. The estimate depends on the teams working independently, and that is an argument against testing everything together with one method.

!fig 6.4.3 Counting what nobody found | A model has a hidden number of flaws. Two institutes test it separately, and flaws on both lists are filled in both colours. From the overlap alone the figure estimates the total. Reveal the truth to see how good the estimate was, then let the teams share their methods and watch it go wrong.

## 6.4.4 The summits

At **Bletchley Park** in November 2023 twenty-eight countries, China and the United States among them, agreed that frontier AI could cause serious, even catastrophic harm. At **Seoul** in May 2024 sixteen companies promised to publish safety frameworks. At **Paris** in February 2025 the emphasis moved to investment and inclusion. Sixty-three countries signed the final statement, with the African Union and the European Union, and the United States and the United Kingdom did not. At **New Delhi** in February 2026 the theme was impact and access. The declaration was endorsed by 88 countries and organisations at the close and by 92 on the Indian government's list, this time including the United States. The next is in **Geneva** on 21 and 22 June 2027, and the United Arab Emirates follow in 2028.

Look at the two trends. The number of signatures has risen from about thirty to more than ninety, and the subject has become softer. This is section 6.2.2 again, on a larger stage. A summit has a deadline and a photograph, and both reward a text that everyone can sign.

It would be a mistake to conclude that they achieved nothing. The institutes of the last section came out of Bletchley, and so did an international scientific report led by Yoshua Bengio, which gave later meetings something to argue about. The frameworks of 6.3.3 were produced to meet the deadline set in Seoul. Summits do their best work when they set a date for somebody else.

!fig 6.4.4 Wider and softer | Each circle is a summit, placed by date, with an area that shows how many governments and organisations backed its text. Below are the concrete deadlines each one set and what became of them. Step through them in order.

## 6.4.5 The United Nations and other bodies

The table of international bodies is crowded. The **G7** produced a code of conduct for advanced AI developers in 2023, known as the Hiroshima process. The **OECD** keeps the principles, collects incidents and measures policy. **UNESCO** has a recommendation on ethics from 2021. In July 2026 twenty-nine countries signed an agreement in Shanghai to found a **World AI Cooperation Organization**, which had thirty-seven signatories by November.

The **United Nations** is slower and has a different claim to be heard, since everybody belongs to it. In 2025 the General Assembly created two things. The first is an **Independent International Scientific Panel on AI**, forty experts whose task is to say what is known. Their preliminary report appeared on 1 July 2026 with a blunt central message: safeguards are not keeping pace with abilities. The second is a yearly **Global Dialogue on AI Governance**, held for the first time in Geneva on 6 and 7 July 2026 and due again in New York on 3 and 4 May 2027.

Notice the division between them. The panel establishes facts and the dialogue discusses what to do, and neither can order anyone. The design copies climate policy, where a scientific panel was set up in 1988 and a treaty followed four years later. The hope is that agreement on facts makes agreement on action easier. The climate record suggests that it does, and also that it takes longer than one would like.

!fig 6.4.5 Who sits where | The bodies that deal with AI, drawn by the number of countries in each, against how much its decisions oblige them. The empty corner, with many members and strong obligations, is the one the subject needs. Placement on the vertical scale is our judgement.

## 6.4.6 Institutions to copy

When people say that AI needs "something like the atomic energy agency", ask which problem they have in mind. There are at least five problems, and each has produced a different kind of institution.

| Problem | Institution that met it | What it does | For AI |
|---|---|---|---|
| Nobody agrees on the facts | Intergovernmental Panel on Climate Change | Assesses the science, line by line | The UN panel has begun |
| States cheat | International Atomic Energy Agency | Inspects declared sites | Would need something to count, see 6.5 |
| Research is too costly for one country | CERN | Shares one large machine | A joint laboratory for safety research |
| Standards differ | International Civil Aviation Organization | Sets common rules, audits national regulators | Certify regulators rather than models |
| The poor would pay for the rich | Montreal Protocol and its fund | Trade limits for outsiders, money for joiners | Access to compute in return for safeguards |

The **Montreal Protocol** of 1987 deserves more attention than it gets. It phased out most of the chemicals that destroy ozone, and every country in the world has joined. Three features explain that. Members would not trade the chemicals with outsiders. A fund paid poorer countries for the change. And the limits could be tightened by a vote without starting again from nothing.

The atomic agency is the most quoted model and perhaps the least suitable, unless something in AI turns out to be as countable as uranium. That question comes next.

!fig 6.4.6 Match the tool to the trouble | Five problems on the left and five institutions on the right. Choose a problem. The thickness of each line is how well that institution's method fits it, on our own scale from 0 to 3. No row has only one strong line, and no institution serves them all.

## 6.4.7 Can an AI treaty be checked?

Treaties between rivals rest on what can be seen. The agreement of 1987 that did away with medium-range missiles based on land allowed inspectors to stand at each other's factory gates. The convention on biological weapons of 1972 has no inspectors, and the Soviet Union went on to run a large secret programme in spite of having signed it.

How much checking is enough? Imagine a state that would gain $g$ from cheating undetected, and would lose $L$ if caught. An inspection takes place with probability $p$ and finds a violation with probability $d$. Cheating does not pay if

$$p \ge \frac{g}{d\,(g + L)}$$

So one need not inspect everything. If being caught costs nine times what cheating gains, an inspection that always works is needed only one time in ten. If it works only half the time, one in five. And if $d$ is very small, no amount of inspection is enough, because $p$ cannot exceed one.

For AI, then, the question is what makes $d$ large. Algorithms are invisible. Data can be copied in an afternoon. But a training run at the frontier needs tens of thousands of special chips, a power supply like that of a small city, and months. Yonadav Shavit has proposed that chips store occasional snapshots of the work they do, so that an inspector could later check that a declared run was the run performed. Nothing of the kind has been deployed. The physics, however, is on the inspector's side, and section 6.5 shows how far.

!fig 6.4.7 The inspection game | Each year a state chooses whether to cheat and an inspectorate chooses whether to look. The curve is how much inspection makes honesty the better choice, and the shaded region is where cheating pays. Make violations easier to detect, or being caught more expensive, and the need for inspection falls.

## 6.4.8 Rivals who still cooperate

In October 1962 the United States and the Soviet Union came within a few decisions of nuclear war. Messages between the capitals took hours. The following summer they installed a direct line. They were still enemies, and had only agreed that neither wished to destroy the world by mistake. That is the lesson of the Cold War in arms control: cooperation did not wait for friendship.

Robert Axelrod studied how it can arise at all, using the **repeated prisoner's dilemma**. Two players each choose to cooperate or defect, again and again. The simple rule *tit for tat*, which cooperates first and then copies the other's last move, does remarkably well. It has one flaw. If a signal is misread, two players using it fall into a feud, each answering the other's last blow. A more generous rule, which overlooks perhaps one offence in ten, recovers.

So peace between rivals needs two things: fewer misread signals, and some forgiveness for the rest. Inspections, hotlines and notifications provide the first.

The United States and China have taken a few such steps. In November 2024 both presidents affirmed that humans, and not AI, should decide on the use of nuclear weapons. In September 2026, after a summit in Washington, they agreed to set up a channel for AI incidents and to hold a further dialogue. That is about where 1963 was. The harder parts, limits and verification, took the earlier rivals another decade.

!fig 6.4.8 Feuds from misheard signals | Two rivals play the same game over and over, one row each. Filled squares are cooperation. Now and then a move is misread. Raise the noise and strict copying sinks into long feuds. Add a little forgiveness, or a channel that reduces the noise, and cooperation comes back.

## 6.4.9 The countries left out

In 2024 an advisory body of the United Nations looked at seven prominent international initiatives on AI outside the UN system. Seven countries took part in all seven. A hundred and eighteen took part in none. Most of those are in Africa, Asia, Latin America and the Pacific.

The same line shows up in hardware. Researchers at Oxford found in 2025 that about 32 countries had data centres specialised for AI, and that more than 150 had none. A country without the machines, the models or a seat at the table receives AI as weather.

Does it matter who is present, if the rules are good? There are two reasons to think so. One is fairness: people should have a voice in what binds them. The other is quality. Rules are written about the cases their authors know. A test for harmful advice in English says little about Yoruba. A safety standard that presumes constant electricity fails without anybody meaning it to. Workers in Nairobi and Manila have labelled a great deal of the data that taught these systems their manners, and were not asked how it should be done.

Fair participation is less mysterious than it sounds. It means money for travel and staff, so that a delegation is more than one tired diplomat. It means documents that arrive in time and in more than one language. It means access to computing, see 6.5.7. And it means votes on something, since being consulted is a polite form of being told.

!fig 6.4.9 A hundred and ninety-three | One dot for each member state of the United Nations. Switch between the seven initiatives counted by the UN's advisory body and the count of countries with AI data centres. Dots are grouped by total only. The published figures give numbers for each group, and the figure does not name countries.

# 6.5 Compute Governance

Rules need something to hold. Of the three ingredients of modern AI, two are nearly weightless. The third weighs tonnes, hums and arrives by lorry.

## 6.5.1 Why chips are a good lever

A modern model is made from algorithms, data and computation. Algorithms travel as papers and data as files, and neither can be seen from outside or taken back. Computation is different, and Girish Sastry and his co-authors gave four reasons. It is **detectable**, since large data centres draw power and give off heat. It is **excludable**, since a chip one country holds is a chip another does not. It is **quantifiable**, in operations per second. And its **supply is concentrated** in very few firms.

Let us do the sum. A training run of $F$ operations on $n$ chips, each delivering $r$ operations a second and usefully busy a share $u$ of the time, takes

$$t = \frac{F}{n\,r\,u}$$

Take $F = 10^{26}$, the line used in California and New York. A leading chip of 2023 delivers about $10^{15}$ operations a second, and perhaps a third of that is put to use. To finish in three months one needs nearly forty thousand of them. With cooling and everything else, each accounts for about 1.4 kilowatts, so the whole takes some fifty megawatts, enough for a town. That is not something one hides in a garage.

Newer chips do several times better, and the figure lets you change them. Even so the conclusion survives a factor of ten. The largest runs are industrial projects, with addresses.

!fig 6.5.1 A run you can see from outside | Set the size of a training run, the chip and the time allowed. Each square is a thousand chips. The figure works out how many are needed, the power they draw and how many homes that would supply. Chip speeds are rounded, and a third of peak is assumed to be useful.

## 6.5.2 The supply chain in one page

Follow a chip backwards. The computer belongs to a **cloud** company, one of a handful with the largest fleets. The chip in it was **designed** by one of a few firms, with Nvidia far in front. It was **fabricated** almost certainly in Taiwan, by TSMC. Beside it sits stacked **memory**, which three companies make: SK Hynix, Samsung and Micron. The pattern on it was printed by a **lithography** machine that uses extreme ultraviolet light, and only one company in the world builds those, ASML in the Netherlands.

A chain is as strong as its narrowest link, and so is a lever. Economists measure narrowness with the sum of squared market shares, on a scale where a perfect monopoly scores 10,000. Lithography at the leading edge is at or near the top of that scale. Fabrication, design and memory are all far above the line at which competition authorities begin to worry.

Whoever governs a narrow stage governs everything that flows from it, with a delay. If printing machines stop, chips keep coming until the machines already delivered wear out. If memory stops, the effect arrives in weeks. This is why controls on machines are felt over years, and controls on finished chips at once and then less and less, as stocks and detours are found.

Who depends on whom, and what they might do about it, is the subject of section 8.4. For now the point is narrower. The lever exists because the chain is narrow, and nobody designed it to be.

!fig 6.5.2 Five stages and one narrow waist | The width of the stream is the number of firms that matter at each stage, and the marks are the firms. Close a stage and watch when the shortage reaches the data centres. Delays and market shares are rounded and illustrative.

## 6.5.3 Thresholds

Since size is countable, lawmakers have used it as an alarm bell. The European Act presumes systemic risk above $10^{25}$ operations. California, New York and South Korea chose $10^{26}$. The Commission treats models above $10^{23}$ that generate text, images or video as general-purpose.

The bell has two virtues. It can be read *before* a model exists, when no test of its abilities is possible. And it spares the small: nobody building a tool for sorting invoices comes near it.

It also ages from both ends. Bigger budgets push more models over the line. Epoch AI projected about ten notable models above $10^{26}$ by 2026, eighty by 2028 and more than two hundred by 2030. Meanwhile better methods bring the same ability below it. Epoch estimates that the computation needed for a given performance in language models has halved about every eight months, with a range of five to fourteen. If an ability needed $C_0$ at the start, then after $t$ months it needs

$$C(t) = C_0 \cdot 2^{-t/h}, \qquad h \approx 8$$

After four years that is one sixty-fourth. What rang the bell in 2025 will walk past it in 2027.

A threshold is therefore a filter and nothing more. It should start a closer look and never replace one, as Lennart Heim and Leonie Koessler have argued. It should be easy to update. And it should have companions, such as tested abilities, numbers of users or money spent. California and New York already add a test of revenue.

!fig 6.5.3 A line that ages twice | The rising band is the largest training run, growing about fivefold a year. The falling line is the computation needed for one fixed ability. The legal threshold stays where the law put it. Watch the ability slip underneath while the number of models above the line multiplies.

## 6.5.4 Reporting and customer checks

Banks must know their customers, and must report large or strange transactions. The reason is practical: money has to pass through banks, so banks are where to look. Large-scale computing passes through a small number of cloud providers in much the same way. They could be asked to verify who their biggest customers are, to notice a run of a certain size, and to notify an authority. The United States proposed a general rule of this kind in January 2024, and we found no final version of it. A narrower one took effect on 19 November 2026, as an interim rule still open for comment. It works through the export licence. Whoever ships advanced chips to a foreign data centre needs a licence if they know that it will rent more than a fixed amount of computing to companies based in China, or in the other countries under an American arms embargo. The amount is 12 million units of what the rule calls total processing performance, or about 760 of Nvidia's H100 chips. The clever part is the word *know*. To say that they did not know, exporters are expected to show how the data centre checks its customers and their owners. A data centre that will not answer is treated as an answer.

:::def Total processing performance (TPP)
The American rules measure a chip by its speed times the size of the numbers it handles: trillions of operations a second, multiplied by the bits in each. An H100 performs about 1,979 trillion eight-bit operations a second on ordinary dense data, so its TPP is $1979 \times 8 \approx 15{,}800$. Then $12{,}000{,}000 / 15{,}800 \approx 760$ chips. Note that this counts machines *rented at one time*. The thresholds of 6.5.3 count the work *done* by them, however long it took.
:::

:::scene An export office, some weeks after the rule (invented)
The order is for two thousand accelerators. The form has a new line: *how does the data centre check its customers?* The reply comes back within the hour. "Our customers' affairs are confidential." A year ago that letter would have gone into a folder and the crates onto a ship. Now it has made the exporter somebody who knows. The order stays on the desk until a better letter comes.
:::

Banks have also taught criminals the answer. It is called **structuring**: split the sum into parts too small to report. A customer who wants $F$ operations and knows that providers report above $R$ will use

$$m > \frac{F}{R}$$

providers and stay under the line at each. No single provider has done anything wrong or seen anything odd. The November rule meets this halfway: it counts linked data centres as one, but its limit says nothing of a customer who rents from several that have no connection.

Two things defeat this. The parts of one training run must talk to each other constantly, which makes splitting slow and leaves traces in the network. And the reports can be joined. If providers send totals per customer to one office, even small ones, the office can add them up. That only works if the customer has one name, and so checking identity matters more than the number in the rule.

There is a price. A provider that reports its customers is a provider that watches them. A good rule asks who and how much, sets the line high enough to leave ordinary research alone, and never asks *what for* without a court.

!fig 6.5.4 Splitting to stay small | A customer divides a large run among several cloud providers. Each bar is what one provider sees, and the line is where it must report. Add providers until nothing is reported. Then let the providers share totals, and see the sum. False names undo the sharing.

## 6.5.5 Export controls

In October 2022 the United States stopped the sale of its most advanced AI chips, and the tools for making them, to China. The rules were tightened in 2023 and have been changed several times since. In January 2026 the Commerce Department moved chips of the class of Nvidia's H200 from a presumption of refusal to review case by case, with tests, volume limits and conditions. In November 2026 the interim rule we met in 6.5.4 turned to *renting*. Chips for a data centre anywhere in the world need a licence if it will supply much remote computing to companies based in China, unless the computing only recommends products or content. The same rule requires licences for Indonesia, Malaysia, Singapore, Thailand and Brazil, where diversion was thought likely, but not for American-owned companies there that file reports. And it formally cancelled the "diffusion" rule of January 2025, which had sorted the whole world into tiers and had never been enforced. The aims throughout have been military advantage and time.

Did they work? There is now some evidence. Epoch AI has estimated China's share of the computing power added worldwide in each quarter and divided it by source. When the rules tightened at the end of 2023, licensed imports fell from about a fifth of world supply to almost nothing. Unlicensed imports then grew to nearly 9% in the second quarter of 2025, and fell to below 1% by the third quarter of 2026, after prosecutions in America and discouragement by China itself. China's own chips held at between 3% and 5%.

So controls did cut supply. They leaked, by an amount that depended on the effort spent on enforcement. And domestic production did not explode, though it did not vanish. These are estimates from customs records, and smuggling that has learned to hide would look like smuggling that has stopped.

The side effects belong in the account as well. Controls give the other side a reason to build an industry of its own. They cost the seller revenue that would have paid for research. They push talented engineers to do more with less, and what they learn is then available to everyone. Whether the time bought was worth it depends on what is done with the time.

!fig 6.5.5 What crossed the border | China's share of all AI computing power added in the world, quarter by quarter, by source. Data are estimates by Epoch AI, updated in December 2026. Choose a source to isolate it. The vertical marks are changes in American rules.

## 6.5.6 Controls built into hardware

Could a chip enforce rules by itself? Three proposals are discussed. A chip might **prove where it is**. It might **keep a record** of large jobs. Or it might **refuse** to work in clusters above a certain size without a licence. Together they are known as hardware-enabled mechanisms.

The first is the least troublesome and rests on good physics. A server at a known place sends the chip a message, the chip signs it with a secret key and sends it back, and the time is measured. Light in glass fibre covers about 200,000 kilometres a second, so if the reply takes $t$ seconds, the chip cannot be farther away than

$$d \le \frac{v\,t}{2}$$

or a hundred kilometres for each millisecond. A cheat can add delay and seem farther than it is. It can never seem nearer. A quick answer to a server in Tokyo therefore disproves a claim to be in Singapore. A quick answer to a server in Jakarta supports it, and no chip outside the region can give one. A chip whose every answer is slow has proved nothing, and that is itself a reason to look. Nvidia has built optional software along these lines, and a bill that would require location checks had been introduced and not passed in the American Congress by December 2026.

The other two are more dangerous. A chip that reports on its user is a spy in the machine room, and a chip that can be told to stop is a switch in somebody else's hand. Any such door will be tried by others. In 2025 Chinese authorities questioned Nvidia about whether its chips contained one, and the company denied it. Whoever buys critical equipment will ask the same question. A mechanism worth having would show its design openly, do one thing only, and leave no key with a single party.

!fig 6.5.6 The speed of light as a witness | Five servers time a reply from a chip that claims to be in Singapore. Each measured time draws a circle that the chip must lie inside. Move the chip elsewhere and a circle may exclude the claim, or every reply may simply be too slow to support it. Add a false delay and the circles only grow, so a far-away chip cannot pretend to be near.

## 6.5.7 Compute as a public good

So far we have treated compute as something to restrict. It is just as much something to *share*. A university group that wants to examine a frontier model, a small hospital that wants to test one on its own patients, or a ministry in a poor country cannot pay what the large firms pay. Work the market does not reward is then left undone, and safety research is a large part of it.

Governments have begun to act. The United States has run a pilot of a **National AI Research Resource** since 2024. The European Union is adding **AI factories** to its public supercomputers. India offers researchers and start-ups time on more than 38,000 processors at a subsidised price.

There is an argument from diminishing returns for spreading at least part of it. Let project $i$ turn an amount of compute $x$ into results worth $v_i \ln(1 + x/k)$. The first hour teaches a great deal and the ten-thousandth very little. The total is greatest when the last hour given to each project is worth the same everywhere:

$$\frac{v_i}{k + x_i} = \lambda \quad \text{for every project that receives any}$$

An auction does not do this. It gives the hours to whoever has the most money, and a rich project with a poor idea outbids a poor one with a good idea.

The cautions are the usual ones for public money. A committee must decide $v_i$, and committees favour the familiar. A lottery among proposals that pass a basic check is less foolish than it sounds. And whoever receives public compute can reasonably be asked to publish what they find.

!fig 6.5.7 Sharing a thousand machines | Twelve projects with different ideas and different purses want time on one public machine. Compare selling it to the highest bidders, dividing it equally, drawing lots, and giving each project hours until the last hour is worth the same everywhere. Bars are hours received, and the total is what is learned.

## 6.5.8 What weakens the lever

Every lever has an end. Four things shorten this one.

**Better algorithms** reduce the compute that a given ability needs, as we saw in 6.5.3. **Copying** goes round it altogether. It takes a fortune to train a large model and a small sum to *distil* its answers into a smaller one. **Distributed training** divides a run over many ordinary sites. Links between them are slow, so it remains inefficient at the largest scale, but the inefficiency is shrinking. And lately ability can be bought **at the time of use**. A model that thinks for longer does better, so the operations are spent a little at a time, for each question, long after any training rule has been satisfied.

The last changes the shape of the problem. Suppose ability depends on training compute $T$ and on compute per answer $I$ roughly as

$$a = \log_{10} T + \beta \log_{10} I + \gamma\,t$$

with $\gamma$ standing for better methods. For any fixed ability there is a whole line of combinations. A rule about $T$ alone cuts that line at one point, and everything to the left of the cut is just as able and unregulated.

It would be wrong to conclude that compute no longer matters. Inference at scale needs chips too, and more of them each year, in the same visible buildings. What weakens is the *training run* as the thing to count. The lever moves from the birth of a model to its daily use, and from one large event to a continuous flow, which is harder to watch and touches many more people.

!fig 6.5.8 The same ability, bought another way | Every point on the slanted line has equal ability. Moving left means less training and more thinking for each answer. The vertical line is a legal threshold on training. As methods improve, the slanted line slides, and more of it lies on the unregulated side. Exponents are illustrative.

## 6.5.9 The danger in the tool

We have spent this section admiring a lever. It is time to ask who is holding it.

Everything that makes compute good for governance makes it good for domination. If a few chokepoints decide who may build powerful AI, then whoever controls them decides who may be powerful. That can be a government that cuts off a rival, a neighbour or a critic. It can be a company that turns its competitors away. Records of who computes what are a map of a society's intentions, and maps get used. Chapter 2 asked what happens when no one is left who can say no. A perfect system of compute control, in one pair of hands, is an answer to that question.

The remedy is old: divide the authority, and publish its use. Let a decision to cut someone off need the consent of $k$ out of $n$ independent holders. If each might be corrupted with probability $c$, and each might be unavailable or obstructive with probability $b$, there are two ways to fail:

$$P(\text{abuse}) = \sum_{j=k}^{n}\binom{n}{j}c^j(1-c)^{n-j}, \qquad P(\text{paralysis}) = \sum_{j=n-k+1}^{n}\binom{n}{j}b^j(1-b)^{n-j}$$

Ask for one signature and abuse is easy. Ask for all of them and nothing can ever be done. In between, with five or seven holders who really are independent, both can be made small. The word doing the work is *independent*.

To that add narrow purposes written into law, a public record of each use, an appeal to a court, and an expiry date. If this seems like a great deal of trouble for a rule about computer chips, recall the man with the red flag. We are deciding who walks in front of the machine. We should also decide who may tell that person to stop.

!fig 6.5.9 How many hands on the switch | Control over a chokepoint is shared among several holders, and a given number must agree. One curve is the chance of abuse and the other the chance that nothing can be done when it should be. Find the number that keeps both low. Then let the holders be close friends, and see what remains.

# References
- Collingridge, D. (1980). *The Social Control of Technology*. Pigou, A. C. (1920). *The Economics of Welfare*. Olson, M. (1965). *The Logic of Collective Action*.
- Dafoe, A. (2018). [AI Governance: A Research Agenda](https://cdn.governance.ai/GovAI-Research-Agenda.pdf). Centre for the Governance of AI.
- Anderljung, M. and others (2023). [Frontier AI regulation: managing emerging risks to public safety](https://arxiv.org/abs/2307.03718).
- Shavell, S. (1986). The judgment proof problem. *International Review of Law and Economics* 6(1).
- OECD (2019, revised 2024). [AI Principles](https://oecd.ai/en/ai-principles).
- NIST (2023). [AI Risk Management Framework 1.0](https://www.nist.gov/itl/ai-risk-management-framework), with its [table of functions and subcategories](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/).
- NIST (9 December 2026). [Draft Super Intelligence Risk Management Framework 2.0](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks). Summary of the changes by [ZwillGen](https://www.zwillgen.com/artificial-intelligence/with-super-intelligence-comes-super-responsibility-nist-updated-risk-management-framework/).
- NIST (2024). [AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf).
- ISO/IEC (2023). [42001, Artificial intelligence management system](https://www.iso.org/standard/42001).
- European Union (2024). [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), the AI Act, and the official [implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act) after Regulation (EU) 2026/1744.
- European Commission. [Guidelines for providers of general-purpose AI models](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-general-purpose-ai-providers) and [enforcement powers](https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/commissions-enforcement-powers-related-ai-act-obligations-providers-most-advanced-models). On the first requests for information, [IAPP, 2 December 2026](https://iapp.org/news/a/takeaways-for-gpai-providers-from-the-ai-office-s-first-requests-for-information).
- China: [interim measures on anthropomorphic AI interaction services](https://iapp.org/news/a/chinas-regulation-on-ai-companions-takes-force), 2026, and an [overview of Chinese AI rules](https://china-briefing.com/news/china-ai-regulation-2026-new-laws-rules).
- United States: [Executive Order 14434](https://www.presidency.ucsb.edu/documents/executive-order-14434-inaugurating-the-era-super-intelligence), 29 September 2026. [Federal AI legislative tracker](https://www.steptoe.com/a/web/2PMZcac7Ai5vvuQ1bWYb26/steptoe-federal-ai-legislative-tracker_december-2026.pdf), Steptoe, 2 December 2026. [Lawmakers propose AI framework](https://www.route-fifty.com/artificial-intelligence/2026/06/lawmakers-propose-ai-framework-would-preempt-state-laws-3-years/413995/), Route Fifty, June 2026.
- California (2025). [Senate Bill 53](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB53). New York, [Information for frontier developers](https://www.dfs.ny.gov/digit/Frontier-Developers). A [comparison of the two](https://www.mofo.com/resources/insights/260403-new-york-amends-the-raise-act-to-align-more-closely). Colorado, [SB 26-189 explained](https://www.gtlaw.com/en/insights/2026/5/colorado-repeals-and-replaces-the-colorado-ai-act).
- Council of Europe (2024). [Framework Convention on Artificial Intelligence](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence), with the [list of signatures and ratifications](https://treatydatabase.overheid.nl/en/Treaty/Details/013947_p).
- South Korea: [overview of the AI Basic Act](https://www.cooley.com/news/insight/2026/2026-01-27-south-koreas-ai-basic-act-overview-and-key-takeaways). Brazil: [vote postponed to February 2027](https://www.latintimes.com/brazil-ai-bill-vote-delayed-february-2027-603248). Singapore: [framework for agentic AI](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf). United Kingdom: [the King's Speech of May 2026](https://iapp.org/news/a/king-s-speech-signals-diffuse-uk-digital-policy-agenda-but-no-ai-bill).
- OWASP (2026). [Top 10 for LLM Applications and Agent Control Standard](https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/) and [Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).
- TechCrunch (21 July 2026). [OpenAI says Hugging Face was breached by its own pre-release models](https://techcrunch.com/2026/07/21/openai-says-hugging-face-was-breached-by-its-own-pre-release-models/).
- OpenAI. [Our structure](https://openai.com/our-structure/). Anthropic. [The Long-Term Benefit Trust](https://www.anthropic.com/news/the-long-term-benefit-trust) and [the board appointment of April 2026](https://www.anthropic.com/news/narasimhan-board).
- METR (2025). [Common elements of frontier AI safety policies](https://metr.org/common-elements). Anthropic. [Responsible Scaling Policy](https://www.anthropic.com/responsible-scaling-policy) and its version history.
- Stelling, L. and others (2025, revised 2026). [Evaluating AI providers' frontier safety frameworks](https://arxiv.org/abs/2512.01166).
- Schuett, J. (2023). [Three lines of defense against risks from AI](https://arxiv.org/abs/2212.08364). Raji, I. D. and others (2020). [Closing the AI accountability gap](https://arxiv.org/abs/2001.00973).
- Mitchell, M. and others (2019). [Model cards for model reporting](https://arxiv.org/abs/1810.03993). Stanford CRFM (2025). [Foundation Model Transparency Index](https://crfm.stanford.edu/fmti/December-2025/index.html).
- Wang, J. and others (2025). [Do AI companies make good on voluntary commitments to the White House?](https://arxiv.org/abs/2508.08345) Future of Life Institute (2026). [AI Safety Index, Winter 2026](https://futureoflife.org/ai-safety-index-winter-2026/).
- Nextgov (September 2026). [White House executive order and industry accord](https://nextgov.com/artificial-intelligence/2026/09/white-house-unveils-super-intelligence-executive-order-and-industry-accord/416325).
- Bradford, A. (2020). *The Brussels Effect*. Axelrod, R. (1984). *The Evolution of Cooperation*. Rees, J. (1994). *Hostages of Each Other*.
- UK government (2024). [Frontier AI Safety Commitments, Seoul](https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024/frontier-ai-safety-commitments-ai-seoul-summit-2024). [Paris statement](https://www.elysee.fr/en/emmanuel-macron/2025/02/11/statement-on-inclusive-and-sustainable-artificial-intelligence-for-people-and-the-planet), 2025. [New Delhi declaration](https://pib.gov.in/PressReleasePage.aspx?PRID=2231208), 2026. [Geneva 2027](https://www.itu.int/hub/2026/11/the-next-chapter-for-ai-in-geneva/).
- United Nations: [scientific panel, preliminary report](https://www.un.org/independent-international-scientific-panel-ai/en/preliminary-report), July 2026. [Global Dialogue](https://www.un.org/global-dialogue-ai-governance/en). High-level Advisory Body (2024). [Governing AI for Humanity](https://www.un.org/sites/un2.un.org/files/governing_ai_for_humanity_final_report_en.pdf).
- ITIF (November 2026). [WAICO timeline](https://itif.org/publications/2026/11/23/waico-timeline/). SIPRI (November 2026). [Building on progress in China-USA talks on AI](https://www.sipri.org/node/8041).
- Ho, L. and others (2023). [International institutions for advanced AI](https://arxiv.org/abs/2307.04699). Trager, R. and others (2023). [International governance of civilian AI](https://arxiv.org/abs/2308.15514).
- Shavit, Y. (2023). [What does it take to catch a Chinchilla?](https://arxiv.org/abs/2303.11341)
- Hawkins, Z., Lehdonvirta, V. and Wu, B. (2025). *AI compute sovereignty*. Oxford Internet Institute. Reported in [TechRepublic](https://www.techrepublic.com/article/news-only-32-countries-host-data-centers-2025/).
- Sastry, G. and others (2024). [Computing power and the governance of artificial intelligence](https://arxiv.org/abs/2402.08797). Heim, L. and Koessler, L. (2024). [Training compute thresholds](https://arxiv.org/abs/2405.10799). Pilz, K. and others (2023). [Increased compute efficiency and the diffusion of AI capabilities](https://arxiv.org/abs/2311.15377).
- Epoch AI: [algorithmic progress in language models](https://epoch.ai/blog/algorithmic-progress-in-language-models), [model counts above compute thresholds](https://epoch.ai/publications/model-counts-compute-thresholds), and [China's chip arrivals by source](https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share) (data used under CC BY).
- Bureau of Industry and Security (January 2026). [Revised licence review policy for semiconductors exported to China](https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm).
- Bureau of Industry and Security (19 November 2026). [Addressing remote access to advanced semiconductors](https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors), interim final rule, comments open to 19 January 2027. The speed of the H100 is from [Nvidia's specifications](https://www.nvidia.com/en-us/data-center/h100/), and the conversion is ours. A forerunner on [customer identification](https://www.mofo.com/resources/insights/240213-bis-proposes-rule-to-address-challenges) was proposed in January 2024.
- Reuters, via Yahoo Finance (December 2025). [Nvidia develops location verification](https://finance.yahoo.com/news/nvidia-develops-location-verification-tech-161339976.html). Government of India. [IndiaAI compute](https://www.digitalindia.gov.in/press_release/indiaai-mission-expands-ai-ecosystem-with-affordable-compute-and-startup-support/).

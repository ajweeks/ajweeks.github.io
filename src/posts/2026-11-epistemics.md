---
layout: post.njk
title: "What happens when we outsource thinking?"
date: 2026-12-17
lang: en
unlisted: true
permalink: /posts/epistemics-and-ai/
tags:
  - post
  - selected
  - machine learning
  - society
  - artificial intelligence
  - ai
description: "How AI is affecting our collective epistemics"
---

<!--
**Goal: someone who doesn't know what epistemics are or how AI could affect the information landscape/human bias to come away with a better understanding and appreciation of the risks we soon face.**

# Titles
* Are we forgetting how to think?
* How AI could reshape collective knowledge
* How AI is changing what we know and how we know it
* What happens when we outsource thinking?

# Release checklist
```
[ ] Check every reference - ensure our summary is correct and no reference is unnecessary
[ ] Look for other reliable sources that we should cite as well/instead
[ ] Grammar / spelling
[ ] Consistency (Canadian spelling, oxford comma, hyphenation, no overly-long sentences, no comma splices, relaxed-formal style, etc.)
[ ] Define acronyms on first use
[ ] Get feedback from 3 peers
[ ] Generate banner image for social media
[ ] Summarize post in short tweet thread
```
-->

###### WIP version: 2026-12-17

## The curious case of manioc
A community cut off from the world, the Tukanoans of the Colombian Amazon, get 70% of their calories from a crop known as [manioc](https://en.wikipedia.org/wiki/Cassava) (also called cassava).
The crop is starch-rich and grows well even in infertile soils.
The customary steps for processing the plant are laborious: they first scrape it, then grate it, then wash and separate the fibre and starch from the liquid, then boil it, then leave the fibre and starch to rest for several days. (todo: cite)

It turns out that some varieties of this plant, like the so-called "bitter" variety that grows in this region, contain toxic levels of cyanide.
The crop's bitterness is already mostly gone after just boiling, as are the acute symptoms of cyanide poisoning, so one might naturally wonder if all the processing steps are really necessary.
After all, Tukanoan women spend about a quarter of their day processing the plant.

Consider if a Tukanoan mother were to decide to stop doing the seemingly unnecessary additional steps that take her hours each day, concluding that the process was meant to remove the bitter taste.
There would in fact not likely be any immediate consequences for her family either, since symptoms of cyanide poisoning from boiled bitter manioc only begin to show up after years of consumption.

<!-- With the power of science we can analyze each step of this procedure and see that in fact each one is neccessary for removing all of the toxin. -->

This complex, multi-day procedure for de-toxifying manioc has been built up over many generations, through trial and error.

How do we develop and maintain detailed understandings of the world that are too complex for any individual to learn on their own?
How have we learnt and then trasmitted complex knowledge like this across generations?
What approaches have we employed to prevent people from taking "common sense" shortcuts that actually skip a critical step?

In this essay I'll examine the processes, practices, and standards through which we form and update our beliefs, known as *epistemics*, and explore how articial intelligence (AI) can affect these processes.

## How we know what we know
<!-- It is infeasible for us to understand, or even verify, most of the information we rely on in daily life -- you don't need to a medical degree trust your doctor's opinion, and you don't need to understand in detail how the brakes on a train work before hop on board -- we rely on other humans developing expertise, and that there are systems in place to ensure necessary procedures are followed. -->
It is infeasible for us to understand, or even verify, most of the information we rely on in daily life: we depend on knowldge others have acquired. 

Crucial to our success in depending on others are robust systems and procedures for determining who to trust.
We use things like reputation, status, and prestige to know who to trust and for what.

We also have developed robust methods for acquiring knowledge, by for instance correcting mistakes, and more recently the scientific method.

<!-- You surely don't know how to construct a pencil: collecting the raw materials, refining them, combining them -- and yet pencils get created, via a network of humans who each understand one part of the chain and via robust systems that enable them to communicate and establish trust amongst themselves. -->

As we begin to integrate artificial intelligence into how we acquire knowledge, without fully understanding what the medium to long term consequences might be, we can expect major disruptions to this fundamental part of who we are.

<!-- In order to acquire and maintain useful collective knowledge across generations, we also need methods for correcting mistakes and refining our understandings. -->
<!-- We have developed complex language to communicate nuanced ideas, and folded them into stories that each generation passes on to the next. -->
<!-- As of the scientific revolution we have standardized wayt to make predictions and then compare them with our observations so we can improve our future predictions. -->
<!-- In the digital age we consult and compare multiple data sources to protect us from one source being wrong. -->

---

## How AI could disrupt the way we acquire knowledge
AI is a poorly defined term, which in the broadest sense can refer to any sort of automation of a task which we at one point didn't think computers were able to do. In recent years, AI has most commonly been used to describe large language model based systems (like ChatGPT), so that is the definition I'll use in this essay.

<!-- When AI systems speak fluently and confidently on any subject, however, this instinct may give them an undeserved trust. -->

<!-- ### Inheriting generations of knowledge
As AI systems begin to be both the reader and the writer of much of the available information on the internet a fundamental shift has occurred.
The dead internet theory has already to a large degree been realized -- X% of internet traffic is from "bots": artificial intelligence systems.
As this increases we will be forced to develop new ways of determining the quality of a source. -->


### Deciding whom to trust
We use simple yet surprisingly effective methods for determining who we should trust -- traits like prestige, reputation, years of experience, qualifications, and signs of quality.
<!-- This instinct can lead to us trusting AI systems that have learnt to show these cues,  -->

<!-- If AI systems one day become superhuman in their ability to give sound advice by having better "common sense" and a better understanding of what they don't know then this particular issue may be less important, but it's unclear if that will happen any time soon *(or ever), and until then this is a real concern. -->

In The Secret of Our Success, Joseph Henrich claims that we evolved to "put greater faith in what we learn from our communities than in our own personal experiences or innate intuitions," [^henrich] as illustrated in the manioc example above.
For most of history this instinct served us well, since the people around us who showed cues of prestige carried generations of hard-won knowledge and robust intuitions.
Large language models (LLMs), however, unfortunately excel at mimicing the confident, well-formulated explanations that a human expert might give, making their answers seem trustworthy regardless of how correct the answer is.

Early studies have already found that people co-writing with an opinionated language model shifted their own views toward the model's, largely without noticing [^co_writing].
Even if the model was "aligned" with that person's values (which is not the case today) this could still prove problematic as we offload more and more "thinking effort" to the system, for reasons discussion in the next section.

Perhaps even more important than knowing what knowledge other humans have is knowing what we *don't* know.
This knowledge allows us to be wary of new, untested ideas, while accepting well-proven ones without as much scrutiny.
This is something modern LLMs are notoriously bad at.
And even as they get a better calibrated understanding of what they know many other problematic areas remain.


### Learning from independent sources
Another crucial aspect of how we obtain information is by reading several independent sources.
By cross-referencing unique sources we are less likely to miss an error in one of them.
Unfortunately, LLM systems today are often wrong in the same way.

A study of 350 models across families and architectures were shown to have strongly correlated errors: when two models were wrong, there was a 60% chance they were wrong in the same way (measured on a multiple-choice benchmark where random selection would produce a 33% agreement).
This greatly undermines this "error correction" mechanism we have relied on for protecting ourselves from falsehoods.

If a significant fraction of the population gets their information largely from systems that share a set of failure modes, we open ourselves up to becoming blind to them.
This is a strong reason to avoid unified systems that have the same weaknesses.

<!-- 2026-12-17 - Weak section -->

### Maintaining incentives to share
Even in this digital age, sharing information has been a fundamental part of how we transmit knowledge -- the medium has simply changed from spoken word to digital documents.
Online forums such as Stack Overflow (where programmers can ask questions and share solutions) have been integral for sharing knowledge around the globe in recent decades.
These new systems rely on the good-will of most users, plus a reputation system that rewards those who contribute most and punishes those who are don't comply with platform policies.

The ecosystem of people asking questions, providing solutions, and rating others' contributions contains a lot of value -- showing what types of questions people have, collecting relevant info in one place, and also as public proof of an individual's knowledge and engagement in a field.

AI systems greatly disincentivize people from asking questions on such forums since they can get an answer nearly instintaneously from AI instead of waiting for a human.
The irony is that the LLM systems themselves are as capable as they are today as a result of training on these very solutions that human experts crafted.

Henrich warned in 2015 that the Internet's value depends on people sharing new original context, and that "self-interest will favor individuals who cream off all the good ideas and insights from the Web without posting their own" [^henrich_internet].
Already in 2024 a study found that activity on Stack Overflow decreased by 25% within 6 months of ChatGPT's release [^stack_overflow] relative to the Russian and Chinese counterparts where access was limited.
Since then AI has become significantly more powerful, and question counts have dropped to just 5% of what they were throughout 2014–2020.

What material will AI models in the future be trained on now that this source has dried up and is no longer maintained?
I don't see a future where we go back to the old way of doing things, but purely relying on our private AI assistants doesn't seem like a sustainable future either.

### Learning by doing
Even though we rely heavily on getting information from others, we still need to apply that knowledge with our own two hands for it to solidify in our neural pathways.
As they say, some lessons you need to learn the hard way.
AI automates away the friction in the process of trying something new, failing, then problem solving until you succeed.
It's this very process and friction that enables us to learn lessons and form deep intuitions, without which we can't make well-informed decisions.

Researchers gave students unrestricted access to GPT-4 while studying for a math exam, and found that the students performed better while receiving AI assistance, but performed 17% worse on the exam when access was removed, compared to a control group who never had access to AI [^bastani].
This default usage likely took the form of taking shortcuts, which may benefit you in the short term while decimating any long-term learning.

An essential part of learning comes from doing mundane things "by hand" many times until your brain rewires and it makes sense.
AI can automate these easy tasks, making it unclear how a beginner will obtain the intuition they need to become experts themselves.
If most entry-level tasks can be done more cheaply by AI systems, it will not be economically viable to employ juniors, which will have serious consequences for the career progression pipeline.
In that future, we are almost forced to adopt AI for ever more complex tasks as the humans who were trained in the before-AI-epoch age and eventually retire.


---

## The risks of becoming dependent on AI
Even if the limitations of today's AI models when it comes to bias and confidence are reduced via improved training methods, there are still significant risks with outsourcing our thinking to AI.
As we perform cognitively taxing tasks less and less often, leaning on AI systems, expertise to perform these tasks will die out.
This will further increase the pressure to rely on AI tools, whether or not they appear to benefit us in the long term, because there won't be human experts left to turn back to.

<!-- ### When dependency becomes difficult to reverse -->

Furthermore, the better AI systems of the near future will only exacerbate this issue.
AI companies are working hard to reduce hallucinations, tune model confidence, and generally make models as capable as possible for any given task, and their progress toward this goal is moving at an alarming rate.
The better AI gets, the larger the apparent cost will be of not adopting it in order to stay competitive.

<!-- When an always-available, nearly instant, tireless AI assistant will answer your questions on any topic and without questioning or judging you, it's clear that many will turn more often to such a system than a friend or family member. -->
<!-- This new technology brings with it several grave downsides, however. -->


### Which abilities should we preserve?
Clearly, we can't preserve optionality at all costs -- we've chosen to automte many parts of society and are better off for it, despite the cost of not easily being able to, for example, "turn off the internet", or stop using digital solutions in hospitals.
I argue that we should be making a collective active choice on what we choose to automate, rather than simply slipping into the default scenario before understanding the costs.

When considering automating a given human capability, we can consider things like how essential the capability is, how easily we could recover it if we choose to, how costly is an unnoticed mistake, and how well we can evaluate the automated alternative.
Additional considerations can be factors like who controls access to the alternative, and what the alternatives are, if any.

We can take programming as an example since I have a fair bit of experience with it, and it's one of the areas getting automated the fastest.
Essentially all parts of society today runs on software, so programming is very essential.
To re-educate programmers if we chose to do so after choosing for whatever reason to stop using AI to write code might take many years, but it would be doable.
Unnoticed mistakes can be very significant: in many cases severe vulnerabilities can be fixed by changing a single letter in a codebase of millions of lines.


In the case of AI, it already participates actively in the reasoning of whether we should rely on it or not, opening up the possibility for bias.
Usage of AI systems by government officials is already widespread (TODO: cite), so we may be already sliding down the slippery slope.

If I imagine a better future, I see humans integrating AI in a way that automates mundane tasks robustly, and leaves us to think, analyze, and make decisions ourselves.
In fact, I see enormous potential for using AI effectively to strengthen our decision making processes, and will spend the remainder of the essay discussing some of those ideas.


---

## Using AI to strengthen our collective epistemics
While LLMs can be employed to "do the job for us", and make us more efficient in the short term, there are significant costs to this approach as discussed above.
Instead, I argue that we need to find and adopt methods of use that make us more efficient while simultaneously strengthening our collective epistemics.

### Preserving independent judgement
Human judgement has been a crucial part of deciding the development of the world.
While it seems that the initial integration of AI has lead to handing off judgement to seemingly magical AI assistants, we can choose to use AI differently, to preserve and even strengthen our own judgement.
<!-- (partly because it costs a small fraction of a human expert and provides its answer far faster than any human could) -->

The problem is that even if AI systems were "perfectly" calibrated to understand their limitations and as unbiased as they could be (according to someone's set of beliefs), we must exercise the brain as if it were a muscle to maintain that ability.

Rather than being rewarded in the training process for receiving the highest review from a human, AI systems could instead be designed to first ask the user to provide their own ideas and opinions and only then share their own in a collaborative and more passive fashion.
This approach would have the added benefit of reducing the chance for bias from the AI system, since more conceptualization would be coming from the human.

Rather than having general purpose LLM assistants that do whatever you tell them, we could normalize and even regulate the types of usages that are deemed socially acceptable -- collecting and summarizing information, writing software -- while not permitting activities like making large decisions entirely autonomously. <!-- unsure about this one... -->
If we see a particular skill as valuable for humans to have then our usage of AI in that area should reflect that by not fully automating it.

### Designing better teachers
As mentioned above, some studies investigating the effect of providing an LLM to a student have found that learning efficiency didn't improve, and in fact worsened [^bastani].
However, the researchers also tested an AI tool that was designed for the task of *teaching*, rather than simply doing whatever the student asked, and in that test the drop in test performance disappeared.

<!-- LLMs have the potential to be very powerful teachers by understanding what weaknesses a particular person has, what their intersts and preferred learning style is. -->
I see AI being a revolutionary tool that human teachers can employ while maintaining human contact and providing the human intuition, empathy, oversight that AI can't compete with.

I personally find that AI is a fantastic resource for answering endless questions I have about any topic, written at any complexity level.
I can ask to be quizzed part way through, ask how one niche topic relates to another, and parse otherwise impenetrable research papers written in a language not accessible to non-experts.

This approach can combat the loss of critical thinking skills that we're already starting to see.
The effacacy of AI-powered teaching tools should be measured by how well people perform when access to them is removed, since it's this intuition that is crucial for connecting ideas and making informed decisions.

<!-- Although AI systems have their own biases, and different models often share the same small pool of biases and errors [^hivemind] [^correlated_errors], they can help illuminate human bias and our tendency to fall prey to logical fallacies. -->


<!-- Two common fallacies humans commit, often without realizing, are *ad hominem:* attacking the conversation partner's character rather than their argument, and *strawmanning:* refuting a distorted or weakened argument rather than the one actually being put forth.
When prompted to, LLMs can reliably detect these fallacies and help us learn to avoid them, leading to more productive discussions.
LLMs can also be trained to gently raise these types of epistemic missteps, which could make a real impact on public discourse. -->

### Making uncertainty and evidence visible
Mis- and disinformation have become huge problems for society today thanks to deeply integrated information distribution systems (the internet) and more recently AI content [^fake_news].
It is now feasible to create enormous amounts of online content pushing a particular agenda relatively cheaply, adapted for each community and platform.
This makes the importance of showing which sources informaiton came from even more crucial.

Equally important is clear demarcation of the certainty of a given statement.
Humans indicate certainty with qualifiers like "I heard that...", "It might be...", and "I know that...", which AI systems mimic, without the underlying understanding necessary to make those statements always accurate.

One concrete idea for how to leverage AI's strengths to improve epistemics is an improved LLM chat interface, such as the one described in [Forethought's design sketch](https://www.forethought.org/research/design-sketches-collective-epistemics#rhetoric-highlighting).
Their proposal is to use an LLM to check any text peopple read or write and surface any manipulative moves in a simple overlay.

I've built a small proof of concept of a similar idea, but focused specifically on checking LLM responses for both factual and rhetorical soundness.
The app is called [litmus](/litmus) and you can test it for yourself.

A typical response about some kind of factual question tends to contain between 5–15 claims.
Each one gets checked and any points that differ or are misleadingly presented get shown in the margin next to the highlighted claim.
These corrections get passed into your next message to the primary model so it can course correct.
Modern LLMs are fairly often correct, especially when doing their own web searches to answer your question, but a second model can still introduce some nuance and make substantial corrections now and then.

Of course, this solution doesn't get past all the issues mentioned above: both LLMs might miss the same mistake, and the user isn't encouraged to do their own thinking.
Nevertheless, if someone is going to ask such a question to an LLM anyway then I think an approach like this can help provide a higher level of confidence that the factual content is correct and presented honestly.

### Protecting shared knowledge
The privitization of questions and answers can have significant effects on the future information landscape.
If the incentives for publishing and maintaining correct information online continue to disappear, then we'll those who don't adopt AI will have a much harder time.
Further, the AI companies themselves will start to run out of up-to-date content to train on.

Therefore, we may want to design systems that encourage sharing results publicaly.
Studies have shown that LLM assistants placed in decision-making roles tend to implicitly prefer other LLM agents and LLM-assisted humans over ordinary humans as trade partners, dubbed the AI-AI bias [^ai_ai_bias].
This is a worrying fact since it will only contribute to the pace of the phasing out of influence of human-authored content as time goes on.
We may be forced to transition to online "walled gardens" that contain only heavily reviewed content in order to be able to filter out low-quality AI-generated content in a near future.

This is already becoming a problem today, and we need to develop new solutions, since the way the internet has operated in the last twenty years is not sustainable in a world with capable LLMs.
Pew Research Center estimated that in July 2026 the amount of new online content that is to a significant degree written by or edited by AI to be 35% [^pew].



<!-- ### Improving public discourse
While AI can be prompted to generate emotionally gripping content that persuades an audience of a particular belief, it can also be used to highlight where two people might actually agree.
Those who honestly want to improve their ability to have productive discussions with those they disagree with can benefit greatly from AI tools that highlight the logical fallicies in their responses and blindspots in their thinking.
X (formerly Twitter) has a Community Notes feature which lets users and AI systems provide context on posts, often highlighting when a post contains misleading or factually incorrect information [^community_notes].
I see this as a great use of AI for reducing the spread of falsehoods as more and more content is generated. -->

This essay was written by me, a human, but the code running this website was written entirely by AI.
I see programming as a task once carried out by humans but now nearly fully automated, where as writing, and more importantly *thinking*, is still, and should always be, something we own ourselves.
As an experienced programmer I can review code written by AI and have confidence that I understand what it's doing, but when it comes to a beginner I'm really not sure what the right approach is.


---

## What we can do today
Just like a person naively simplifying the seemingly overly complicated processing of manioc and interpreting the lack of immediate symptoms as a sign of success, many may see the apparent efficiency gains from AI as plain and simple technological progress.
The downsides for this too may only start to materialize in the future, at which point the difficulty of going back to how thing were become significantly greater.

Governments have a responsibility to write and enforce regulation, not only to limit the pace of development to allow society to adapt, but also to limit the use of these poorly understood systems in critical infrastructure, such as healthcare and transportation.
Employing experts in AI security institutes allows a country to stay up to date in this fast-moving field and receive advisement tailored to that country's strengths.

Companies must consider not only the quarterly earnings report but also the long-term business plan, and how automating entry-level jobs will play out in 5–10 years.
Encouraging the exploration of uses for AI in limited, understandable domains can keep a company competitive without exposing employees to all the risks detailed above.

On an individual level, we should not trust AI output outright, and should manually check the sources an LLM cites. 
Anyone can help by raising this subject with friends or family, either by sharing your thoughts or sharing this post.
It's also the responsibility of those of us living in democratic nations to make our voice heard via local representatives and protest, and to vote for officials that represent our views.

## Conclusion

We're at the stage of development where people are driving around their heavily polluting cars without seatbelts, traffic lights, or driver's licences.
We need to collectively decide how we want to use AI, considering what we want the future to look like.

With its rapid recent growth and integration into many parts of society, artificial intelligence can feel like an unstoppable, inevitable force. 
I believe that AI is a very powerful tool, capable of both helping and harming us, and that we must together decide how and where to use it.
For more thoughts on other kinds of risks see the essay I wrote in May: [Barriers to a prosperous future](/posts/barriers-to-a-prosperous-future/).
In recent months I've become more convinced of the importance (and possibility!) of slowing down frontier AI development.
Essentially all leaders of the top AI companies have expressed approval for regulation limiting the pace of AI development.
It is cricitcal that this kind of legislation be enacted immediately, given the unfathomable rate development has reached this year [^metr_doubling].

AI already shapes how we understand the world, and its influence will only grow--let's work toward making that influence positive.
We must build up a cultural antibody against handing off critical thinking, and instead find the good use cases of this powerful technology that benefit humanity in the long term.
Let's prepare the manioc properly.

## References

[^ai_for_epi]: [Forethought: AI for AI for Epistemics](https://www.forethought.org/research/ai-for-ai-for-epistemics)
[^design_sketches]: [Forethought: Design Sketches for a More Sensible World](https://www.forethought.org/research/design-sketches-for-a-more-sensible-world)
[^collective_epistemics]: [Forethought: Design Sketches: Collective Epistemics](https://www.forethought.org/research/design-sketches-collective-epistemics)
[^angels_shoulder]: [Forethought: Design Sketches: Angels on the Shoulder](https://www.forethought.org/research/design-sketches-angels-on-the-shoulder)
[^state_field]: [State of the Field: AI for Epistemics and Coordination](https://www.lesswrong.com/posts/uw8RQ8yjKexnhTw6E/state-of-the-field-ai-for-epistemics-and-coordination)
[^riemann]: [Math’s holy grail, the Riemann hypothesis, appears solved with AI’s help](https://www.sciencenews.org/article/riemann-hypothesis-solved-math-ai)
[^explosion2027]: [AI Futures Project: Q3.5 Timelines Update](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the)
[^elicit]: [Elicit](https://elicit.com/)
[^metr]: [METR: Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)
[^metr_doubling]: Claude Opus 4.5, released in November 2025, could complete tasks that take a human expert about 5 hours. One year later, Opus 5.5 can complete 40-hour tasks. [AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure](https://metr.org/blog/2026-11-20-q4-2026-capability-update/#overview)
[^gradual_disempowerment]: [Gradual Disempowerment: Systemic Existential Risks from Incremental AI Development](https://gradual-disempowerment.ai/)
[^jagged]: [Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of AI on Knowledge Worker Productivity and Quality](https://doi.org/10.2139/ssrn.4573321)
[^mammography]: [Automation Bias in Mammography: The Impact of Artificial Intelligence BI-RADS Suggestions on Reader Performance](https://doi.org/10.1148/radiol.222176)
[^bastani]: [Generative AI Without Guardrails Can Harm Learning: Evidence from High School Mathematics](https://doi.org/10.1073/pnas.2422633122)
[^co_writing]: [Co-Writing with Opinionated Language Models Affects Users' Views](https://doi.org/10.1145/3544548.3581196)
[^inherit_bias]: [Humans Inherit Artificial Intelligence Biases](https://doi.org/10.1038/s41598-023-42384-8)
[^salvi]: [On the Conversational Persuasiveness of GPT-4](https://doi.org/10.1038/s41562-025-02194-6)
<!-- TODO: Consider replacing salvi with https://newsletter.forethought.org/p/current-ais-out-persuade-professionals or the sources it cites -->
[^schoenegger]: [When Large Language Models are More Persuasive Than Incentivized Humans, and Why](https://arxiv.org/abs/2505.09662)
[^ai_ai_bias]: [AI–AI Bias: Large Language Models Favor Communications Generated by Large Language Models](https://doi.org/10.1073/pnas.2415697122)
[^futurehouse]: [FutureHouse](https://www.futurehouse.org/)
[^habermas]: [AI Can Help Humans Find Common Ground in Democratic Deliberation](https://doi.org/10.1126/science.adq2852)
[^automation_bias]: [Automation Bias: Decision Making and Performance in High-Tech Cockpits](https://doi.org/10.1207/s15327108ijap0801_3)
[^mcnamara_fallacy]: [The Three Wicked Problems Inhibiting Data-Driven Decision-Making in the Army](https://mwi.westpoint.edu/the-three-wicked-problems-inhibiting-data-driven-decision-making-in-the-army/)
[^community_notes]: [Community Notes: open-source algorithm](https://help.x.com/en/using-x/community-notes)
[^hivemind]: [Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)](https://arxiv.org/abs/2510.22954)
[^correlated_errors]: [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962)
[^explanations]: [Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance](https://doi.org/10.1145/3411764.3445717)
[^lee_critical]: [The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers](https://doi.org/10.1145/3706598.3713778)
[^gerlich]: [AI Tools in Society: Impacts on Cognitive Offloading and the Future of Critical Thinking](https://doi.org/10.3390/soc15010006)
[^ai_overviews]: [Alphabet Q2 2025 earnings: CEO remarks](https://blog.google/inside-google/message-ceo/alphabet-earnings-q2-2025/)
[^rand]: https://tnsr.org/wp-content/uploads/2021/09/TNSR-Journal-Vol-4-Issue-4-Emery.pdf
[^metacrisis]: [Metacrisis.info](https://metacrisis.info)
[^2022_2026_progress]: Between 2022 and 2026 LLMs went from not being able to reliably add two-digit numbers to solving the hardest known math problems, and from generating strange and blurry images to photorealistic videos and audio.
[^lab_heads]: Sam Altman (OpenAI), Dario Amodei (Anthropic), Demis Hassabis (Google DeepMind), Elon Musk (SpaceXSI), and Mark Zuckerberg (Meta).
[^pricing]: [Epoch AI: LLM inference prices have fallen rapidly but unequally across tasks](https://epoch.ai/data-insights/llm-inference-price-trends)
[^sapiens]: Yuval Noah Harari, *Sapiens: A Brief History of Humankind* (2014), ch. 1–2.
<!-- [^homo_deus_spark]: Yuval Noah Harari, *Homo Deus: A Brief History of Tomorrow* (2016), ch. 3, "The Human Spark". -->
[^henrich]: Joseph Henrich, *The Secret of Our Success* (Princeton University Press, 2015), ch. 1, pp. 4–5.
[^henrich_tasmania]: Henrich, *The Secret of Our Success*, ch. 12, pp. 220–222.
[^henrich_lab]: Henrich, *The Secret of Our Success*, ch. 12, pp. 222–223.
[^henrich_manioc]: Henrich, *The Secret of Our Success*, ch. 7, pp. 97–99.
[^henrich_internet]: Henrich, *The Secret of Our Success*, ch. 17, p. 326.

[^stack_overflow]: [Large language models reduce public knowledge sharing on online Q&A platforms](https://academic.oup.com/pnasnexus/article/3/9/pgae400/7754871)
[^fake_news]: [The science of fake news](https://www.science.org/doi/10.1126/science.aao2998)
[^ai_ai_bias]: [AI–AI bias: Large language models favor communications generated by large language models](https://pmc.ncbi.nlm.nih.gov/articles/PMC12337326/)
[^pew]: [How Much of the Internet Is Written With AI?](https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/)

TODO:  https://digital-strategy.ec.europa.eu/en/library/report-evaluates-manipulation-risks-ai-models

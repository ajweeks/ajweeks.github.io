---
layout: page.njk
title: litmus
description: "A framework and interface that fact-checks LLM answers while they're being written."
permalink: /litmus/
---

## litmus

A framework and interface for real-time fact checking of LLM responses.

LLMs are notorious for providing false information, often in a very convincing manner. Litmus can help you increase your confidence in the responses you get by automating the fact-checking process and providing the relevant corrections seamlessly.

Try it live with your own API key: [litmus.ajweeks.com](https://litmus.ajweeks.com)

Source: [github.com/ajweeks/litmus](https://github.com/ajweeks/litmus)

<a href="/assets/img/litmus-screenshot.webp" target="_blank" rel="noopener"><img src="/assets/img/litmus-screenshot.webp" style="display: block; margin: auto; max-width: 100%" alt="litmus fact-checking a chat answer: claims are marked in the text, with verdicts in the margin"></a>

### How it works

1. As each paragraph of the answer is generated, another LLM extracts the claims that matter for your question.
2. Each claim is checked by a fact-checking LLM that searches for reliable primary sources, looking for sources other than the ones the answer cited.
3. Verdicts are judged, and any discrepancies are shown in the margin next to the highlighted claim. They can also be sent with your next message so the chat model can correct itself in the following turn.

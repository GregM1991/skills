# Card standards

Apply these when you write, review or revise a flashcard. A card reinforces something the learner already understands; it does not teach it. If the source material is unclear, ask before you write cards.

The goal is transfer. A good card makes the knowledge available in real work, such as debugging, system design or explaining to a colleague, and not only in review.

## The five laws

### 1. One atomic fact per card

A card tests one piece of knowledge. Test: can you forget part of the answer and remember the rest? If yes, split the card.

```
BAD:  "What are the SOLID principles?"
      Five separate facts. Forget one and the whole card fails.

GOOD: "What does the 'S' in SOLID stand for, and what does it mean?"
      Single Responsibility: a class has only one reason to change.
```

### 2. Clear without outside context

The card must make sense in six months with nothing but the card. Give enough context to remove doubt, and name the domain or language when terms overlap ("In TypeScript..." or "In Python...").

```
BAD:  "What does 'lifting state up' mean?"
      React? General programming? State machines?

GOOD: "In React, what does 'lifting state up' mean?"
      Moving state to a common ancestor component so that several children can share it.
```

### 3. Test recall, not recognition

The learner must produce the answer. Yes/no questions, "which of these" questions and questions that a keyword match answers give false confidence.

```
BAD:  "Is TypeScript structurally typed?"  Yes.

GOOD: "What typing system does TypeScript use, and how does it differ from nominal typing?"
      Structural typing: the shape of a type decides compatibility, not its declared name.
```

### 4. Prefer why and when over what

A fact with no reason behind it is correct in review and useless in practice.

```
Lower value:  "What is the time complexity of Array.includes()?"  O(n).

Higher value: "Why can't Array.includes() be faster than O(n) in the worst case?"
              It may have to check every element. Nothing about order or index lets it stop early.
```

### 5. Keep the answer gradeable

The learner must be able to check the answer against the card. Keep it short enough to hold in working memory, specific enough that a partial answer feels incomplete, and stable across readings.

## Card types

- **Basic (Q&A):** definitions, single facts, direct what, why and when questions.
- **Cloze:** syntax, terms in context, procedure steps, relationships in one sentence. Each deletion (`c1`, `c2`) is its own review. Leave enough text to cue recall.
- **Reversed pair:** only when both directions matter, such as acronym and expansion, or symptom and cause.

## Anti-patterns

| Anti-pattern | Problem | Fix |
|---|---|---|
| Enumeration | "Name all 7 HTTP methods" tests a list and fails in part | One card per item, or a mnemonic for 3 items or fewer |
| Vague question | "Explain closures" has no single answer | Ask a specific, bounded question |
| Synonym trap | Several wordings are correct, so correct answers fail | Constrain the question to one wording |
| Passive phrasing | "X is used for..." invites recognition | "When would you use X?" or "What problem does X solve?" |
| Kitchen-sink answer | Extra detail in the answer | Keep the minimum correct answer; put extras on their own cards |
| Disconnected fact | No link to what the learner knows | Add context that ties it to known concepts |

## Write cards from source material

- **Notes or docs:** find each atomic claim, ask what question needs that claim to answer it, and write that question. Check that it cannot be answered without the claim.
- **Code:** test the principle the code shows, not the code. Put code on a card only when the goal is to remember syntax.
- **Comparisons:** ask "When would you choose X over Y?" and state the deciding criterion in the answer.

## Check each card

Revise or split a card until each item is true:

- It tests one fact.
- It has one correct answer.
- It makes sense with no outside information.
- The learner must produce the answer, not recognise it.
- Once learned, it takes less than 10 seconds to answer.
- Knowing it helps in real work.

## Review cards in Anki

1. Read the cards with the script (see the `anki` skill).
2. Check each card against the five laws, and give a specific fix for each failure.
3. Offer to rewrite the cards. Change them in Anki only after the user confirms.

When you add new cards, show the drafts to the user before you send them.

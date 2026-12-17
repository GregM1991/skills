---
name: anki
description: Anki flashcards. Use to read or change decks, notes, cards, models, media or sync through AnkiConnect, and to write or review flashcards.
---

# Anki

Pick the branch, then read only the files it names.

| Task | Read |
|---|---|
| Write, review or revise cards, in Anki or only as a draft | [`references/card-standards.md`](references/card-standards.md) |
| Read from Anki or change it | The sections below, then [`references/ankiconnect-api.md`](references/ankiconnect-api.md) to map the request to actions and search syntax |

A task that adds or fixes cards in Anki takes both branches. Write the cards to the standards first, then send them.

## Confirm before a change

Before any action that changes notes or cards, ask the user once for each logical operation. Name the scope: "Update 125 notes that match `deck:French tag:verbs`." Use the AskUserQuestion tool when you have it. One confirmation covers all the calls of that operation: search, change and verify.

Ask for these actions: `addNote`, `addNotes`, `updateNoteFields`, `updateNoteTags`, `updateNote`, `updateNoteModel`, `deleteNotes`, `removeEmptyNotes`, `replaceTags`, `replaceTagsInAllNotes`, `clearUnusedTags`, `setEaseFactors`, `setSpecificValueOfCard`, `suspend`, `unsuspend`, `forgetCards`, `relearnCards`, `answerCards`, `setDueDate` and `changeDeck`. Ask also for a deck or model change that changes cards, such as `deleteDecks` or a model edit.

## Send requests with the script

`ANKI` is `bun <this skill's directory>/scripts/anki.ts`. It sends every AnkiConnect request and checks the `error` field. It reads `ANKI_CONNECT_URL` (default `http://127.0.0.1:8765`). If Anki does not answer, ask the user to start Anki.

- **Read:** `ANKI call <action> --params '<json>'`, for example `ANKI call findNotes --params '{"query":"deck:French"}'`. Use `--params @file.json` for large params and `--out file.json` for large results.
- **Change notes or cards:**
  1. `ANKI preview --query '<search>'` gives the scope: note and card counts, cards in each deck and sample notes.
  2. Write the actions to a plan file: `{"actions": [{"action": "...", "params": {...}}]}`.
  3. `ANKI apply --plan <file> --dry-run` shows the scope of each action and checks new notes with `canAddNotesWithErrorDetail`. Fix the plan until every note can be added.
  4. Ask the user once, with that scope.
  5. After the user confirms, `ANKI apply --plan <file> --confirmed` sends all actions in one `multi` batch, then reads the notes and cards back.
- A change through `call` also needs `--confirmed`, after the same confirmation.

Exit 0 is success. Exit 1 is an error, which includes an AnkiConnect `error`; for a failed plan, `results` shows which actions applied. Exit 2 means `--confirmed` is missing. Exit 3 means the change applied but did not read back as planned; tell the user the `mismatches`. `apply` verifies `addNote`, `addNotes`, `updateNoteFields`, `updateNote`, `updateNoteTags`, `addTags`, `removeTags`, `deleteNotes`, `suspend`, `unsuspend` and `changeDeck`, and lists other write actions as `unverified`. `ANKI --help` lists all options.

## Maintain

Run `bun test scripts` in this directory. The tests use an in-memory fake AnkiConnect and never connect to a real collection.

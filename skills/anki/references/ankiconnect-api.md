# AnkiConnect API

Map a request to AnkiConnect actions. The `anki` skill's script builds and sends each request. Source: [intellectronica/agent-skills](https://github.com/intellectronica/agent-skills) `skills/anki-connect`, CC0 1.0 ([licence](ankiconnect-api.LICENSE.txt)).

## Requests and responses

A request has `action`, `version` (use `6`) and optional `params`. A response has `result` and `error`, which is `null` on success. `requestPermission` is the only action that accepts any origin.

## Choose the actions

- Use `findNotes` or `findCards` to get IDs, then `notesInfo` or `cardsInfo` to read them. Do this before each change, to preview its scope.
- Use `canAddNotes` or `canAddNotesWithErrorDetail` before `addNote` or `addNotes`.
- Use `updateNote` to change fields and tags together, or `updateNoteFields` and `updateNoteTags` for one of them.
- Upload media with `storeMediaFile`, as base64 `data`, a `path` or a `url`.
- Use `multi` to send several actions in one request.

## Search syntax for `findNotes` and `findCards`

- Separate terms by spaces; terms are ANDed by default.
- Use `or`, parentheses, and `-` for NOT logic.
- Use `deck:Name`, `tag:tagname`, `note:ModelName`, `card:CardName`.
- Use `front:...` or other field names to limit by field.
- Use `re:` for regex, `w:` for word-boundary searches, `nc:` to ignore accents.
- Use `is:due`, `is:new`, `is:learn`, `is:review`, `is:suspended`, `is:buried` to filter card states.
- Use `prop:` searches for properties like interval or due date.
- Escape special characters with quotes or backslashes as needed.

## Action catalog

`ANKI call apiReflect --params '{"scopes":["actions"]}'` lists the actions that the installed AnkiConnect supports.

- **Card actions:** `getEaseFactors`, `setEaseFactors`, `setSpecificValueOfCard`, `suspend`, `unsuspend`, `suspended`, `areSuspended`, `areDue`, `getIntervals`, `findCards`, `cardsToNotes`, `cardsModTime`, `cardsInfo`, `forgetCards`, `relearnCards`, `answerCards`, `setDueDate`
- **Deck actions:** `deckNames`, `deckNamesAndIds`, `getDecks`, `createDeck`, `changeDeck`, `deleteDecks`, `getDeckConfig`, `saveDeckConfig`, `setDeckConfigId`, `cloneDeckConfigId`, `removeDeckConfigId`, `getDeckStats`
- **Graphical actions:** `guiBrowse`, `guiSelectCard`, `guiSelectedNotes`, `guiAddCards`, `guiEditNote`, `guiAddNoteSetData`, `guiCurrentCard`, `guiStartCardTimer`, `guiShowQuestion`, `guiShowAnswer`, `guiAnswerCard`, `guiUndo`, `guiDeckOverview`, `guiDeckBrowser`, `guiDeckReview`, `guiImportFile`, `guiExitAnki`, `guiCheckDatabase`, `guiPlayAudio`
- **Media actions:** `storeMediaFile`, `retrieveMediaFile`, `getMediaFilesNames`, `getMediaDirPath`, `deleteMediaFile`
- **Miscellaneous actions:** `requestPermission`, `version`, `apiReflect`, `sync`, `getProfiles`, `getActiveProfile`, `loadProfile`, `multi`, `exportPackage`, `importPackage`, `reloadCollection`
- **Model actions:** `modelNames`, `modelNamesAndIds`, `findModelsById`, `findModelsByName`, `modelFieldNames`, `modelFieldDescriptions`, `modelFieldFonts`, `modelFieldsOnTemplates`, `createModel`, `modelTemplates`, `modelStyling`, `updateModelTemplates`, `updateModelStyling`, `findAndReplaceInModels`, `modelTemplateRename`, `modelTemplateReposition`, `modelTemplateAdd`, `modelTemplateRemove`, `modelFieldRename`, `modelFieldReposition`, `modelFieldAdd`, `modelFieldRemove`, `modelFieldSetFont`, `modelFieldSetFontSize`, `modelFieldSetDescription`
- **Note actions:** `addNote`, `addNotes`, `canAddNotes`, `canAddNotesWithErrorDetail`, `updateNoteFields`, `updateNote`, `updateNoteModel`, `updateNoteTags`, `getNoteTags`, `addTags`, `removeTags`, `getTags`, `clearUnusedTags`, `replaceTags`, `replaceTagsInAllNotes`, `findNotes`, `notesInfo`, `notesModTime`, `deleteNotes`, `removeEmptyNotes`
- **Statistic actions:** `getNumCardsReviewedToday`, `getNumCardsReviewedByDay`, `getCollectionStatsHTML`, `cardReviews`, `getReviewsOfCards`, `getLatestReviewID`, `insertReviews`

## Pitfalls

- A note that is open in the Anki browser editor may not take an update. Ask the user to close it.
- `deleteDecks` needs `cardsToo: true` to delete the cards with the decks.
- `importPackage` paths are relative to the Anki `collection.media` folder, not to the client.
- On macOS, AnkiConnect pauses when App Nap stops Anki. Keep Anki in front or turn App Nap off.

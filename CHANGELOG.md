# Changelog

What each version of Scriptorum brings, newest first. The section of a version is also the description of its [GitHub release](https://github.com/lyzio/Scriptorum/releases).

## 0.8.2

A small safety release. **Install it with a new installer**: the library that checks update signatures changed, so it cannot be installed from inside the app. The Windows installer was tested with 0.6.9; this version has not been tried on Windows yet.

- **Intel Macs are no longer supported.** On macOS, Scriptorum needs a Mac with Apple silicon (M1 or later). There are three installers: Linux, macOS and Windows.
- **A newer signature library** (cryptography 50.0.0), without the known security problems of the old one. Update files and the signing key are unchanged.
- **Safer editor code.** The name of an inline element is escaped like all other text. You will see no difference.

## 0.8.1

A bug-fix release. **Install it with a new installer**: it brings two new libraries, so it cannot be installed from inside the app. The Windows installer was tested with 0.6.9; this version has not been tried on Windows yet.

- **Export works in the installed app again.** The 0.7.8 installers left out a part that export needs, so no PDF was written.
- **An export never fails silently.** If one fails unexpectedly, a message says that no file was written, why, and where the crash log is.
- **The update check works in the installed app** (issue #38). It now trusts the certificates your computer trusts, and a certificate fault has its own message.
- **Information inside a creature card prints** (issue #39), under the stat block, labelled as on a person card.
- **One unmatched block no longer switches off Follow and preview clicks** (issue #40). The warnings panel names the block.
- **WH40KRP** (issue #36): one skull, in the page band, and a readable scene number.

## 0.7.8

### 0.7.8: four new themes

- **Four more themes for any game system**: WHFRP (grim fantasy, grey torn panels, a running band of scrollwork and a plum chapter tab), The One Ring (brick red, Uncial headings, bands of red diamonds and stats in diamonds), WH40KRP (grimdark gothic, a black band, a skull over laurels and a dossier with a Clearance stamp) and Rogue Trader (navy and brass, a compass rose, star bullets and a sealed charter). Each has two handout papers of its own. Choose one on the adventure settings page; they work with Vaesen, Plain and any other game system. They are unofficial, fan-made looks with open-licence fonts and the project's own drawings.
- **Bands and stat blocks for theme authors.** A theme can now draw bands or a chapter tab behind every page, and its own look for a creature's stats. How to write a theme describes both. The four earlier themes print exactly as before.

### 0.7.7: full-width sections, pasted knowledge, and boxes inside a Box (issues #30, #33, #31)

- **A full-width section never covers a column** (issue #30). A map, a framed box or a quote standing in a column was sometimes drawn under a full-width section on the same page. Now the full-width section takes its own room; what does not fit beside it moves whole to the next column or page.
- **"She knows" lines become Information** (issue #33). When a pasted line is converted to a person, the lines after it that start with "She knows", "He knows", "Knows", "Hon vet", "Han vet" or "Vet" become Information inside the card. The word in brackets sets the variant, so "She knows (secret): …" is a secret; without brackets the item gets the usual variant. It is one undo step with the conversion.
- **The Box is the only frame** (issue #31). Information, read-aloud, checks, dice and pacing notes inside a Box no longer draw their own frames; a thin line separates them. Each keeps its label, icon and colours, the secret's fill included. Person and creature cards keep their frames.

### 0.7.6: a Latest release link on the website

- **Latest release** is the last entry of the documentation website's sidebar, after Status. It opens the newest release on GitHub, so it always points to the current download without the site being rebuilt. The in-app Help is unchanged.

### 0.7.5, step 6: suggestions, pictures, the Extensions tab and How to write an extension (issue #27)

- **The Extensions tab.** The bottom of the left pane has a second tab, Extensions, beside In this scene, while an extension is switched on. Each switched-on extension has its own section there, the most recently busy one open, with what it found, its pictures, its open suggestions and its settings. The list of findings no longer floats over the preview.
- **Suggestions.** An extension can suggest a new text for a whole block, or a new block after one. The suggestion shows under the block in the editor, with the changed words marked, and nothing changes until you accept it; Accept is one undo step. A suggestion for a block you have edited since cannot be accepted any more.
- **Pictures.** An extension can offer a picture. Use puts it in the adventure after the block it was made for, with its description for screen readers; for a person card, Set as portrait. Regenerate asks again; Cancel throws it away.
- **How to write an extension**, the third author guide, is in the Help menu and on the website, with a small worked example.

### 0.7.4, step 5: extension modules and Block all connections (issue #27)

- **Scriptorum is offline by default.** A new switch, Settings ▸ Application ▸ Block all connections outside the app, is on from the start, also on computers that had the weekly update check turned on. While it is on, Scriptorum sends nothing to the internet: Check for updates says so, with a button to the setting. The first start no longer asks about the weekly check; a short message says that Scriptorum is offline by default and how to get updates.
- **Extensions.** A new kind of module adds functions to Scriptorum with its own program code. Before one is installed, Scriptorum shows what it needs (what it reads, whether it changes the adventure, which addresses it connects to) and installs it only if you agree; an update that needs more asks again. One signed by the project says so; any other is marked unverified. Its licence must work with Scriptorum's GPL, and an extension that uses an outside service, such as an AI, can only suggest changes, never make them.
- **Settings ▸ Extensions** lists them. An installed extension does nothing until you switch it on. Each has its settings; a secret such as an API key is kept in the computer's own keychain. Removing an extension removes everything it stored.
- **Running.** A switched-on extension runs in a program of its own and reaches your adventure only as far as it declared. Its items appear in an Extensions menu and on a block's right-click menu, and what it finds appears in a list where a click goes to the place. An extension that changes the text does so only when you ask it to, as one undo step named after it ("Undo Heading tidy: Raise headings"). If it crashes or does not answer within 30 seconds, Scriptorum says so and carries on; after three failures in one session it is switched off.
- The chat, suggestion and picture panels and How to write an extension follow in 0.7.5.

### 0.7.3, step 4: the documentation website and the new logo (issue #34)

- **A documentation website** at [lyzio.github.io/Scriptorum](https://lyzio.github.io/Scriptorum/) (issue #34). It holds the two author guides, the API reference, this changelog and a Status page that lists what is planned, what is being looked into and what is waiting to be tested, from the open issues. The guides are the same text Help shows in the app, so the two always agree. The site uses the app's colours and logo, follows the reader's light or dark mode, and has search and a sidebar. It is rebuilt on every merge into main, whenever an issue changes, and once a night. It goes live once 0.7 is merged into main and GitHub Pages is switched on.
- **The new logo.** The logo is redrawn as line art on a transparent background, and is drawn straight on the window in About, on the welcome screen and in the start-up window, with no card or rounded corners, in light and dark mode alike.

### 0.7.2, step 3: lists, footnotes, links both ways, pasted labels (issues #5, #4, #17, #2)

- **Lists in the Visual editor** (issue #5). A bulleted or numbered list is shown as a list to type in, no longer as a locked block. Enter adds an item, Enter on an empty item ends the list, Tab and Shift+Tab change an item's level (up to three), and Backspace on an empty item removes it. Right-click or Format switches a list between bulleted and numbered; Insert ▸ List (and List in the + menu's Text group) adds one. The text stays Typst's own `- item` and `+ item`. A list with something the editor cannot show, such as a table inside an item, stays a locked block.
- **Footnotes edited in place** (issue #4). Click a footnote's chip to change its text in a small box, bold and italic included. Enter or a click outside saves; Esc cancels.
- **Links between codex entries go both ways** (issue #17). A link added on one entry's Linked to shows on the other entry's Linked to too, marked as set on that entry, and both printed cards list it. It is stored once; removing it on either side removes it.
- **Pasted labels go when converting** (issue #2). When a pasted line becomes an element, a typed label at its start ("Scene 1:", "SECRET:", "[Publikt]", "PERSON:") and a list marker are removed, and a variant label sets the variant. The lines right after it that start with one of the element's field labels ("Location:", "Present:", "Mood:", "Description:", "Linked to:") fill those fields. Names of codex entries that exist are linked; other names stay as text until the codex upgrade offers to link them. English and Swedish labels are recognised. One undo brings everything back.

### 0.7.1, step 2: themes, Columns section, the preview follows (issues #23, #20, #21)

- **Every theme with every game system** (issue #23). A theme is offered for every game system whose blocks it styles, so the Vaesen theme can be used with Plain and the general themes with Vaesen. A theme that lacks a template for a block of the game system is shown greyed out in File ▸ New adventure… and on the settings page, with the reason (for example "no styling for: Rumour"). Changing the game system now keeps the theme when it still fits.
- **Columns section** (issue #20). On a one-column page, Insert ▸ Layout ▸ Columns section (also in the + menu) sets the blocks inside it in 2 or 3 columns, right where it is written; the text after it is one column again. It is not offered on a two-column page.
- **The preview follows the editor** (issue #21). When you move to another block in the editor, the preview scrolls to it, about a third from the top, with a short mark beside it. The Follow switch in the preview's zoom bar turns this off, and is remembered. Scrolling the preview yourself pauses following for two seconds. Clicking in the preview still moves the editor to that place.
- **Fixed on the way:** in the Insert menu, Full-width section, Never split and Table of contents now sit under Layout, as they do in the + menu.

### 0.7.0, step 1: the internal API (issue #29)

- **Nothing changes for you.** Scriptorum looks and works exactly as before; this step reorganises how the interface talks to the core.
- **One layer between the core and everything that uses it** (design document F23): `scriptorum/api/`, with its operations grouped by area (app, adventure, codex, build, modules). Every operation takes and returns plain data, and a refusal comes back as a plain message, never a raw error. The window's bridge now keeps only what needs Qt (dialogs, windows, timers) and passes everything else to the API. Extension modules (issue #27) will use the same API later.
- **The API has its own version, 1.0,** and is described in `docs/API.md`. A test fails if its operations change without a new version.
- **One network gate.** The update check and the update download, still the only network requests Scriptorum makes and only when you ask, now go through one function; nothing else in the app can reach the network.
- **Fixed on the way:** opening a file that does not exist (for example from Open recent after it was moved) now says so plainly instead of failing without a word.
- **The Windows installer was tested with 0.6.9 and works** (reported by the project manager on 18 November 2026). 0.7 has not been tried on Windows yet; please report anything that does not work as an [issue](https://github.com/lyzio/Scriptorum/issues).

## 0.6.10 — 18 November 2026 (Milestone 6, fix build)

- **The update check finds updates (issue #26).** It asked for `scriptorium-update.json`, a misspelling, while each release publishes `scriptorum-update.json`, so it never found anything. It now asks for the right name, and a test checks that the app and the release script agree.
- **The logo.** Scriptorum has its logo: in Help ▸ About Scriptorum, on the welcome screen, in the start-up window and at the top of the README. It was made with an AI image tool and is licensed CC BY-SA 4.0; About ▸ Under the hood lists it with its licence. The file icons stay as they are.
- **A map's key in a column (issue #22).** The numbered key now sits beside an upright map only when there are at least 12 cm of width (a landscape page or a full-width section); in a column of a portrait page it goes under the map. Its text is left-aligned, so a narrow key no longer has wide gaps.
- **The window's zoom (issue #16).** Ctrl and the scroll wheel (⌘ on the Mac), and Ctrl with plus, minus and 0, zoom the whole window in steps from 50 % to 200 %. When it is not 100 %, the status bar shows it, for example "Zoom 110 %"; click it, or press Ctrl+0, to go back. The zoom is remembered. The preview keeps its own zoom.
- **The + menu in groups (issue #18).** The + button of a block shows its elements in columns: Text, Structure, Boxes, People, Rules, Handouts, Layout and Other, like the toolbar's groups, with only what fits at that place.
- **Fewer files on each release (issue #25).** A release now has the four installers, one `SHA256SUMS.txt` for all of them, and the update files: no separate install notes (they are inside the installers, and the Linux notes are in this description) and no separate source archive (GitHub's source archives of the release hold the app and the packaging kit, 1.0.4).
- **New entry ▸ Creature (issue #1).** A test now checks that the Codex's New entry makes and opens a Creature entry in a Vaesen adventure, and that a Plain adventure, whose game system has no Creature codex type, does not offer it.
- **Checks on GitHub.** The automated tests run on every pull request and every push to a build branch; a dependency audit (pip-audit and npm audit) runs weekly and on every pull request; every workflow uses its actions at their current versions, pinned to exact commits.
- **The Windows installer has not been tested yet.** If you try it, please report anything that does not work as an [issue](https://github.com/lyzio/Scriptorum/issues).

## 0.6.9 — 14 November 2026 (Milestone 6, fix build)

- **Change game system (F14).** File ▸ Settings… ▸ Adventure now lists every installed game system, so an adventure started in Plain can move to Vaesen (or back). Before anything changes, a short list says what in the adventure does not fit the new game system: dice it does not use (a d20 in Vaesen), creature values its stat block lacks (Plain's free stat lines), elements it does not turn on and codex types it lacks. Then the preview shows the result under "Previewing Vaesen 1.0.0" with Apply and Cancel. Apply changes only the game system and theme lines of the adventure; the text, codex, maps and handouts stay exactly as they are, so every person and place comes along. Nothing is deleted: what does not fit stays in the text, gets a warning on its line, and the adventure still prints (a d20 prints as the plain text "d20"). If the theme is made only for the old game system, the first theme offered for the new one is used, and you can pick another on the same page afterwards. One Undo brings the old game system back.
- **Every error at once (issue #12).** When several elements lack a required value (a scene's title, a person's name, a handout's title), all of them are listed in the warnings panel and marked on their lines after one build, instead of one at a time. Errors from Typst itself can still come one at a time, because Typst stops at the first.
- **A clue's text, written where you are (issue #7).** A new clue has no description. Text you type into its Information item now becomes the clue's description when you leave the box, so every other place that shows the clue prints it too. Undo takes it back. A clue that already has a description is never overwritten.
- **Raise all (issue #6).** When more than one heading skips a level, the warnings panel has a Raise all button that raises every one in one undo step.
- **macOS installers build again (F10).** Both .dmg builds of v0.6.8 stopped at signing: macOS refused Qt's web-engine framework when the whole app was signed in one pass with `--deep`. The frozen app had a stray folder in that framework (`Versions/Resources` beside `Versions/A`); the kit (1.0.3) now moves it where it belongs and signs every part from the inside out. The installers that did build are now attached to the release even when another platform fails.
- **A test that failed now and then (issue #11).** The map editor test T-WORLD-28 waits until the pin settings are shown instead of a fixed time.
- **The Windows installer has not been tested yet.** If you try it, please report anything that does not work as an [issue](https://github.com/lyzio/Scriptorum/issues).

## 0.6.8 — 13 November 2026 (Milestone 6, part D: installers built on GitHub)

- **Installers for every platform, built on GitHub.** Each release has the Linux AppImage, a macOS .dmg for Apple Silicon and one for Intel Macs, and the Windows setup program. **The Windows installer has not been tested yet:** if you try it, please report anything that does not work as an [issue](https://github.com/lyzio/Scriptorum/issues), so it can be improved.
- **Security fixes from code scanning.** Three regular expressions in the relationship chart's library (Cytoscape.js) could take a very long time on some text; they are replaced, while bundling, by ones that mean the same and cannot. Scriptorum never passed them any text, so nothing could be exploited.
- **The packaging kit is in the repository,** in `packaging/` (kit 1.0.2). Its README says how to build an installer by hand on each platform, as before; you can now point it at this folder itself.
- **Every tag builds every installer.** Pushing a tag `v<version>` on main runs `.github/workflows/installers.yml`: the AppImage on Ubuntu 22.04, the .dmg for Apple Silicon (macos-15) and for Intel Macs (macos-15-intel), and the Windows setup program, each with the kit's own seven steps and smoke test. They are attached to the release v<version>, beside the signed update files of the release job. GitHub's standard machines are free for a public repository.
- **Test installers from any branch or tag:** Actions ▸ Installers ▸ Run workflow. The results are downloads of that run; tick "attach" with a tag to add them to that tag's release (this is how v0.6.7 gets its installers).
- **The kit always uses the app's own pins.** It reads PySide6, typst, spylls and cryptography from this `pyproject.toml` and installs exactly those, so it can never fall out of step with an app version. cryptography and its package metadata now go into the installed app, so updates (F22) work there.
- **Fixed in the kit:** `--release` refused every build from 0.6.7 on, because it found the placeholder text in `updates.py`, where it stays as a constant; it now checks the value of `UPDATE_URL`.

## 0.6.7 — 13 November 2026 (Milestone 6, part C5: install updates)

- **Download and install (F22).** When Help ▸ Check for updates… finds a newer version made for this app's Python, Qt and Typst, it offers Download and install beside the download page. Nothing is downloaded until you click. The pack is checked (size, checksum and the project's signature) and unpacked into your own Scriptorum folder, in `app-versions/`, and the window says "Ready. The update is installed the next time Scriptorum starts." Open adventures are not interrupted, and the installed app itself is never changed. A version that needs a newer Python, Qt or Typst says "This version needs a new installer" and offers only the download page.
- **Signed updates (F22).** Every update file and every pack is signed with the project's private Ed25519 key, which is kept outside the app and the repository; the app holds the public key in `scriptorum/core/update_key.py` and uses nothing that is not signed with it. The signature library is cryptography 48.0.1 (Apache-2.0 OR BSD-3-Clause), the newest version that still runs on Intel Macs with macOS 12. **The project's key** was made by the project manager on 13 November 2026: its public key is built in, and the private key is kept outside the repository and as the GitHub secret `UPDATE`.
- **The start-up step (F22).** `python -m scriptorum` (and the `scriptorum` command) first looks in your own folder for a newer verified version made for this Python, Qt and Typst, and runs it from there; otherwise it runs its own version as before. A version that fails to start is set aside: Scriptorum goes back to the previous one (at once after an error, or at the next start after a crash) and says so. Help ▸ Go back to version X does the same by hand, and is offered only while a version from your folder runs. Only the newest and the previous version are kept. Adventures, modules, palettes and settings are never touched.
- **The update address (F21, F22).** The built-in address is now the GitHub release address, `https://github.com/lyzio/Scriptorum/releases/latest/download/scriptorium-update.json`. Settings ▸ Application ▸ Updates has an Update address field: an https address entered there is used instead, for the check and the download; anything else is refused with a plain message, and Use built-in address clears it. The Check for updates window names the address it used. A signed update file may say that the address has moved; Scriptorum then asks whether to use the new one.
- **Releases are made on GitHub (F22, D12, decided 13 November 2026).** Pushing an accepted build's tag on main, `git tag -a v0.6.8 -m "What is new."` then `git push origin v0.6.8`, starts the release job (`.github/workflows/release.yml`). It runs in the environment `release` (where you can require your approval), signs with the key kept as the repository secret `UPDATE` (the whole key file, BEGIN and END lines included), and attaches the update pack and the signed `scriptorum-update.json` to the release v0.6.8; you add the installers after. The release is never marked pre-release, since GitHub's "latest" address skips those. It runs on a standard GitHub runner, free for a public repository, and builds nothing else. The same script runs on your own machine too: `python tools/release.py keygen` makes the key once, and `python tools/release.py 0.6.8 --note "…"` on the tagged commit of main writes the files into `dist-release/` (`--publish` uploads them). It refuses an untagged commit, changed files, a version that is not the app's, a key kept inside the repository, and a missing or wrong secret.
- **Paragraphs fill the editor's width (issue #8).** In a wide window, in full screen and with the preview hidden, running paragraphs and headings now use the full width of the editor column, like the frames.
- **A short block's menu stays usable (issue #9).** The ↑ ↓ + × buttons sit in a 2 × 2 square beside the block, and while the pointer is on them no other block's menu shows, so a one-line block's lower buttons no longer hand over to the next block.

## 0.6.6 — 13 November 2026 (Milestone 6, part C4: the codex)

- **Convert to codex entry, everywhere it fits (F3).** Right-click a person card, a creature, or any block whose kind is the card element of a codex type, and choose Convert to codex entry. A new entry gets every field the block has; a field the codex type lacks stays on the card in the text (in the editor under "Kept on this card"), so nothing is lost. The block becomes a card of the entry and prints as before. Information written inside a person card stays inside and is known by the entry. One Undo brings back both the card and the codex. A codex card does not offer it.
- **A taken name, and several fitting types (F3).** If an entry of that type has the same name, you are asked "Link to the existing Ulrika, or make a new entry?". Link first lists every value that differs ("Mood: card says ‘nervous’, entry says ‘calm’"), keeps the entry's values and fills its empty fields from the card. When several types fit, you pick the type first.
- **Pickers for Person, Creature and Clue (F3).** Insert ▸ Person and Insert ▸ Creature open a small picker: the codex's people (or creatures) first, narrowed as you type (Enter takes the first), then New codex person… (or creature), then Write a loose card here. A new entry and its card are one undo step. The Codex card item lists only places, clues and your own types.
- **Clues as Information (F3, 11.3).** Information has a Clue field. Insert ▸ Clue (in the Insert menu, after Information) picks or makes a clue and inserts a Hint linked to it, inside the person card when the cursor is in one. It prints the clue's description, with a small clue mark and the clue's name; on the cards of others who know it, as a pointer with its page. The editor shows the clue's text with an Edit the clue button. A Clue entry shows who knows it, and the clue overview lists that too.
- **How to play and the Clues line (11.4).** A person (card and codex entry) has How to play, printed right under Mood with a small HOW TO PLAY label. A Clues line lists each clue connected to the person, through clue Information they know or through Linked to, with its page. Neither prints when empty, so other cards print exactly as before.
- **Codex actions never fail silently (F3).** A read-only adventure says "This adventure is read-only"; an unexpected error says so in plain words and writes the details to a crash log in the app's own folder.
- **Own codex types.** The New type editor has "Shown in the text as": a codex card, a person card or a creature. A type shown as a person card is offered by Convert to codex entry on person cards.

## 0.6.5 — 13 November 2026 (Milestone 6, part C3)

- **Sub-headings from anywhere, and outside scenes (F4).** Insert ▸ Sub-heading 1, 2 and 3 works wherever the cursor is. Inside a scene the sub-heading goes into the scene just after the Box, card or check that holds the cursor. Outside any scene (an info page before the first scene, or after an act heading) it goes where the cursor is. Outside a scene they print in the same styles but are tagged one level higher, so the accessible PDF and the bookmarks have them under their act with no level skipped. The outline lists them, and they fold and drag like the others.
- **End of scene (F4).** Insert ▸ Structure ▸ End of scene moves everything after the cursor out of the scene, just after it, so you can write an info page between two scenes. No marker is written: a scene's text already ends at its closing bracket. Each scene now ends with a thin "End of scene" line in the editor; Alt+→ / Alt+← and dragging move blocks into and out of a scene.
- **The editor fills its pane (F4).** The editor column now follows the window, in full screen and with the preview hidden. Paragraphs stop at about 100 characters; field rows use the full width.
- **Back to the same place (F4).** Coming back from the Codex, a map, the relationship chart, or another adventure tab returns to the same scroll position, block and caret.
- **Numbered pins and a map key (F5).** Pins show a number; the key beside the map (or under a wide one) lists number, name and the pin's note. Numbers follow the order placed and can be changed. The handout version lists only the pins of handout layers.
- **Lines on maps (F5).** The Line tool joins two pins (the line follows them) or draws a free line ended by a double-click. Solid or dashed, with an optional label along it; each line follows its layer's Show in handout.
- **Only as handout (F6).** Tick it on a handout and the adventure PDF prints only "Give out Handout 1 · title" in its place; the handouts PDF is unchanged.

## 0.6.4 — 13 November 2026 (Milestone 6, part C2: the editor)

- **Three levels of sub-heading inside a scene (F4).** Sub-heading 1, 2 and 3 are in the toolbar's Structure group, Format ▸ Style and Convert to. In the text they are `===`, `====` and `=====`. Right-click ▸ Raise or Lower, or Shift+Tab and Tab in the heading, changes the level; Lower is not offered where it would skip a level. A sub-heading moves with everything under it, up to the next sub-heading of the same level or higher. They fold like scenes, and the outline shows them indented under their scene.
- **Sub-headings in print (F7.4, F7.7, F17).** Each level has its own smaller heading style in every theme (set in the theme's `_style.typ` with `sub-heading-style` and `sub-heading-space`). A sub-heading never starts a page by itself and is never left alone at the foot of a page or column. PDF bookmarks nest acts, scenes and sub-headings; the table of contents still lists only acts and scenes. The accessible PDF tags them as levels 3, 4 and 5.
- **Older text with a skipped level.** An adventure with `====` directly under a scene opens unchanged; the warnings panel says which heading skips a level and has a button to raise it. The example adventure's five such headings are raised, so its accessible PDF now passes.
- **A bigger grip and Scriptorum's own dragging (F4.13).** A grab strip runs down each block's left side. Dragging shows a faint copy of the block and a drop line where it will land; where it is not allowed there is no line, the pointer says not allowed, and the status bar says why. The editor scrolls near its top and bottom edge. Esc, or letting go outside the editor, cancels. The system's drag-and-drop is no longer used, so the window can no longer lock up during a drag.
- **Into and out of containers (F4.13).** At the edge of a Box, quote or other container, move the pointer right to go one level in and left to come out: every 24 pixels is one level, and the drop line moves with it. An empty Box shows "Drop here" while you drag. Alt+→ moves a block into the container just above it, Alt+← moves it out; ↑ ↓ and Alt+↑ / Alt+↓ step out at a container's edge. A block goes only where it is allowed: a person card holds only Information.
- **Information keeps who knows it (11.4, F3.6).** Dragging an Information box into a codex person's card moves that person from Known by to the card; dragging it out puts them back in Known by. Between two cards the knowledge moves from one person to the other. Out of a loose person card, the status bar says that person no longer knows it.

## 0.6.3 — 12 November 2026 (Milestone 6, part C1)

- **Breaks that break (F4, F7.4).** A column break, page break, table of contents or relationship chart inserted in the editor is now written with its brackets, `#column-break()`. Before, it was written `#column-break`, so Typst printed "(..) => .." and did not break. Every element with no body and no fields filled in is written this way. An older adventure that still has `#column-break` without brackets prints correctly too: the build adds the brackets in its own copy, and your file stays unchanged until you edit that block.
- **More air in every theme (F8).** Line spacing in running text is about 0.8 em (was 0.62) and paragraph spacing about 1.2 em (was 0.9). Text inside cards and boxes uses the same line spacing and is left-aligned, so no wide gaps open between words in narrow frames; running text stays justified. Table cells are left-aligned for the same reason. Each theme sets its spacing once, at the top of its `_style.typ`; How to write a theme has a new Spacing section. On the person card there is a small gap after the name and after Mood, a little more before Linked to, a medium gap before What they know and a small gap between the things the person knows; creature and codex cards are spaced the same way. The example adventure grows from 8 to 9 pages, and its people page moves from page 3 to page 4.
- **"What they know" only when there is something under it (11.4).** A person card with nothing known no longer prints the heading.
- **Person portraits (11.4).** A codex Person has a Portrait field, so the picture follows the person into every card; a loose person card has its own. Choose a JPEG or PNG; other files are refused. It prints in the card's top-right corner at about a third of the card's width, never cropped, in the theme's thin frame, with the name, mood and description beside it and the rest under it. Give it a description for screen readers: preflight warns when it is missing (the accessible PDF stops), and when the picture is below 300 dpi at its printed size. A card without a portrait prints as before. Portraits never go into the handouts PDF.
- **Help ▸ Check for updates… (F21).** Reads one small file over https from a fixed address. Until the project chooses that address, the app holds the placeholder "Paste update url here" and says that no update address is set yet, without making any request. With an address: a newer version shows its number, what is new and a button that opens the download page in your own browser; otherwise it says Scriptorum is up to date, or that the address could not be reached. At first start Scriptorum asks once whether to check every week; the answer is off by default. The weekly check can be switched in File ▸ Settings… ▸ Application. This is the only network request the app can make; the web view, Typst builds, modules and palettes stay offline.

## 0.6.2 — 12 November 2026 (Milestone 6, part B: safer builds)

- **Safer builds (F7.1).** Every Typst build runs in a separate helper process that starts with the app and is reused, so the preview is as fast as before. A build that takes longer than 60 seconds is stopped, and the status bar says: "The last build was stopped after 60 seconds, probably because of a theme or module." The preview keeps its last good pages, and the next edit tries again. Exports have the same limit and write no file when stopped. If Typst crashes, only the helper goes down: your text is untouched, and the next build starts a new helper.
- **Module checks with the same limit (9.7).** Installing a module whose build never finishes is refused within 60 seconds. Help ▸ Check installation's theme self-test finishes and names such a theme instead of hanging.
- **Page script policy (F9).** Both of the app's pages carry a Content-Security-Policy: only Scriptorum's own two script files may run. Inline scripts, scripts from anywhere else and `eval` are refused.
- **Full screen (F9).** The button at the right end of the toolbar, View ▸ Enter full screen, or F11 (Ctrl+⌘+F on the Mac). The menu bar, toolbar and status bar stay. The button, the menu or Esc go back. Scriptorum remembers it for the next start.
- **About window (F9).** Help ▸ About Scriptorum has three tabs:
  - **About:** the version, "Idea by lyzio · lyzio.net" and the GPL, with its full text.
  - **Under the hood:** every part Scriptorum is built on, with its version, what it does and its licence. Click a row for the full text.
  - **Licences:** the full text of each licence used.
  Everything is stored in `scriptorum/licences/`, so it works offline. lyzio.net opens in your own browser.
- **Fixes after part A:** leftover milestone texts are gone, including "Margins, headers and footers … arrive in M5". The greyed File ▸ Save for sharing… is gone. The empty Insert menu now says "Open or create an adventure first", or "This adventure is read-only".

## 0.6.1 — 12 November 2026 (Milestone 6, part A: modules)

- **File ▸ Settings… ▸ Modules is the module manager.** It lists every installed module with its kind, version, ID and description, and, for game systems, themes and element kits, which adventures on your Recent files list use it.
  - **Install module…** installs a `.scmod` file. It first checks the manifest, the file types, every font (the font guard), the required modules, that no Typst file imports a package by name, that a theme has a template or the generic frame for every element, and that the module builds with a test adventure. When a check fails it says why, in plain words, and nothing is left behind. The same file twice says it is already installed. The same ID and version with other content is refused, since adventures use exact versions.
  - **Disable / Enable.** A disabled module stays on the computer but is offered nowhere. An open adventure that uses it switches to protected mode at once, and back when it is enabled. Disabling asks first and names the adventures that use it.
  - **Remove** asks first, naming the adventures that use it. Modules that come with Scriptorum can be disabled but not removed. Core elements, English and Claret & Ink can be neither. A palette or interface language in use must be swapped first.
  - **Save as .scmod file…** writes an installed module as one file, to send along with an adventure. Modules that come with Scriptorum need no file.
- **Sharing an adventure.** An adventure never carries its modules. Send the `.scav` file and the `.scmod` files of every module it uses that did not come with Scriptorum. Opened without them, the adventure opens in protected mode, and its message lists every missing or disabled module by name, ID and version: "You need these modules to edit or export this adventure: …". Once they are installed, it opens normally.
- **Versions.** Settings ▸ Adventure has a version choice beside the game system and the theme. Picking another installed version shows it in the preview with a bar: "Previewing Ink 1.1.0. Nothing in the adventure has changed yet.", with Cancel and Apply. Only Apply changes the adventure, and only its module lines. An export never uses a version on trial. A new main version (2.0 after 1.x) warns first that the adventure may use things it lacks; those are drawn in a plain frame with a warning.
- **Safer .scmod files.** A file whose entries would land outside its own folder (`../`, an absolute path, a link) is refused whole, with the entry named. The check compares resolved paths, not path text.
- **No packages by name.** A module whose Typst imports `@preview/…` or any other `@namespace/…` is refused at installation, and every build checks again before compiling. The file and line are named in both cases.
- **The author guides** now install through Settings ▸ Modules in their Testing and Packing sections, with no copying by hand and no restart.

## 0.5.4 — 12 November 2026 (Milestone 5, part E: author guides)

- **Help ▸ How to write a theme** and **Help ▸ How to write a game system** open a guide inside the app, with contents at the left that jump to each section, and a button at the foot that opens the other guide. They need no internet access.
- The guides' text is interface text in `scriptorum.en` (`strings/guide-theme.json` and `strings/guide-game-system.json`), so a translation of the interface translates them too (F15). They are written in `tools/guides/*.md`, the same files kept in the project as documents, and `python tools/make_guides.py` turns them into the interface text; a test fails when the two differ.
- The theme guide covers the folder and manifest, every template and what it receives, page setup, fonts, ornaments, handout papers and the print-friendly rules, labels, licence and the unofficial notice, testing and packing, with Legends and Lattes and Call of Cthulhu as worked examples. The game-system guide covers turning on elements, the creature stat block, dice, codex types, elements of its own, labels and language modules, licence, testing and packing, with Vaesen as the worked example.
- The guides' own examples (a game system called Harbour Tales with an element of its own, and a theme made from a copy of Plain) are built by the tests exactly as written, so a reader who follows a guide gets a module that installs and prints.

## 0.5.3 — 12 November 2026 (Milestone 5, part C: accessible PDF)

- **Every PDF is tagged** for screen readers: headings, reading order, lists, table header cells and the document language. The title on the title page is the first heading (level 1), act headings are level 1, and scene titles are level 2, drawn exactly as before. Ornaments, frames, stains and folds are marked as decoration, which screen readers skip.
- **Document language** (Settings ▸ Adventure, under the look). English by default; Swedish and the language of any installed adventure-language module are offered. It is written into the PDF, sets hyphenation, chooses the spell-check dictionaries (Swedish only, or English only), and chooses the module for the printed words.
- **Descriptions.** Every image in the text has a "Description for screen readers" field under it, and every map one in the map editor. Preflight warns when one is missing.
- **File ▸ Export ▸ Accessible PDF (PDF/UA)…** writes a PDF/UA-1 file. It needs every image and map described, and headings that do not skip a level; when something is missing it says what and where, on the author's line.
- PDF/A-2b and PDF/UA-1 can be combined with the pinned Typst 0.15.0 (checked in a test). The print-shop version stays PDF/A-2b.

## 0.5.2 — 12 November 2026 (Milestone 5, part B: print)

- **Page settings (F7.3).** Settings ▸ Adventure now also sets the margins (top, bottom, inside, outside), a header line, a footer line and page numbers, each showing where its value comes from. **Classical proportions** fills in margins in the classic 2 : 3 : 4 : 6 proportions for the paper. The page says how wide a column is, and warns when it is narrower than 45 mm.
- **Page starts (F7.4).** For each element kind: always a new page, only when needed, or never. **Compact** lets nothing start a page by itself. Two new layout markers in Structure: **Full-width section** (spans every column, floats to the top or bottom of its page) and **Never split** (keeps what it holds together). Typst's own rules already keep headings with what follows and avoid single stray lines.
- **Show breaks (F7.2).** View ▸ Show breaks marks page breaks, column breaks and forced page starts in the preview. Exports never show them.
- **Two pages and Own window (F7.2).** The zoom bar has **Two pages** (a printed book's spread: page 1 alone on the right) and **Own window** (the preview in a window of its own, with the same zoom bar, following every build). Both are also in the View menu.
- **Exports (F7.6).** File ▸ Export adds **Booklet PDF** (two pages per sheet on the next size up, A4 on A3 or A5 on A4, in fold order or side by side, without links or bookmarks) and **Print-shop PDF** (3 mm bleed by default, crop marks, PDF/A-2b). The booklet's order and sheet and the bleed are set under Printing in Settings ▸ Adventure.
- **Preflight (F7.5).** Every export checks that all fonts are embedded (else it stops), that each font has å, ä and ö, and that every image prints at 300 dpi or more (warning with its line). Warnings are counted in the status bar; a click opens the warnings panel, and a warning with a line takes you there.
- **Navigation (F7.7).** **Table of contents** (Insert menu) lists acts and scenes with their pages, each a link. **Footnote** (Insert menu) asks for its text and goes into the sentence as a chip; it prints at the foot of the page. The PDF has bookmarks for acts and scenes.

## 0.5.1 — 12 November 2026 (Milestone 5, part A)

- **Plain game system and Plain theme (F8).** The standard choice for an adventure written for no particular published game. File ▸ New adventure offers them first and preselects them; Vaesen and the other themes can still be picked.
  - *Plain game system* (`scriptorum.plain-system`) turns on every element of the core element kit. Dice use plain notation: `d6`, `2d10+1`, `d100`. A creature has no fixed stats: you write free lines such as "Strength 3", one per line, plus the usual sections. A check is free text with an optional difficulty.
  - *Plain theme* (`scriptorum.plain`) is a general theme, offered for every game system. Black text on white with one mid-grey; Libre Baskerville text and Playfair Display headings; thin single rules, no ornaments; the secret box is a thin double rule on pale grey; read-aloud text is italic with a rule at the left. Its handout papers are the Vaesen papers in greys. It prints sharply on any black-and-white printer.
- **Start-up window with checks (F9).** A small window in your palette comes first and ticks five checks: modules, fonts, spelling dictionaries, a one-line Typst page, and Scriptorum's own folders. When all pass it closes by itself and the main window opens (with the adventure you double-clicked, if any). When one fails, the window stays open and gives the reason in plain words. **Continue anyway** opens the app without that part, and a quiet bar in the window names what is missing. **Copy details** copies the results. **Help ▸ Check installation…** shows the same list on demand and can run the slower theme self-test. The dictionaries are loaded by the start-up window, so spell check is ready at once; without them spell check says it is unavailable instead of waiting.
- **Zoom in the live preview (F7.2).** A zoom bar on top of the preview: − and +, the size ("125 %"), Fit width and Whole page. Ctrl and the scroll wheel (⌘ on the Mac) zoom around the pointer; Ctrl + plus, Ctrl + minus and Ctrl + 0 work while the preview has focus. 50 % to 400 %, always sharp (the pages are SVG). The zoom holds while you type, and each adventure opens at the size you left it; this is kept in Scriptorum's own folder (`view-state.json`), never in the .scav file.
- **Palette editor: Save next to Done (F16).** While a new palette is edited, its Save and Cancel sit at the foot of the Settings window next to Done, always in view. Closing Settings with unsaved colours asks Save, Don't save or Keep editing; a save that fails shows its reason there.

## 0.4.2 — 11 November 2026 (Milestone 4: Vaesen look)

Everything M3 did, plus:

**The Vaesen look (F8, D16, approved mockups 12.2 to 12.4)**
- The final fonts, all open-licence static weights bundled in the theme: **Berolina** for the title page and act headings, **Playfair Display** for scene titles and headings, **Libre Baskerville** for the text, **Cormorant Garamond** for read-aloud text and the secret box (Medium on the fill), **Acme** for labels and box titles.
- The **secret box**: a double frame with a red scroll and a pale grey or pale beige fill, chosen in Settings ▸ Adventure (F7.3).
- The **open curl frame** around Hints, Public information, checks, creature stat blocks and Boxes. Lists get a **pen-nib bullet**, bold at the start of a line prints as a **label in capitals**, tables get **beige bands**.
- Frames, curls, the scroll, bullets and the hourglass are the project's own drawings (`ornaments/`, made by `tools/make_ornaments.py`).

**New elements (section 11)**
- **Box** (11.10): a framed text box with an optional title; paragraphs and tables.
- **Quote** (11.11): Framed, Scrap of paper or Plain; title, signature (text or a codex person, whose handwriting it borrows), description, handwriting, tilt −5° to +5°, tint on the scrap.
- **Pacing note** (11.12): a small hourglass and a note about time for the Game Master.
- A scene's **Type** (11.1): "SCENE 2 · CLIMAX".

**Handouts (F6.5)**
- **Six hands** in the core element kit, so every theme offers them: Everyday hand, Copperplate, Flowing hand, Note hand, School hand, Typewriter. Files still store the font's name.
- **Tilt** −5° to +5° and the **Parchment** paper.
- **Long handouts on several sheets**: a slightly long letter is set up to 15 % smaller; a longer one continues on further sheets with "1 of 2" captions and "./." at the foot of each sheet but the last. The Handouts tab shows the number of sheets; more than 4 gives a warning.

**Two general themes (F8)**: **Legends and Lattes** (cozy fantasy) and **Call of Cthulhu** (1920s cosmic horror). A theme that needs only the core element kit is offered for every game system. Change the theme in Settings ▸ Adventure: the adventure re-renders at once, and its text, codex and maps never change.

**The app (F9, F16, F18)**
- **Claret & Ink** palette in **light and dark mode**, with a small Light / Dark switch at the right of the menu bar, and Follow the computer.
- **Six menus**: File, Edit, View, Insert, Format, Help. Export is under File ▸ Export.
- **The toolbar's insert groups**: Structure, Boxes, People, Rules, Handouts (Phosphor Light icons), plus Table and Image and the paragraph style. A group lists only what the game system turns on.
- **File ▸ Settings… (Ctrl+,)**: Application (spell-check language, start mode, snapshots, crash logs, interface language), Colours (palette, light/dark, text sizes, **New palette from this one** with a colour picker for every colour, Reset to Claret & Ink), Modules (the installed modules) and Adventure (the former adventure settings page, plus theme, secret-box fill and Add font).

**The example adventure (F20)**: *Jätten Finns skuld*, a Vaesen adventure in Lund at All Saints' 1868. Open it from the welcome screen or Help; a copy is saved in your documents.

**Also:** act headings in a row share a page with the first scene (F7.4); a new adventure starts with its first scene and no title line (F7.9).

## 0.3.2 — 6 November 2026 (Milestone 3: world-building)

Everything M2 did, plus the codex, maps and handouts (design document F3, F5, F6). Each one is written once and used everywhere.

**Codex (F3)**
- The **Codex** tab lists every entry by type and folder, with a search box. The built-in types are Person, Place, Clue and Creature. Item and Faction come later (L10, L11), and **New type** lets you make your own type with text, formatted text, number, image, link and choice fields.
- An entry opens in place of the editor: its fields, folder, tags, and **where it is used**. That covers the scenes it appears in, the pages it printed on and the entries that link to it. **← Back to the text** returns to the editor.
- In the text an entry appears as a **mention** (its name), a **card** (the whole entry) or a **"see page"** line (its name and the page of its card). Use the entry's buttons or Insert → Mention / Codex card / See page.
- A scene's Location and People present, a person's Linked to, Information's Known by and a handout's Written by are **codex links**. Type or paste a name: a known name is linked, and a new name becomes a new entry.
- **Renaming** an entry changes every printed name; the text itself never changes. An entry that is still used cannot be deleted, and the message says where it is used.
- Right-click selected text → **Make a codex entry of the selected text**. Right-click an M2 person card → **Turn this person into a codex entry**.
- Information known by a person is listed on their card: **in full where it is written**, as a **short pointer with its page** elsewhere.
- The **relationship chart** (Codex → Relationship chart) lays out the entries that link to each other. Drag them where you want; the printed chart (Insert → Relationship chart) uses the same places.
- **Clue overview** and **Index of people and places** at the end of the adventure PDF, each switched on in Adventure settings.
- The **"In this scene"** panel under the sidebar lists the codex entries of the scene the cursor is in.
- **M2 adventures:** a banner offers to turn the text in Location, People present, Linked to and Written by into codex links. You choose what to link; the rest stays text. One Undo takes it all back.

**Maps (F5)**
- **New map** from a JPEG or PNG picture. The map editor has layers with **Show in handout**, and tools for pins (linked to codex entries), labels, areas (3 to 15 corners) and notes. In **Browse**, a click on a pin opens its entry.
- Put a map in the text; tick **Handout also** to make it a handout. The adventure PDF prints every layer; the players' copy only the layers set to show in handouts.
- A map image that is below 300 dpi at its printed size gives a warning.

**Handouts (F6)**
- Handouts are numbered #1, #2… in adventure order. In the adventure PDF each one shows its number where it is given out.
- The **player PDF** (Export → Export handouts PDF…) holds only the handouts, one per page. Each sits on a drawn sheet of paper (F6.5, revised 6 November): a torn, hand-drawn outline in dark brown with a thin tan line inside it, a curled corner, dashed fold lines and small spot rings; worn paper adds pale stains and deeper tears. The lines and marks may be coloured, but **the paper itself is never filled**, so it prints well. The look differs per handout but is the same on every build. **New look** gives a handout another look without touching the text. Under each sheet is its caption, "HANDOUT 1 · title".
- Three papers: **Letter** (the default for new handouts), **Worn** and **Plain**.
- Two handwriting fonts ship with the Vaesen theme: **Homemade Apple** (Apache 2.0) and **Pinyon Script** (SIL OFL). A person's handwriting is used on handouts they wrote.
- **Easy-read copies** (Adventure settings) follow each handout in the player PDF; they are off by default.
- **Handouts only** (toolbar or View menu) shows exactly what the players will get in the preview. The **Handouts** tab lists them in order.

**Also new**
- Each change in the codex, a map or the chart is **one undo step** (Edit → Undo).
- An adventure language module can replace the printed words (9.6.6). None is bundled; the setting arrives with the document language in M4.

## 0.2.2 — 6 November 2026 (Milestone 2: writing and safety)

Everything M1 did, plus:

**Writing (F4, F8.3)**
- **Every element** from section 11, all in the core element kit and turned on by the Vaesen game system: scene, read-aloud, Information, person, creature (with Vaesen's Might, Body Control, Magic, Manipulation and Fear), countdown with its steps, dice (in a sentence or as a rule of their own), check and handout.
- **Hybrid mode**: the formatted text, with the source of the block under the cursor in an editable box below it (F4.1).
- **Right-click → Convert to and Insert after** (F4.2). A pasted line becomes a scene, read-aloud, Information, person or act heading in one undoable step; a scene takes in everything up to the next scene.
- **Insert menu** with act headings, every element, tables, images and layout markers, with shortcuts. Ctrl+D asks whether you want dice or a check (F4.4).
- **Tables**: Tab moves between cells, Tab in the last cell adds a row, and cells pasted from a spreadsheet fill the table. The header row repeats on every page (F4.5).
- **Images**: drag a picture into the editor, or Insert → Image…; it is copied into the adventure (F4.6).
- **Find and replace** across the whole adventure (F4.7). Link names are never changed.
- **Spell check** in Swedish and English (British and American), with suggestions on right-click (F4.8).
- **Outline** with acts and scenes: drag them to reorder (F4.9).
- **Moving blocks**: the "::" grip handle (drag), ↑ and ↓, and Alt+↑ / Alt+↓. Each move is one undo step and only goes where it is allowed (F4.13).
- Pasting text of several lines gives one paragraph per line straight away.

**Safety (F2)**
- Several adventures open at the same time, in tabs (F2.2).
- An adventure already open in another window opens **read-only** there; Save as still works (F2.3).
- Open and save an **unpacked folder**, for authors who use Git; only changed files are rewritten (F2.4).
- A **recovery copy** at each pause in typing; after a crash the next start offers to restore it (F2.5, F2.8).
- A **snapshot** every 15 minutes while there are changes; File → Revert to previous version (F2.6, F2.7).
- **Protected mode** when a module is missing: nothing is changed and export is switched off (F2.9).
- Adventures cannot reach files outside themselves (F2.10). Crash logs stay on this computer (F2.11).

**Print and settings**
- A **title page** from the adventure's details (F7.9), and act headings that share their first scene's page (F7.4).
- **Adventure → Adventure settings…**: title-page fields, page size, orientation and columns, each showing where its value comes from. Page setup is no longer in the toolbar (F7.3).
- **Editing on the page**: click an element in the preview to edit it in a popover (F12 stage 1).
- **Font guard**: Adventure → Add font… accepts only fonts under an open licence and stores the licence with them (F11).

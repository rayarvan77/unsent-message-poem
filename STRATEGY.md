# Strategy — "Drafts": A Poem for the Last Message You Never Sent

## What the poem is

"Drafts" is a free-verse poem about the most ordinary kind of unsent
message: the one that never left the phone. A text typed at 2 a.m.,
rewritten seven times, deleted word by word until the screen was blank
again. The speaker never sent anything — and that is the point. The poem is
about the message's afterlife: it lives on as a draft, a grey ghost in the
phone that wakes whenever the other person's name lights up a screen.

The feeling it targets is quiet, not dramatic: typing "I miss you",
watching the backspace eat it, telling yourself silence is safer, then
admitting the story was a lie. Anyone who has typed and deleted knows this
from the inside, and the poem puts them back inside it rather than
explaining it.

## How it meets the judge's criteria, in order

**1. The feeling of the unsent message.** The poem never summarises the
feeling — it stages it. The reader watches the message written and unwritten
in real time: "I miss you — three words, then backspace, backspace, until
the sentence was a white field again." The core is the closing turn:
self-protective reasoning ("I tell myself you wouldn't have answered")
collapses into admission — "I did. At 2 a.m. I always do." The unsent
message is not an absence; it is a presence that keeps returning.

**2. Craft — imagery, rhythm, language.** The imagery comes from the phone
itself, so every image earns its place: the screen as "the only light in the
room", a name typed "like a door I was afraid to open", a draft as "a small
grey ghost", the cursor blinking "like a heartbeat". The rhythm is plain
spoken English in short lines, and the breaks do the emotional work — the
backspace line breaks the sentence the way the speaker breaks it.
Repetition is spare: "I tell myself" twice, then the turn.

**3. Originality.** Most poems about unsent messages reach for letters,
bottles, or the sea. This one stays with the draft folder — a modern,
specific, slightly embarrassing object almost no love poem dignifies. Its
fresh angle: the draft is not a failure to communicate but communication
with oneself. The truest version was "deleted before I could read it
twice", yet it is still there, "waiting for the courage I never quite
learned to send".

**4. Fit to the theme.** The poem is exactly on brief: one poem, in English,
about the last message the writer never sent. It names the hour (2 a.m.),
the act (typing, deleting, not sending), and the message itself ("I miss
you", "I'm sorry").

## Key craft choices

Three images do the heavy lifting. The **draft** is the central metaphor: a
message with "no address, no send button pressed" is a ghost — present,
unread, unanswerable. The **ghost** says the unsent words did not disappear;
they haunt. The **cursor-as-heartbeat** turns interface into body: "the
unsent words are the loudest thing in the house" — silence, made audible.
Around these, the poem turns on one hinge: before the final stanza is
self-deception ("I tell myself"), after it is confession ("I did"). Without
that turn it would be a lament; with it, an admission — and admissions make
a reader feel something rather than merely understand it.

## Why the title is "Drafts"

The title does quiet work. "Drafts" names the folder where the message
lives, but also what the speaker is: a draft of a person, unfinished,
unsent. It is the poem's only plural — one draft would be a single failure,
but drafts are a habit, and the poem is about a habit, not an incident.

## Why the program is deterministic and safe

The program is one Python file using only the standard library. It holds the
poem as a fixed string, validates it against the gate (non-blank, 1 to 1000
characters), writes exactly that string to the output file, reads it back,
and confirms byte-for-byte equality. No network, no randomness, no external
files, no secrets — only the poem. Every run produces the identical file.

## Inside the gate

The poem is 952 characters, under the sealed gate's 1000-character maximum.
Plain UTF-8 text, a single poem, original work written with AI assistance.
The program writes only the poem.

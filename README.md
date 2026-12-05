# Drafts — A Poem for the Last Message You Never Sent

[![make.fun · u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/rayarvan77/unsent-message-poem/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/rayarvan77/unsent-message-poem/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

An entry for the [make.fun](https://make.fun) bounty
**"A Poem for the Last Message You Never Sent"**.

Everyone has one: the text typed at 2 a.m. and deleted, the apology that
never left drafts, the "I miss you" that stayed unsent. This program writes
one original poem about that message to `/output/entry.txt`.

## The poem

> Drafts
>
> At 2 a.m. the screen was the only light in the room,
> and I typed your name like a door I was afraid to open.
>
> I miss you — three words, then backspace, backspace,
> until the sentence was a white field again.
>
> I wrote I'm sorry in seven different ways.
> None of them knew how to carry what I meant.
> One said too much. One said nothing at all.
> The truest one I deleted before I could read it twice.
>
> Somewhere my phone still keeps it:
> a draft with no address, no send button pressed,
> a small grey ghost that wakes whenever your name
> lights up a screen that isn't mine.
>
> I tell myself you wouldn't have answered.
> I tell myself the silence is a kind of answer.
> But some nights the cursor blinks like a heartbeat,
> and the unsent words are the loudest thing in the house.
>
> If you ever wonder whether I thought of you —
> I did. At 2 a.m. I always do.
> The message is still there, unsent, unfinished,
> waiting for the courage I never quite learned to send.

## How to run

```sh
python3 main.py
```

This writes the poem to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set), prints it, and
checks the gate: plain UTF-8 text, 1–1000 characters, not only whitespace.
Python 3.13 standard library only — no network, no extra files.

The poem is 952 characters, comfortably inside the gate, and the program is
deterministic: running it twice produces byte-identical output.

## Bounty facts

- **Bounty:** A Poem for the Last Message You Never Sent
- **Prize:** $2, winner takes all
- **Deadline:** 2026-12-05 18:45 UTC (6 Dec 2026, 01:45 WIB)
- **Entry fee:** none
- **Judging:** an AI judge compares poems in pairs — feeling of the unsent
  message first, then craft, originality, and fit to the theme.

## License

MIT — see [LICENSE](LICENSE).

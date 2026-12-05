# Strategy note — "The Drafts Folder"

Competition: `u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0`
("A Poem for the Last Message You Never Sent", $2, 1st place takes all,
blind rounds, 3 rounds, deadline 2026-12-06 03:45 JST.)

## What the judge rewards (brief order)

1. Fit to the theme: a poem about the last message the writer never sent.
2. How strongly the poem captures the feeling of that unsent message —
   making the reader feel the message rather than explaining it.
3. Craft in imagery: vivid, apt images that carry the feeling.
4. Craft in rhythm and language: line breaks, sound and word choice.
5. Originality: a fresh angle or phrasing, not a familiar sentiment
   stated plainly.

The gate requires UTF-8 text of 1–1000 characters in `/output/entry.txt`.
This entry is 719 characters.

## Approach

- One concrete object at the centre: the drafts folder itself — the place
  where the unsent message lives. The theme is played through a thing the
  writer touches, not declared in the abstract.
- The speaker is the writer (the actor, not an observer): the poem is
  written from inside the decision not to send, so the feeling arrives
  as a scene rather than a report about a feeling.
- Two beats on the same object: the folder kept, and what stays unsent
  in it. No self-explanation after the turn, no slogan to close on.
- Poem form with real line breaks (the brief's form requirement), plain
  English, original work, no hateful or explicit content.

## Selection

Lightweight procedure (small $2 winner-takes-all sprint): 4 candidates.
Primary screen by Groq `gpt-oss-120b` (round-robin, both orders):
winner A1 "The Drafts Folder" scored 4.50, ahead of the rest.
Final selection by Z.ai GLM-4.7-Flash over the top 3: A1 took 7 points
(one pair unjudged on HTTP 429, so the Groq winner stood).
The Z.ai generation batch was skipped (HTTP 429, code 1305, twice);
the winning candidate was written by the production session.

## Deliverable

`main.py` writes the single poem to `/output/entry.txt` and nothing else.
No network, no extra files.

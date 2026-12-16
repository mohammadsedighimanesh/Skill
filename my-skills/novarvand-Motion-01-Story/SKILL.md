---
name: novarvand-Motion-01-Story
description: "نوآروند، موشن‌گرافیک، مرحلهٔ ۱: ساختن داستان، سناریو و متن گوینده از یک موضوع یا متن. Turns a topic or text into three different storylines, then one timed narrator script with a visual idea per line, ready for storyboard. Triggers: سناریوی موشن، داستان موشن گرافیک، متن گوینده، نریشن موشن، سناریو برای ویدیوی توضیحی؛ motion graphics story, narration script, explainer script. Not for film screenplays (film-studio) or articles."
---

# Novarvand - Motion - 01 - Story

Input: a topic, a text, a file or a link. Output: `motion/01_story.md`. The script is written for the ear and for pictures that move.

## Show first (Persian, one line)
«نوآروند، موشن، مرحلهٔ ۱ از ۴: داستان | بعدی: `novarvand-Motion-02-Storyboard`»

## Step 1 - The one sentence
Write what the viewer should remember afterwards in one sentence. If two sentences are needed, the video is two videos: say so. List the facts to use, each with its source (owner's text or link). Unsourced numbers are left out or marked «نیاز به تأیید».

## Step 2 - Three storylines
Offer three that are really different films, not one film with three titles. For each: opening image, the turn, the closing image, and why it suits this audience (3-4 lines). Useful shapes:

| Shape | Good for |
|---|---|
| A question, wrong answer, right answer | science, common mistakes |
| One object followed through a journey | processes, systems, supply, data |
| Before, the cost of it, after | products, services |
| Scale: from tiny to huge or back | numbers, comparisons |
| A small character with one problem | children, training, culture |
| Two things side by side that part ways | decisions, A versus B |

More shapes, each with its rules, are in `animate-canvas` `grammar/FORMATS.md` (machine, chronology joined by morphs, catalogue, mission, fixed-hero journey, process loop, variation reel). Pick one there when a shape above does not fit.

Opening hooks that work in the first 3 seconds (pick one, make it the first picture):
- **hidden cost**: the price everyone sees next to the real cost;
- **parting lines**: two things start together, then split far apart;
- **struck-out belief**: the common belief appears, one word is struck out and the true one is stamped above it;
- **scale shock**: a familiar small thing, then the camera travels along something far bigger;
- **the narrow point**: start wide (a map, a system), then zoom into the one place where most of it passes.

Recommend one with the reason. The owner chooses (autopilot: choose, and write why).

## Step 3 - Script with time
Word budget = length × pace. Persian narration: about 100 words a minute with the local voice, 120-135 with a brisk human or ElevenLabs voice. Keep 10% of the time empty for pictures to breathe.

- First line inside 3 seconds, and it is a picture or a question, not a greeting or a channel name.
- One idea a line; a line is at most about 14 words. Short verbs, spoken Persian that still reads correctly.
- Every line has a thing that can be **shown moving**. If only text could be shown, rewrite the line.
- Something new must happen on screen every 3.5-5 seconds (a new object, a camera change, a reveal); write it in «چه دیده می‌شود».
- The turn lands near 60-70% of the time. The last line closes the opening image; one call to action at most.
- Write numbers, English words and symbols the way they are spoken; keep the written form in the on-screen column. Mark doubtful pronunciation with diacritics.

Table in the file, stable line IDs:

| ID | زمان (s) | متن گوینده | چه دیده می‌شود | متن روی تصویر | حس |
|---|---|---|---|---|---|
| L01 | 0-3 | … | … | … | … |

For Persian wording follow `persian-writing` if installed. Read the script aloud in your head once as the listener: delete what the picture already says.

## Gate
Show the chosen storyline, the table, word count and estimated length. Ask: «متن و داستان تأیید است؟» After yes set `approved.story`. Text changed later keeps its line IDs so only those lines are voiced again.

# YouTube growth rules (Bible in 365 Days) – approved/learned 2026-12-19. Use for EVERY video from Day 26.
Supersedes `youtube-title-description-format.md` (the Day 9 layout). Enforced by `tools/ytcheck.py` (must PASS before delivery).

## What the channel data showed (Dec 2026, 292 subs, 60 videos)
- Day 1-25 videos got ~7 views each. Shorts with story-gap hooks got 1,000-2,000; Hindi songs 400-21,000.
- Day 25: 540 impressions but 0.4% click-through (weak thumbnail). Day 24: only 34 impressions in 3 days, 4 of 5 views came from YOUTUBE SEARCH.
- 91% of watch time is on mobile. Viewers arrive via Browse/Suggested (devotional/worship content) and Search.
- Old titles ("Day 25: The Tabernacle – Bezalel, Oholiab & the Glory of t…") were cut off, led with a number nobody searches, and the thumbnails put "DAY 25" first.

## Update 2026-12-29 (from YouTube's own metadata assistant + our data)
- Title A/B test: style **A** = book-first (below). Style **B** = short curiosity hook (<= 28 chars) then the book: `One Spot Banished Him: Leviticus 11–15 Explained | Day 28`. Book + chapters must still be inside the first 45 chars. Set `title_style` in meta (A or B). Run **Day 29 = B**, Day 30 = A, then compare impressions, CTR and search views in Studio (>= 3 days each) and keep the winner. Do not mix styles within a day.
- Thumbnail headline: **2-3 words** (4-5 only if needed), adds tension or teases the payoff, never repeats the title. Set `thumb.layout` and **rotate** between `closeup` (one emotional moment, face or hand), `split` (law vs grace, before/after) and `outlier` (one person apart from a crowd). Never the same layout two days in a row. Keep font, palette and character style constant.
- Description summary (2-3 sentences) must say how the passage points to Jesus.
- Enforced in ytcheck (warnings): headline words, no title repetition, layout rotation, Jesus in the summary; title_style A/B check.

## Title (search-first)
`<Book> <chapters> Explained: <Topic hook> | Day N`   e.g. `Leviticus 1–7 Explained: The Offerings and a Way Back to God | Day 26`
- Book + chapter range within the first 40 characters. Do NOT start with "Day N:". Day number goes last.
- Total <= 80 characters (the first ~60 show on phones). Plain words people type: "explained", "summary", the story name.
## Description
1. Line 1 = SEO line: `<Book> <chapters> summary: <the question people search>` + 1-2 emoji. Line 2 = hook question and what happens (still above the fold).
2. Scripture, key verse (KJV, curly quotes), 3 takeaways, comment question, prayer.
3. **Chapters** (timestamps from the real line starts, first = 0:00, >= 3, ascending, >= 10 s apart). Chapters help search and retention.
4. Next + Previous day, playlist link, subscribe line, 3-8 hashtags (book, topic, #BibleIn365Days, #Day26).
## Thumbnail (phone-first; 91% mobile)
- ONE big face (emotion) + ONE big object + a 2-line headline of <= 5 words total. Line 1 white, line 2 yellow, black outline.
- "DAY N" is a SMALL badge in the corner (never the headline). Subline = book + chapters.
- Headline cap height >= 9% of image height (checked by tools/thumb.py). Text must never run off the image (auto-fit).
- Headline = a reason to click ("A WAY BACK TO GOD", "GOD MOVED IN"), not the topic label ("THE OFFERINGS").
- Landscape 1280x720 and vertical 1080x1920. Look at the result at phone size before upload.
## Script / story
- First line = a question or story gap about the day's story (<= 35 words, first sentence <= 22). Checked by ytcheck.
- Name the story with search words early (e.g. "the golden calf", "the offerings") and say the chapters.
- Every day also needs `shorts` in meta: >= 2 Short hooks (<= 70 chars, with ? ! or …) taken from strong lines.
## Shorts (the discovery engine)
- Cut 2 Shorts per Day video (25-60 s, vertical) with a story-gap title. Best patterns on this channel: "<Person> RAN FROM GOD… THEN THIS HAPPENED!", "Blind at 6 weeks old… she wrote 8,000 hymns".
- Attach the full Day video as the Short's "Related video"; pin a comment with the Day playlist.
- Shorts views do NOT count toward the 4,000 watch hours; they bring subscribers/discovery. Watch hours come from long videos and songs.
## After publishing
- Studio > Reach: if impressions < 100 after 48 h -> distribution (Shorts, sharing, search keywords); impressions OK but CTR < 3% -> thumbnail/title; CTR OK but average % viewed < 40% -> the video.
- Retitle/replace the thumbnail of videos with CTR < 2% after 500 impressions.
## Workflow
1. Write `days/dayNN/metaNN.json` (see days/day26/meta26.json). 2. `bash tools/publish_day.sh NN` builds thumbnails + youtubeNN.md + shortsNN.md and runs ytcheck. 3. Fix every FAIL. 4. Deliver.


## Step 0 – trend research BEFORE the script (required from Day 27)
Goal: every video should be what people are already searching/watching for these chapters, told in a way the top results are not.
1. `python3 tools/research_day.py init NN "<Book chapters>" "<topic words>"` – creates `days/dayNN/researchNN.json` and lists the searches.
2. Run them with WebSearch (free). vidIQ youtube_search/outliers only with the user's yes (credits). Look at YouTube results for: what ranks, view counts vs age (outliers = demand), length, title wording, thumbnail style, comments/questions.
3. Fill the file: >=5 top videos with why_it_works, >=3 search phrases, >=2 questions people ask, >=1 gap competitors miss, the chosen angle, title hook, script hook, >=3 chapter events that MUST be covered, >=3 source URLs, date checked.
4. Rules for using it: copy the *demand* (phrases, questions, angle type), never a competitor's script, title or thumbnail. Stay faithful to the chapters; trends choose the angle and hook, not the facts. If a trend conflicts with scripture or the channel's tone, skip it.
5. Then write the script (line 1 = the researched hook as a question), the title (must contain a researched search phrase) and Shorts.
6. `ytcheck` fails the day if the research is missing or incomplete (warn only for legacy days <= 26).
Note: trends are a snapshot; re-check if the video is delayed more than ~2 weeks.

## Update 2026-12-31 (Day 29 review - remember from Day 30 on)
1. **The thumbnail must show the video's most curious visual** (the goat for Day 29, not just a character). A character plus vague text is not enough. Keep the prop small enough not to overlap the text or the subline, and look at the PNG before delivering.
2. **Headline: tension over word count.** 2-3 words is the target; a 4-word headline is fine when it is clearer and more curious (e.g. "SINS ON A GOAT?"). Accept the ytcheck word-count warning in that case.
3. **The description must not repeat itself.** The hook sentence and the summary may not say the same fact twice (e.g. "once a year" in both). Reread the finished youtubeNN.md for repeats.
4. **Each day, before delivering, give the user a short "will it work" review** (thumbnail, title, description, and how it fits YouTube, Shorts, Instagram, Facebook and TikTok). No promises of going viral.
5. **Thumbnail look (from Day 29):** use `thumb.pop:1` (saturation, contrast, vignette, glow at `thumb.glow`), a rich background (`bg:'temple'` looks far better than plain desert), and a separate vertical layout (`v_char_x`, `v_char_s`, `v_char_y`, `v_props`, `v_text_y`) so both characters and the key prop stay in the crop and above the text. Always look at BOTH PNGs.

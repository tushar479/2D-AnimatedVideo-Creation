# YouTube growth rules (Bible in 365 Days) – approved/learned 2026-12-19. Use for EVERY video from Day 26.
Supersedes `youtube-title-description-format.md` (the Day 9 layout). Enforced by `tools/ytcheck.py` (must PASS before delivery).

## What the channel data showed (Dec 2026, 292 subs, 60 videos)
- Day 1-25 videos got ~7 views each. Shorts with story-gap hooks got 1,000-2,000; Hindi songs 400-21,000.
- Day 25: 540 impressions but 0.4% click-through (weak thumbnail). Day 24: only 34 impressions in 3 days, 4 of 5 views came from YOUTUBE SEARCH.
- 91% of watch time is on mobile. Viewers arrive via Browse/Suggested (devotional/worship content) and Search.
- Old titles ("Day 25: The Tabernacle – Bezalel, Oholiab & the Glory of t…") were cut off, led with a number nobody searches, and the thumbnails put "DAY 25" first.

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

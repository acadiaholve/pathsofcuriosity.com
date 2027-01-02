# Guest pages, Path Finders, series pages and Guest Bookshelf

Generated pages: `guests/`, `path-finder/`, `series/`, `topics/`, `episodes.html`, `bookshelf.html`, `year-1.html`, `about.html`, `teach-this.html`, `feedback.html`, `transcripts.html`, `transcripts/`, and the part of `index.html` between the `home-season` markers.

To add or change a guest:
1. Edit the guest's entry in `guests_q1.py` to `guests_q4.py` (quotes must be word for word from the transcript). Path labels are Spark, Fork, Turn and Leap: never "Detour" or "wrong turn", because every step is part of the guest's own path.
2. `python3 tools/guest-pages/build_site.py .` (needs `pip install qrcode`)
3. `node tools/guest-pages/render_pdfs.js .` (needs Playwright) to make the 4x6 color and low-ink PDFs; it reports any card text that overflows.

`patch_home.py` was a one-time change to `index.html` and should not be run again.
For a new series, add it to `SERIES` in `site_data.py` and its episodes to `episodes.json`.

Release day: add the episode's links in `episodes.json` (2026) or `NEXT` in `site_data.py` (2027) and run step 2. Until a platform has a link, its button reads "YouTube · Jan 5" (if the episode has a `release` date) or "YouTube · Coming soon", the same on every page.
Then run `python3 tools/guest-pages/fetch_audio.py` and build again: it saves the episode's audio address and length from the podcast feed to `audio.json`, which gives the guest's page its play button. Run it again if the audio or title changes on Buzzsprout.
2027 guest pages: the entry is in `guests_y2q1.py` and the trail in `paths.py`. On release day also add the minutes to `MINUTES` in `teach_this.py`, as `("y2q1", 1)`. Transcripts, clips, lessons and the bookshelf still cover Year 1 only. Each new guest also needs their jobs in `ALSO` (`careers.py`) and their tags in `GUESTS` (`career_quiz.py`); the guest shows up in the career library, the career quiz and the site search by itself once the episode has a link.
Edit the About text in `about_body.html` and the feedback form in `feedback_form.html`. Host photos are `img/acadia-holve.webp` and `img/alora-holve.webp`.

Teach This page: text, minutes and subject lists are in `teach_this.py`. After Path Finders change, run `node tools/teach/render_class_sets.js .` to remake the printable class sets in `teach/`. The Listening Sheet comes from `python3 tools/teach/build_listening_sheet.py .` and the Student Reflection Page from `python3 tools/teach/build_reflection_page.py .`.

Clip guide: clips are in `clips.json` (start and stop in seconds of the YouTube video; a clip without a start stays off the page) and `clip_guide.py` builds the page. Then run `node tools/teach/render_clip_guide.js .` for the printable in `teach/`. The class slides use the same clips, so rebuild them too.

Class slides: text is in `tools/teach/slide_data.py`. Run `python3 tools/teach/class_slides.py .` and then `node tools/teach/render_slides.js .` for the PowerPoint, PDF and low-ink files in `teach/`.

Educator guides: the words are in `tools/teach/educator_guides/q1.txt` to `q4.txt`. Run `python3 tools/teach/educator_guides/build.py` (needs python-docx and LibreOffice; add quarter numbers to build only those) to remake the Word file, the PDF and the low-ink PDF in each `Q<N> Resources` folder. The standards page is read from the lessons, so rebuild the guides after changing a lesson's standards. Teach This links to `#page=3` for the group activities: keep them on page 3.

Career Day in a Box: words, clip times and jobs are in `tools/teach/career_day/content.py`. `DAYS` holds the two ready-made days, and `SIGNS` has one entry for each guest who can be swapped in: a new guest needs an entry there, or the build stops. Run `python3 tools/teach/career_day/build.py .` to remake every file and the ZIP in `teach/career-day/`. It reports pages that are too full. Run it again when a guest title, a transcript, a video or the job list changes. Its page, `career-day.html`, uses the same words (`career_day_page.py`), so run `build_site.py` after any change.

Activity kits: text is in `tools/teach/activity_kits/` (`kit_q1.py` to `kit_q4.py`, plus `extras.py` for twist cards, jobs and family notes). Run `python3 tools/teach/activity_kits/build_kits.py OUTDIR` and `build_slides.py OUTDIR`, then copy the `Q*` files to `teach/`. The kit build prints the spare inches on each page; none may be negative. If a clip changes, change its times there too.

Lessons (one per interview): the words are in `tools/teach/lessons/q1.py` to `q4.py`, one entry per guest. Quotes under `talk` must match the transcript word for word or the build stops. If a clip or quote changes, run `python3 find_times.py CAPTIONS_FOLDER` there first. Then run `python3 tools/teach/lessons/build.py OUTDIR [guest-slug ...]` (needs python-docx, qrcode and Playwright) and copy the files to `teach/lessons/`. `lessons.py` makes `lessons.html` from the same entries, so run `build_site.py` too. Each lesson also has its own page, `lessons/<guest>.html`, made by `lesson_pages.py` from the same entry and clip times. A new lesson needs a line in `LESSON_TOPIC` in `search_text.py` (the words a teacher would type to find it).

Transcripts: the words are in `transcripts/q<N>-<NN>-<slug>.txt` and `transcripts.py` builds the pages. Correct the text file, never the HTML, then run the build. If something said on the recording was wrong, leave the words and add a note to `CORRECTIONS` in `transcripts.py`. Recaps are named `q<N>-07-<topic>-recap.txt`, use `[Recap]` as their only part and `Alora` or `Acadia` as host names; adding the file is enough to get the page, the list entry and the link on the recap's card.

Play button: `player()` in `build_site.py`, `js/player.js` and `css/player.css`. The privacy page says nothing loads from Buzzsprout until someone presses Play, so keep `preload="none"` and never autoplay.

Topic finder: `topic-finder.html` and one page per question in `questions/` come from `topic_finder.py` and `topic_questions.json`. To add a question or a quote, edit the JSON and run the build. Quotes must match the transcript word for word, and the build stops if one does not, so when you correct a transcript, correct the quote too. The search is `js/topic-finder.js` with `js/topic-index.json` (made by the build) and runs in the browser. Keep it that way: the privacy page says searches are never sent or counted.

Guest Bookshelf: `bookshelf.py` builds the page, with `css/bookshelf.css` and `js/bookshelf.js`. When you add a book, podcast or pick to a guest, also add its short title and the guest's reason to `shelf_data.py` (the build stops if one is missing). A book also needs `"art"`, the line drawing on its cover: pick or add one in `bookshelf_art.py`. Reasons in quotation marks must be word for word from the transcript; leave the reason out if the guest gave none. "Start here" picks five guests at random on every visit and shows one thing from each, with the reason in `shelf_data.py`; something without a reason is left out.
Books a guest wrote can have `"pub": ("Publisher", "https://...")`, a smaller link to the publisher's page. Do not add it to books a guest only recommends.

Link previews (the picture shown when a page is shared): text and icons are in `link_previews.py`. After changing a guest's name or role, a series or a card, run `node tools/guest-pages/render_previews.js .` and then the build. The build says so if a picture is out of date.

Search engines: each guest's topic, used in the title of their page and transcript, is in `search_text.py`; add a line there for a new guest. The build lists every page in `link_previews.cards()` in `sitemap.xml` and moves a page's date only when that page changed, so never edit the dates by hand.

"Spot a mistake?" links: point them at `index.html?page=<this page>#mistake`, never at an email address. That opens the contact form with "I spotted a mistake" chosen and the page filled in. The choices in the form are in `KINDS` near the end of `index.html`; if you change what one asks for, change `privacy_body.html` too.

How we make it and Be a guest: text is in `how-we-make-it_body.html` and `be-a-guest_body.html`. The first says where AI tools help, so keep it true when that changes. Update its counts (episodes, lessons, jobs, majors) when they grow.

Families and Counselors pages: text is in `families.py` and `counselors.py`. What to know before a full episode (heavier subjects, strong opinions) is in `listening_notes.py` and shows on the guest's page and the Families page. Episode minutes on every page come from `MINUTES` in `teach_this.py`.

Career library: `careers.py` holds every job (`careers.html`, `careers/`) and the "Jobs from this conversation" block on guest pages. Quotes must be word for word from the transcripts; the build stops if one isn't. Pay, schooling and outlook are in `career_facts.json`: run `python3 tools/guest-pages/fetch_career_facts.py` once a year, or after adding a job, then the build. A new guest needs a line in `OWN` in `careers.py`. The library is grouped by series: `SHOWN` puts each job in one series with a line naming the guest it came from, and the build stops if a job is missing there. Only add a job a guest has done or really talked about. `LEFT_OUT` lists jobs taken out; their old addresses lead to the library.

"Not sure where to start?" on the home page and Start here shows a different guest at random on each visit. The one-line reasons are `HOOKS` in `guest_pick.py`; a new guest gets theirs as `"hook"` in their own entry. "Pick a first episode" on the Families page does the same, with one guest from each series; its headings are `INTO`. "Try this first" on Teach This, "Pick a clip" on Counselors and "Start here" on the Guest Bookshelf change too. Never suggest one fixed guest (Acadia, Jan 1, 2027). A new guest joins all of these by themselves once their episode has links; what to put in their entry is at the top of `guest_pick.py`, and the build ends with a TO DO list of anyone missing something. The browser picks, and nothing is saved, sent or counted.

Career quiz: `career_quiz.py` holds the seven questions, the points behind each answer and the tags for every guest and job (`career-quiz.html`, `js/career-quiz.js`, `css/career-quiz.css`). A new guest needs a line in `GUESTS` and a new job a line in `JOBS`; the build says so if one is missing. After a change, build, then run `node tools/guest-pages/check_quiz.js .`, which tries every set of answers. Answers stay on the page: the privacy page says they are never sent, saved or counted.

Job games: every job page has a small game. Words are in `job_games.py` (the format is explained at the top), the play is in `js/job-games.js`, looks in `css/job-games.css`. A new job needs a line in GAMES or the build stops. Every job game and every major's game also needs a line in `game_notes.txt`: how to play (shown above the game) and what it has to do with the work (shown below it); the build stops without one. A game has to teach something people in that job really do, and its goal has to be clear before the first tap. Games never send, save or count anything, and none has a time limit.

What AI is changing: three guesses on every job page, from `job_ai.txt` (the format is explained at the top). Each needs a source someone opened and read. A new job needs its three lines or the build stops. The play is in `js/careers.js`, the looks at the end of `css/job-games.css`. Picks are never sent, saved or counted; on paper the answers are printed. The monthly check rereads the sources.

Search: the box on `topic-finder.html` (also on the home page and behind the magnifier in the menu) finds jobs, majors, episodes and pages from `site_search.py`, then what guests said. Words people type for a job are `TAGS` in `careers.py`, for a major `majors/search.txt`, for a page `PAGES` in `site_search.py`, and pairs like climate and environmental are `ALSO` in `js/topic-finder.js`. A new page needs a line in `PAGES`.

Games page: `games.html` is built by `games.py`. It deals the job games from `job_games.py` one at a time, so a new job game shows up there by itself. Teach the feed’s posts are in `games.py`. Where did their path lead? takes its turns from `paths.py`; a new guest needs an answer and three wrong guesses in `path_game.py`, and is left out until then. Both are played by `js/games.js`.

Links to the majors guide on job, guest, question and quiz result pages come from `connect.py`, which turns the guide's own job and episode links around. Add a missing match in `EXTRA`, or set the whole list in `ONLY` when the automatic one would mislead. A new major or job needs nothing else.

Majors guide: what students see is short. The words are in `majors/short/*.txt` (the format is explained at the top of `majors_text.py`), except nursing, computer science and music in `majors/first.json`. The one line on what you study is in `majors/what.txt`. Hands-on games come from the `play|` lines (the `pick|` question above each one is still used on paper). The search box, `majors/compare.html` and `majors/challenge.html` are `js/majors-tools.js`; all three read `majors/words.json`, which the build makes. Add other names people might type, such as "pre-med", to `majors/search.txt`. Nothing typed or picked may be sent, saved or counted: the privacy page promises it. Groups and "What do you like?" letters are in `majors/table.txt`, drawings in `majors_art.py`, games in `js/majors.js` and `js/majors-lab.js` (looks in `css/majors-lab.css`). A game should make the student work something out that people in the field really do. No emojis. The facts, sources and pay behind them are in `majors/04` to `12-*.md`; the counselor page and "How we made this guide" are `02` and `03`. Change both when a fact changes: the build stops if a number or a guest quote doesn't match. Episodes for each major are in `HEAR` and `SOON` in `majors_text.py`; a 2027 episode turns from "Coming" into a link by itself once its links are in `site_data.py` and its guest page is built (build twice that day). After a change, build, run `node tools/handouts/render_majors.js .` for the low-ink PDFs in `teach/majors/` (it says so if a major no longer fits on one page), then repair their tags (next paragraph). Update pay and outlook once a year.

Where guests started: `started.py` has one entry per guest (what they studied first, what turned them, their work now) and the career, major and plan pages where it fits. It fills "Where our guests started" on career pages, "Guests who studied this" on majors and "Hear how they got there" on plans. **Add every new guest there**; the build names anyone missing. An entry shows once the guest’s page exists.

Pre-med, pre-law and other plans: the words, sources and search names for these 15 pages are in `plans.py` (format at the top). `majors.py` builds them, the tiles on `majors.html` and a printable page each. A major in a plan's `fit` list gets a link back. `ALSO` answers searches that aren't a major, like "trade school". Refresh the pay each year, and remake the majors PDFs after a change.

A guest quote on any page: `said()` in `guest_quotes.py` checks it word for word and links to the episode. Use a different guest on each page.

Pages for one kind of visitor (`email-someone.html` and its neighbors): words, search words and printouts are in `visitor_pages.py`, looks in `css/visitors.css`. Run `python3 tools/guest-pages/visitor_pages.py .` for the PDFs in `teach/visitors/`. Nothing typed on them may be sent, saved or counted: the privacy page promises it. Bigger pages have their own file:

- `student_year.py`: What to try this year and My plan. Each new guest goes in one grade in `YEARS`; the build names anyone missing.
- `money_pages.py` (more ways in, paying) and `ai_pages.py` (AI words, AI for schoolwork): figures and studies go out of date, so the monthly check reads them against their sources.
- `teacher_tools.py`: Find something to use and the substitute plan. Anything new for teachers or counselors needs a line in `THINGS`.
- `compare_jobs.py`: two jobs side by side, all from the career library. `job_similar.txt`: three jobs with something in common, for each job.
- `job_ai.txt`: three guesses per job about what AI is changing, each with its source and year. Move `AI_CHECKED` in `careers.py` after checking them.

PDFs, every time: after making or remaking any PDF, run `python3 tools/a11y/fix_pdf_tags.py` (needs pikepdf and pymupdf). It repairs the hidden tags screen readers use and changes nothing on the printed page. If it says "check by eye", compare that table's rows with the page.

One series at a time: the clip guide, lessons and All episodes pages fold each `data-fold` block (`js/pages.js`). A link to anything inside a folded series opens it, the browser's own search still finds the words, and printing shows everything. The first series with something to play starts open.

Career maps: made by hand, except "Jobs you can start without a four-year degree", which `map_jobs.py` writes from `career_facts.json` between two markers.

Career map printouts: `QN_Career_Landscape_Map_low-ink.pdf` is the map page printed the same way as the quizzes below. It should stay three pages, with the fifth group starting page 3. Then run `tools/a11y/fix_pdf_tags.py`.

Quiz printouts: `QN_Whats_Your_Spark_Quiz_low-ink.pdf` is the quiz page printed from Playwright (`page.pdf` with print media, Letter, `preferCSSPageSize`, `printBackground`, `tagged`). Print it again whenever a quiz page changes; it should stay four pages with the score box on page 3.

## Light view

Every page opens in the light view (Acadia, Dec 30, 2026): its `<html>` tag has `data-view="light"`. The button at the top switches to the dark view, the rules above each marked block. `light_view.py` works out a light color for every dark one and writes it in a marked block at the end of each file in `css/` (and inside `index.html`, `404.html`, the quizzes and the career maps). `build_site.py` runs it, so a new style sheet gets a light version by itself. Never edit the marked blocks. The palette is at the top of `light_view.py`: a cream page, near-white cards, navy text and buttons, blue links and four pale tints. Don't add bright colors. `js/light-view.js` carries the choice in the page address (`?view=dark`), because the privacy page promises that nothing is saved. A script that opens another page should use `viewLink('page.html')`. Check both views after any color change.

## Menu, home row and icons

The menu has one link per kind of visitor (`header()` in `build_site.py`, and `index.html` has its own copy). The Explore menu beside them holds pages people might not find: its groups and links are `GROUPS` in `explore.py`, and `build_site.py` puts the same menu on every page, including the home page, quizzes, career maps and `404.html`. Keep it to five links in each group. Its looks are in `css/explore.css` (both views). Everything else goes in the footer. The "I’m a" row under the top of the home page is the `who` block in `index.html`. The line icons on the majors pages are in `majors/icons.json` (Lucide, `majors/icons-license.txt`); `majors_art.py` holds the older cartoon drawings, not used now.

Counting: `js/pages.js` counts each page opened (the name is `data-page` on `<body>`), each link with `data-track="Name|view"` or `"Name|download"`, and each `data-ep` listen link. Our own PDF, Word, PowerPoint and ZIP files and the show's own profiles are counted even without a label, under the file's name. The home page has its own copy of the same code in `index.html`: change both. Channel names for `?src=` links must be in the `ok` list in both, or the arrival is not counted. Never count searches, quiz answers, game moves or anything typed: the privacy page promises it. When testing in a browser, block script.google.com, or the test is counted.

Guest quotes link to their moment of the video: every quote made by `guest_quotes.py`, `careers.py` and the majors guide, plus the two big quotes on guest pages, gets "Watch this moment" from `quote_times.py`. For a new guest or a replaced recording, run `python3 tools/guest-pages/quote_times.py CAPTIONS_FOLDER`. Until then the link opens where the answer starts. Quotes on plan pages (pre-med and so on) are in SAY in `majors.py`. Fuller Path Finder lines for the guest pages are in WEB in `paths.py`; the printed card keeps the short ones.

Paths besides college and paying for it: `other-ways.html` and `paying.html` come from `money_pages.py`. Every figure there goes out of date, so the monthly check opens each source and moves CHECKED. Then remake the two PDFs (`visitor_pages.py`, then `tools/a11y/fix_pdf_tags.py`).

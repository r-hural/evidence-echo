# Changelog

## 0.18.3

- **Fix:** the Windows MCP launcher (`scripts/ev_mcp.cmd`) is now stored with Windows line
  endings and never converted by git, so the plugin passes the plugin directory's line-ending
  check.

## 0.18.2

- **Fix:** on Windows, a scheduled run could stop without a trace right after a plugin update,
  because the engine could not write its first message. Scheduled runs now always start, write
  their output to a log in the scheduling folder, and a run that fails shows up in the session
  start reminder.
- The plugin description and README now mention asking the evidence, searching for studies and
  scheduled reports.

## 0.18.1

- **Fix:** on Windows with Python 3.11, the scheduler could fail to record where `claude` is
  installed when the project folder held a file named `claude.cmd`. The plugin now looks only in
  the folders on your PATH (never the project folder) and finds it on every Python version.

## 0.18.0

- **Scheduled reports:** `/evidence-echo:schedule` gives each topic a fetch schedule (hourly,
  every 6h, daily, weekly) and a report schedule (after every fetch, daily, weekly, biweekly,
  monthly). One OS task (Windows Task Scheduler, launchd or a systemd user timer; no admin
  rights) wakes at the schedules' times; a computer that was off catches up with one run, not
  one per missed time. Fetch runs need no AI. Report runs work in the background without
  asking questions, limited to an hour, under a strict tool policy: they can run only the
  plugin's own engine (and cannot change settings, channels or sources), write only to their own
  run folder and fetch only the pages the engine lists (SECURITY.md has the details). A session start shows one line when a report is
  overdue, the last run failed or the scheduler seems stopped.
- **Report messages by Telegram or email:** a scheduled report ends with a short summary (new
  studies, best grade, the top five, decisions waiting for you, source errors) and a phone copy
  of the HTML report attached. A report day always sends a message, "nothing new" too (you can
  turn that off), so a missing message means something broke. The bot token and mail password
  stay in the plugin settings.
- **Usage limits for scheduled runs:** a run detects its login. With an API key it stops at a
  spend limit (default $6); on a Claude subscription a guard stops a run that looks stuck in a
  loop. Both limits are adjustable with `ev schedule config`.
- **Review duplicates any time:** ask Claude to "review Evidence Echo duplicates" to decide the
  possible duplicates waiting for you without running a report. A merge still needs your
  confirmation.
- **Source errors:** failing sources are grouped by reason in the report summary, sources
  that need a missing key are skipped, and `ev preflight` lists known problems before a run.
- **Fix:** the "Ask the evidence" connection starts through a small launcher that finds
  Python 3.11+ by full path and never runs an interpreter from your project folder.

## 0.17.0

- **Grading rules per topic:** each topic now grades by rules that fit its field: its own tier
  definitions, field-specific red flags and caps (for example, an animal study never above C).
  The judge also notes the study type, whether it was peer reviewed and what the text is based
  on. Every page and file shows each grade's labels and why a grade was capped, and a topic can
  carry a disclaimer (health, money, law, safety). The templates ship with their own rules; for
  a new topic, setup drafts a set for you to review. When rules change, studies are graded
  again over the next runs (a set number per run).
- **Findings:** each study now lists one to four checked findings, each with its exact quote.
  Older studies get theirs over the next runs.
- **Grouping modes:** besides grouping studies by question, a topic can list each study's
  findings by subtopic (`quotes`), or file each finding under a question of its own
  (`findings`), so one study can answer several questions. Setup suggests a mode per template;
  `ev topic set <id> grouping_mode <mode>` switches it.
- **Ask the evidence:** a read-only connection lets Claude answer questions from your graded
  studies in any session, naming each study's grade and labels and linking it, with a note on
  how much evidence there is. `ev find` does the same on the command line.
- **Search for studies:** `/evidence-echo:search "<question>"` looks on the web for studies on
  one question, grades them in a scratch copy and writes an answer page. You keep all, some or
  none of them; kept studies join the topic marked "Found by search". The answer names each
  study's data year and warns when the data is three or more years old. The topic page lists
  past searches, and a kept study links to its answer page.
- **Fewer false duplicates:** two studies that only share some numbers or similar wording get a
  second look before you are asked; pairs found to be different studies are no longer offered
  for merging, and your own "different studies" answer is remembered.
- **Old data in reports:** a report's write-up says when a study's data is three or more years
  old.
- **Upgrade note:** the first run after the update re-grades your studies and adds findings
  over several runs; back up your data folder first if you want to keep the old grades. Older
  versions of the plugin cannot read the upgraded database.

## 0.16.6

- **Security policy in the plugin folder:** the installed plugin now carries a short
  `SECURITY.md`: how to report a vulnerability privately, and a link to the full policy.
- **No false alarms in secret scanners:** an internal constant and the placeholder keys in the
  tests were renamed, so automated secret scans of the repository no longer flag them. Nothing
  changes in how the plugin works.

## 0.16.5

- **Keys per session:** each Claude Code session now uses only the keys in its own plugin
  settings. A key saved in one project's settings no longer disappears for other sessions, a
  key you clear or replace in the settings stops being used at the next session start, and
  sessions starting at the same time no longer overwrite each other's keys. Keys of sessions
  unused for 30 days are removed.
- **Embeddings on free Voyage AI accounts:** requests are smaller and wait when the rate limit
  is reached, so accounts without a payment method (very low limits) work, only slowly at
  first. Finished requests are kept, so an interrupted run resumes where it stopped.
- **Quote check reads numbers in words:** "four in five", "one in three", "half", "a third",
  "twenty percent" or "4.2 percent" in a quote now confirm 80%, 33.3%, 50%, 33.3%, 20% or 4.2%,
  so such studies are no longer marked disputed for a missing number. "The first half of 2024"
  does not count as 50%.
- **Number checks:** the headline number takes the occurrence whose direction matches ("fell
  12%" vs "rose 12%"), also when a decimal number stands between them; "Mrd", "Mio" and "Tsd"
  read as billions, millions and thousands; "v1,2 %" keeps its number; ranges like "10–15 %"
  read both ends; "3 b2b companies" is no longer three billion, and "2.3 s" keeps its seconds.
- **Fetch:** publication dates with different time zones are compared as dates, so a source's
  most recent items are found correctly.
- **Privacy policy:** a short `PRIVACY.md` says what is stored, what is sent where and how to
  delete it; both READMEs link to it.

## 0.16.4

- **API keys only from the plugin settings:** the Anthropic, Voyage AI and Apify keys are read
  only from the plugin settings. Keys in your shell's environment (`EV_ECHO_…` or the plain
  variable names) are no longer used, so a key exported for other tools can no longer switch
  grading to paid API runs. If you set a key that way, enter it in the plugin settings instead.
- **Clearer privacy notes:** the plugin README opens with what the plugin does and lists every
  service it contacts, now including Apify for LinkedIn sources and PyPI for the one-time
  setup of its Python packages; SECURITY.md likewise.
- **README:** a "Sample reports" section with the screenshots, each opening its live sample
  page.
- **Icon:** re-encoded at 512 px (smaller file, same picture).

## 0.16.3

- **Pages:** every HTML page's footer has a GitHub icon that links to the project; it stays
  visible in print.
- **README:** a link to the public demo (real reports from the four templates) and two
  screenshots, a topic page and a report.
- **Plugin listing:** the description now says what each study gets, a level of evidence, and
  the plugin keywords match it.

## 0.16.2

- **Similar studies found by meaning:** with a Voyage AI key, study matching also proposes
  studies whose study card reads alike as candidates, so the same study reported under
  different words is caught. Only study cards (the judge's short summary of each item and its title, never
  article text) are sent. `ev studies similarity` shows, read-only, what this would find;
  possible duplicates in `studies duplicates` can carry their similarity. Without a key,
  matching uses the rules alone, as before.
- **Level questions explain large spreads:** when the studies of a "how much / how often"
  question report values far apart (one at least three times the other), the explanation step
  now says why, as it already did for questions where studies disagree on the direction.
  Explanations show each study's value.
- **Primary-source check:** a study's numbers are compared only with the numbers its own
  findings state, so an article that also cites other research no longer looks like it left
  numbers out of the original.
- **Article titles from index pages:** a link card's heading is used as the title, and a
  byline date stuck to the end of the link text is dropped.
- **Markdown reports:** `&` and quotes appear as written instead of HTML entities.
- **Pages:** study cards group their facts (trust, what was tested, where it fits, sources and
  dates); the ratings chart's key folds under "How to read this table" and each chart row
  opens its write-up; the Sources page is one full-width table with Site and Feed links, and a
  source with studies opens the topic page filtered to it; overview rows open the study's card
  in the report that first showed it; topic and overview headers show totals.

## 0.16.1

- **Setup shows settings as a table:** each setting with its current value and what it does,
  instead of raw configuration output.
- **First report window:** every topic added during setup, demo topics included, asks how far
  back the first report should look: 7 days (the default, fastest first report), 21, 90 or 365.
- **Report formats:** setup asks which formats to write, HTML (the default), Markdown and
  Obsidian, in one multiple-choice question. The new `md_reports` setting (`off`) keeps Markdown
  files out of the reports folder while HTML is on.

## 0.16.0

- **Sources page:** every topic gets a Sources page next to its topic page. Each source shows
  how many studies it produced against how many entries were fetched, for all reports and for
  the last one, when it was last fetched, and its site and feed links. Failing or blocked
  sources are marked; a source that fetches fine but delivers nothing gets a quiet note.
  Removed sources stay listed at the bottom while they still have entries.
- **Source filter:** the topic page can be filtered by source; a source's name on the Sources
  page opens the topic page filtered to it.
- **Site links:** a source can carry a `site_url` (the page a person opens) next to the address
  that is fetched. `sources add` fills it when a feed is found from a blog page;
  `sources set --site-url` changes it. The templates include it.
- **Fewer downloads:** fetched pages and feeds are kept for `fetch_cache_minutes` (default 60,
  `0` = off), so a source used by several topics, or a page needed twice, is downloaded once.
  `ev fetch --fresh` skips the saved copies. LinkedIn profiles are cached one by one, so only
  uncached profiles are requested.
- **Overview:** each topic lists its `overview_studies` most recently reported studies (default
  10): the last report's new studies first, then earlier ones under "Earlier". `0` shows only the
  last report. A study counts for the report that first included it.
- **Plugin icon.**

## 0.15.1

- **Setup:** the first setup suggests the demo topics (SEO, AI coding tools, conversion
  optimization, exercise science) in one multi-select question and adds only the ones you pick;
  a second question adds topics of your own. Nothing is added by default.
- **Topic page:** in "What the evidence says" every question sits on one level. A subtopic's
  title opens and closes its questions (closed at first; a link to the subtopic opens it).
  Questions with several studies are highlighted and open their study list on click; a question
  with one study shows it right under the question. The "Other studies" list is gone.

## 0.15.0 (first public release)

Evidence Echo turns the feeds and sites you follow into evidence-graded digests, one topic at a
time. What this first public version does:

- **Topics:** any number, each with its own sources, database and reports. Templates ship
  for SEO, AI coding tools, conversion optimization (A/B tests) and exercise science; any other topic starts blank, described in your own words. A setup skill walks you
  through the first topic, its sources and the report defaults; no API key needed.
- **Sources:** RSS and Atom feeds (a site's advertised feed is found for you), index pages whose
  new article links become items, single documents analysed once, and optionally public LinkedIn profiles (through Apify, with
  your own token; read the README's "Content, copyright and personal data" first). Each source can be read
  as headlines or in full, fetched as often as it publishes, and checked with `sources doctor`.
- **Grading:** articles without a measured outcome are filtered out. The rest get an evidence
  tier (A controlled, B large-scale, C case study, D anecdote) with quotes checked against the
  text, then a blind second grader challenges every grade; disagreements are shown with both
  grades and the reasons.
- **Studies, not articles:** several articles about one study are grouped together, checked
  against the original study they cite, and filed under a subtopic, a question, the metrics it
  measured and the named subjects it is about.
- **Reports:** a result-first Markdown report and HTML pages per run, a topic page ("What the
  evidence says": per question, the studies newest first and how results changed, with an
  explanation for every disagreement), an overview across topics, an optional report of what
  was rejected and why, and an optional Obsidian export.
- **Backends:** grading inside your Claude Code session by default, or through the Anthropic API
  with a key; optional Voyage AI embeddings.

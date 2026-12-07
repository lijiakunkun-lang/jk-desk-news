# jk-desk-news

This repository publishes `news.txt`, the daily news digest shown on the JK Desk
device (FoloToy AI Passport). The device downloads
`https://raw.githubusercontent.com/lijiakunkun-lang/jk-desk-news/main/news.txt`.

## Daily update

1. Research today's news (Asia/Manila date) with web search. For each section
   pick the 3 most-followed, most important stories of the last 24 hours:
   - 中国: domestic China news (policy, society, major events)
   - 国际经济: world economy, central banks, markets, trade
   - 科技: technology and AI
   - 跨境: cross-border e-commerce and foreign trade (Amazon, TikTok Shop,
     Temu, SHEIN, AliExpress, logistics, tariffs, platform rules)
   - 商业: companies, deals, earnings, consumer business
   Prefer reputable sources; do not invent facts or numbers. No duplicates
   across sections.
2. Write `news.txt` in Simplified Chinese, in the format below. Titles at most
   30 characters, summaries one sentence of at most 60 characters, in your own
   words (no copied sentences). Use common characters only (the device font is
   ASCII plus GB2312), so avoid emoji and rare characters.
3. Run `python3 check_news.py news.txt --date YYYY-MM-DD` and fix every
   reported problem until it passes.
4. Commit to `main` with the message `news: YYYY-MM-DD` and push.

## Format

```
JKNEWS 1
DATE YYYY-MM-DD
TIME HH:MM
@ 中国
T <title>
S <summary>
(3 T/S pairs per section, sections in the order 中国, 国际经济, 科技, 跨境, 商业)
```

# The Daily Atlas — source verification

Edition: **Monday 7 December 2026**. Seven stories, verified by fetching the
article pages themselves before writing the renderer. The text is independently
summarised; no photographs, illustrations, logos, or fonts were downloaded.

## Date and timezone qualification

The research clock was **6 December 2026 UTC**. It was already Monday in New
Zealand and Singapore. Every selected article **explicitly displays 7 December
2026 on its source page**. RNZ uses New Zealand daylight time (NZDT, UTC+13);
The Straits Times uses Singapore time (SGT, UTC+8). These local publication
timestamps correspond to 6 December UTC. This is therefore an early Monday
edition using the publishers' stated dates, **not a completed 7 December UTC
news roundup**. No older, differently dated article has been relabelled.

## 1. Israel: Eisenkot says he has formed a government

- **Source:** Reuters, published by RNZ; Maayan Lubell and Steven Scheer.
- **Source-page date:** **7 December 2026, 9:13am NZDT**.
- **Page timestamp:** `2026-12-07T09:13:30+13:00`.
- **URL:** https://www.rnz.co.nz/news/world/3059836/israel-s-eisenkot-announces-new-government-set-to-unseat-benjamin-netanyahu
- **Verified facts:** Gadi Eisenkot informed President Isaac Herzog that he had
  formed a government. A Knesset confidence vote was expected within days and
  would determine whether the coalition unseats Benjamin Netanyahu. The page
  describes the announcement as taking place on Sunday in Israel. It does not
  report that Eisenkot has already taken office.
- **Page illustration:** A ballot approaching a box, with the Knesset behind it;
  the caption explicitly says the confidence vote is pending.

## 2. Singapore: mortgage rates face further upward pressure

- **Source:** The Straits Times.
- **Source-page date:** **Dec 07, 2026, 05:00 AM SGT**; updated at the same time.
- **URL:** https://www.straitstimes.com/business/singapore-mortgage-rates-may-have-further-to-rise-with-fed-widely-expected-to-hike-this-week
- **Verified facts:** The three-month compounded Singapore Overnight Rate
  Average (SORA), a floating mortgage benchmark, had risen to 1.394% on December
  2 from 1.018% in late April. Markets expected the US Federal Reserve to raise
  rates that week. An expected US rate increase is a forecast, not an announced
  decision. The front page reports the current pressure and the expectation.
- **Page illustration:** Homes, Singapore's skyline, and a rising interest-rate
  arrow. The arrow is schematic, not a fabricated numerical chart.

## 3. Australia: Meta removes another 750,000 under-16 accounts

- **Source:** ABC News, republished by RNZ; Ange Lavoipierre.
- **Source-page date:** **7 December 2026, 8:12am NZDT**.
- **Page timestamp:** `2026-12-07T08:12:14+13:00`.
- **URL:** https://www.rnz.co.nz/news/science-and-technology/3058522/meta-removes-750-000-more-under-16s-accounts-in-australia-amid-ongoing-esafety-investigation
- **Verified facts:** Meta said it had removed a further 750,000 Australian
  under-16 accounts since July, taking its total to 1.5 million. The eSafety
  Commissioner was investigating platform compliance with the teen social
  media law. The number is accounts, not a count of individual children.
- **Page illustration:** A smartphone, account silhouettes, and an age lock.

## 4. Global environment: a proposed international soil pact

- **Source:** The Conversation, republished by RNZ; University of Sydney
  researchers Quentin Styc and Alex McBratney.
- **Source-page date:** **7 December 2026, 6:30am NZDT**.
- **Page timestamp:** `2026-12-07T06:30:57+13:00`.
- **URL:** https://www.rnz.co.nz/news/science-and-technology/3056867/the-soil-gives-us-food-clothing-and-clean-air-but-no-international-treaty-protects-it
- **Verified facts:** The researchers describe a proposed Global Convention to
  Secure Soil and a path to a binding framework by 2032. They explain that
  existing international environmental agreements do not provide a dedicated
  soil treaty. This is a proposal discussed in a same-day analysis article,
  not a treaty that has already been agreed.
- **Page illustration:** Growing plants and visible soil layers beside a treaty
  document.

## 5. Pacific: WHO warns against mandatory HIV tests for travel

- **Source:** RNZ Pacific reporters, reporting a World Health Organisation
  statement.
- **Source-page date:** **7 December 2026, 8:41am NZDT**.
- **Page timestamp:** `2026-12-07T08:41:59+13:00`.
- **URL:** https://www.rnz.co.nz/news/pacific/3057993/who-warns-against-mandatory-hiv-testing-for-pacific-travellers
- **Verified facts:** WHO said travel-linked mandatory HIV testing does not
  effectively prevent HIV transmission, and testing should remain voluntary,
  confidential, and connected to care. The statement followed Naoero's
  (formerly Nauru's) introduction of mandatory tests for arrivals from Fiji.
- **Page illustration:** Pacific islands, an aeroplane, and a voluntary-care
  health symbol; no implication that ordinary contact transmits HIV.

## 6. South Africa / New Zealand: Black Ferns' 50th sevens title

- **Source:** RNZ Sport reporters.
- **Source-page date:** **7 December 2026, 7:35am NZDT**.
- **Page timestamp:** `2026-12-07T07:35:57+13:00`.
- **URL:** https://www.rnz.co.nz/news/sport/3057896/black-ferns-sevens-thump-australia-to-claim-50th-tournament-win
- **Verified facts:** New Zealand beat Australia **41–10** in the Cape Town
  final to win their 50th rugby sevens title. They had also won the season's
  opening tournament in Dubai.
- **Page illustration:** A rugby pitch, posts, a ball, and the verified 41–10
  final score.

## 7. Culture / New Zealand: Paul Simon announces farewell dates

- **Source:** RNZ Life reporters.
- **Source-page date:** **7 December 2026**; the page provides a date without
  a time.
- **Page date element:** `<time dateTime="2026-12-07">7 December 2026</time>`.
- **URL:** https://www.rnz.co.nz/life/music/paul-simon-announces-his-last-tour-of-new-zealand
- **Verified facts:** Paul Simon announced his last New Zealand tour, with
  Auckland's Spark Arena on **25 March 2027** and Waipara Winehouse on **27 March
  2027**, followed by Australian dates. These are announced future concerts,
  not performances on the newspaper's publication date.
- **Page illustration:** An acoustic guitar and microphone on a concert stage.

## Research exclusions

BBC's world RSS and The Guardian's dated world archive showed 6 December
reports and were not used. The RNZ lunar-race article displayed 6 December and
was excluded. The SBS reef and koala stories displayed 6 and 5 December and
were excluded. A CNA Bank of Japan story displayed 6 December and was excluded.
SCMP article access did not yield verifiable article-page dates, so none was
used. A same-day RNZ Formula One report and SBS social-ban feature were also
verified but were not selected for the seven-story layout.

## Rendering

All seven illustrations are original PIL geometry. All fonts come from the
system DejaVu family. Article text, source labels, and edition dates are fixed
in `main.py`. The renderer makes no network requests and includes no current
time or variable PNG metadata.

"""Top 10 most valuable companies: how much do the founders still own? (Dec 2026)
Ranking: CompaniesMarketCap snapshot 2 Dec 2026. Stakes: latest official filings."""
import json
def est(vo): return int(len(vo.split()) / 150 * 60000) + 1300

VOICE = {"engine": "gemini", "name": "Charon", "lead_pad": 400, "tail_pad": 700, "no_backup": True,
         "style": "Calm, confident, authoritative documentary narrator. Measured pace, clear diction, like a trusted finance presenter."}
SNAP = "CompaniesMarketCap snapshot, 2 Dec 2026"
L = False
def clip(f, portrait_canvas=False, portrait_clip=False):
    return {"file": f, "fit": "cover" if portrait_clip == portrait_canvas else "pad"}

S = [
 {"type": "broll", "broll": clip("ipo-01-trading-hall.mp4"), "eyebrow": "Top 10 most valuable companies", "headline": "How much do the founders still own?",
  "body": "We checked the official filings.",
  "voiceover": "The world's most valuable companies are worth trillions of dollars. But how much do their founders still own? We checked the official filings. Here's the top ten, and what each founder holds today."},
 {"type": "broll", "broll": clip("own-filings.mp4"), "eyebrow": "How this video was built · 1 of 2", "headline": "The ranking and the founders",
  "body": "Ranking: one snapshot, " + SNAP + ". Places 6–12 change almost daily. Founder: anyone officially named as a founder.",
  "voiceover": "First, how we built this. The ranking is a single snapshot: CompaniesMarketCap, on the second of December, twenty twenty-six. Places six to twelve change almost every day. A founder is anyone officially named as a founder of the company."},
 {"type": "broll", "broll": clip("own-filings.mp4"), "eyebrow": "How this video was built · 2 of 2", "headline": "Stakes from official filings",
  "body": "Latest proxy statements, ownership filings and exchange disclosures. Two numbers where shares carry extra votes. 'Estimate' when there's no recent filing. Research assisted by AI, checked against the filings.",
  "voiceover": "Each stake comes from the company's latest official filing, such as a US proxy statement or a stock-exchange disclosure. Where some shares carry extra votes, we show two numbers: the share of the company, and the share of the votes. If there's no recent filing, we label the figure an estimate. The research was assisted by AI, and checked against the filings."},
 {"type": "broll", "rank": 10, "broll": clip("own-network.mp4"), "eyebrow": "#10 · Meta · Mark Zuckerberg", "headline": "13% of the shares, 61% of the votes",
  "stat": {"value": "~13%", "label": "of Meta's shares · 60.6% of the votes", "count": {"from": 0, "to": 13, "prefix": "~", "suffix": "%"}},
  "receipt": "Meta information statement (DEF 14C), shares as of 1 Oct 2026",
  "voiceover": "Number ten: Meta. Mark Zuckerberg owns about thirteen percent of the shares. But his super-voting class B shares give him about sixty-one percent of the votes. No one can outvote him."},
 {"type": "broll", "rank": 9, "broll": clip("own-ev.mp4"), "eyebrow": "#9 · Tesla · Elon Musk", "headline": "About one fifth of Tesla",
  "stat": {"value": "19.8%", "label": "incl. restricted shares · excludes his 2025 performance award", "count": {"from": 0, "to": 19.8, "decimals": 1, "suffix": "%"}},
  "receipt": "Tesla 2026 proxy statement, as of 30 Sep 2026",
  "voiceover": "Number nine: Tesla. Elon Musk didn't start Tesla, but a two thousand and nine settlement lets him be called a co-founder. He holds about twenty percent, including restricted shares."},
 {"type": "broll", "rank": 8, "broll": clip("ipo-08-pumpjacks.mp4"), "eyebrow": "#8 · Saudi Aramco", "headline": "No founder. The state owns it",
  "stat": {"value": "90%+", "label": "owned by the Saudi state, directly and via its investment fund"},
  "receipt": "Aramco disclosures to the Saudi Exchange (Tadawul), 2026",
  "voiceover": "Number eight: Saudi Aramco. There's no founder holding shares here. The Saudi state, directly and through its investment fund, owns more than ninety percent."},
 {"type": "broll", "rank": 7, "broll": clip("ipo-10-rocket.mp4"), "eyebrow": "#7 · SpaceX · Elon Musk", "headline": "48% of the shares, 82% of the votes",
  "stat": {"value": "48.4%", "label": "of SpaceX's shares · 82.4% of the votes", "count": {"from": 0, "to": 48.4, "decimals": 1, "suffix": "%"}},
  "receipt": "Schedule 13G, as of 30 Jun 2026; IPO prospectus, June 2026",
  "voiceover": "Number seven: SpaceX, public since June. Elon Musk owns about forty-eight percent of the shares, and controls about eighty-two percent of the votes."},
 {"type": "broll", "rank": 6, "broll": clip("ipo-09-wafer.mp4"), "eyebrow": "#6 · TSMC · Morris Chang", "headline": "About half a percent",
  "stat": {"value": "~0.5%", "label": "estimate · last reported 2018 · Taiwan's state fund holds 6.4%"},
  "receipt": "Taiwan Stock Exchange filing (June 2018); TSMC Form 20-F",
  "voiceover": "Number six: TSMC. Founder Morris Chang last reported about half a percent, back in twenty eighteen. The biggest single shareholder is the Taiwanese government's development fund, at about six point four percent."},
 {"type": "broll", "rank": 5, "broll": clip("ipo-07-parcels.mp4"), "eyebrow": "#5 · Amazon · Jeff Bezos", "headline": "Still the largest individual owner",
  "stat": {"value": "8.8%", "label": "Feb 2026 · has sold some shares since", "count": {"from": 0, "to": 8.8, "decimals": 1, "suffix": "%"}},
  "receipt": "Amazon 2026 proxy statement, as of 24 Feb 2026; later Form 4 filings",
  "voiceover": "Number five: Amazon. Jeff Bezos owned eight point eight percent in February, and has sold some shares since. He's still the largest individual shareholder."},
 {"type": "broll", "rank": 4, "broll": clip("ipo-11-data-centre.mp4"), "eyebrow": "#4 · Microsoft · Bill Gates & Paul Allen", "headline": "Under 1%",
  "stat": {"value": "<1%", "label": "estimate · last disclosed 1.34% in 2019"},
  "receipt": "Microsoft 2019 proxy statement; current figure is an estimate",
  "voiceover": "Number four: Microsoft. Bill Gates last disclosed one point three four percent, in twenty nineteen. Today it's estimated at under one percent. Co-founder Paul Allen died in twenty eighteen."},
 {"type": "broll", "rank": 3, "broll": clip("africa-01-earth.mp4"), "eyebrow": "#3 · Alphabet · Larry Page & Sergey Brin", "headline": "About 12% of shares, 53% of votes",
  "stat": {"value": "~6% + 5.8%", "label": "Page (estimate) + Brin · 52.7% of the votes together"},
  "receipt": "Alphabet 2026 proxy & prospectus (6 Apr 2026); Q3 2026 10-Q share count",
  "voiceover": "Number three: Alphabet, the parent of Google. Larry Page owns about six percent, and Sergey Brin about five point eight. Together they control about fifty-three percent of the votes."},
 {"type": "broll", "rank": 2, "broll": clip("own-circuit.mp4"), "eyebrow": "#2 · Nvidia · Jensen Huang", "headline": "Under 4% of a giant",
  "stat": {"value": "3.58%", "label": "Jensen Huang · co-founder Curtis Priem sold out by 2006", "count": {"from": 0, "to": 3.58, "decimals": 2, "suffix": "%"}},
  "receipt": "Nvidia 2026 proxy statement, as of 23 Mar 2026",
  "voiceover": "Number two: Nvidia. Jensen Huang owns about three point six percent. Co-founder Curtis Priem had sold all of his shares by two thousand and six."},
 {"type": "broll", "rank": 1, "broll": clip("own-garage.mp4"), "eyebrow": "#1 · Apple · Jobs, Wozniak & Wayne", "headline": "The founders own almost nothing",
  "stat": {"value": "~0%", "label": "no founder in Apple's ownership table"},
  "receipt": "Apple 2026 proxy statement",
  "voiceover": "And number one, the most valuable company in the world: Apple. Its founders hold essentially nothing today. Steve Jobs died in twenty eleven. Steve Wozniak sold most of his shares in the nineteen eighties. And Ronald Wayne sold his ten percent in nineteen seventy-six, for eight hundred dollars."},
 {"type": "chart", "eyebrow": "Owning vs controlling", "headline": "Share of the company vs share of the votes",
  "chart": {"kind": "bar", "labels": ["SpaceX · Musk", "Meta · Zuckerberg", "Alphabet · Page+Brin", "Tesla · Musk", "Amazon · Bezos", "Nvidia · Huang", "Apple · founders"],
            "values": [48.4, 13, 11.8, 19.8, 8.8, 3.58, 0], "display": ["48% · 82% votes", "13% · 61% votes", "~12% · 53% votes", "20%", "8.8%", "3.6%", "~0%"]},
  "voiceover": "Put them side by side, and a pattern appears. Three founders control their companies with a minority of the shares, thanks to super-voting stock."},
 {"type": "broll", "broll": clip("africa-15-scale.mp4"), "eyebrow": "The lesson", "headline": "Owning is not the same as controlling",
  "body": "Education, not financial advice.",
  "voiceover": "The lesson: owning and controlling are not the same thing. Apple's founders own almost nothing. Jensen Huang leads Nvidia with under four percent. And Zuckerberg, Page and Brin, and Musk keep control with a minority of the shares. Education, not financial advice."},
]
for s in S: s["duration"] = est(s["voiceover"])

SOURCES = """Sources
- Ranking: CompaniesMarketCap snapshot, 2 December 2026 (places 6–12 change daily).
- Meta: information statement (DEF 14C), shares as of 1 Oct 2026 – Zuckerberg 99.8% of Class B, 60.6% of total voting power; ~13% of all shares (calculated).
- Tesla: 2026 proxy statement, as of 30 Sep 2026 – Elon Musk 19.8% (incl. restricted shares; excludes 2025 CEO Performance Award).
- Saudi Aramco: Aramco disclosures to the Saudi Exchange – Saudi state (government + Public Investment Fund) owns more than 90%.
- SpaceX: Schedule 13G (as of 30 Jun 2026) – Musk 48.4%; IPO prospectus (June 2026) – 82.4% of voting power.
- TSMC: Taiwan Stock Exchange filing, June 2018 – Morris Chang ~0.5% (last reported; estimate); TSMC Form 20-F – National Development Fund 6.38%.
- Amazon: 2026 proxy statement, as of 24 Feb 2026 – Jeff Bezos 8.8%; later Form 4 sales.
- Microsoft: 2019 proxy statement – Bill Gates 1.34% (last disclosure); current under 1% is an estimate.
- Alphabet: 2026 proxy and prospectus (6 Apr 2026) – Page and Brin 52.7% of voting power; Brin 5.84% of all shares (Q3 2026 10-Q share count); Page ~6% (estimate).
- Nvidia: 2026 proxy statement, as of 23 Mar 2026 – Jensen Huang 3.58%.
- Apple: 2026 proxy statement – no founder among beneficial owners."""

base = {"template": "template-countdown.html", "brand": {"name": "Mzansi Money Matters", "logo": "logo.jpg"},
        "voice": VOICE, "timing": {"lead_in": 900}, "countdown": {"from": 10}}
long = dict(base, slug="founders-stakes-top10", scenes=S,
 disclaimer="Education, not financial advice. Stakes from official filings; 'estimate' where no recent filing.",
 endcard={"title": "Owning is not <em>controlling</em>", "subtitle": "All sources in the description", "handle": "@MzansiMoneyMatters",
          "voiceover": "All the sources are in the description. Subscribe to Mzansi Money Matters for more.", "duration": 4500},
 thumbnail={"kicker": "Top 10 most valuable companies", "big": "WHO OWNS THEM?", "line": "Founders' stakes <em>today</em>", "frame": 13},
 youtube={"title": "How Much Do Founders Still Own? The 10 Most Valuable Companies (2026)", "privacy": "private", "synthetic_media": True,
  "category_id": "27", "tags": ["most valuable companies 2026", "founder ownership", "how much does Elon Musk own", "Jensen Huang Nvidia stake", "Zuckerberg voting power", "Jeff Bezos Amazon stake", "Larry Page Sergey Brin", "super voting shares", "Mzansi Money Matters"],
  "description": "The world's 10 most valuable companies, and how much of each one its founders still own, from the official filings. Plus the twist: owning is not the same as controlling.\n\nHow this video was built: one ranking snapshot (CompaniesMarketCap, 2 Dec 2026); founders = people officially named as founders; stakes from each company's latest official filing; where shares carry extra votes, both the share of the company and the share of the votes are shown; figures without a recent filing are labelled estimates. Research assisted by AI (Claude, made by Anthropic) and checked against the filings.\n\n" + SOURCES + "\n\n#Founders #Stocks #MzansiMoneyMatters\n\nEducation, not financial advice. Narration is AI-generated (Google Gemini). Video clips generated with TAAFT and Google Flow (Veo)."})

P = True
Q = [
 {"type": "broll", "broll": clip("own-garage.mp4", P), "eyebrow": "#1 most valuable company", "headline": "Apple's founders own ~0%",
  "receipt": "Apple 2026 proxy statement",
  "voiceover": "Apple is the most valuable company on Earth, and its founders own almost none of it."},
 {"type": "broll", "broll": clip("own-network.mp4", P), "eyebrow": "Meta · Zuckerberg", "headline": "13% of shares → 61% of votes",
  "stat": {"value": "61%", "label": "of the votes, from about 13% of the shares"}, "receipt": "Meta DEF 14C, Oct 2026",
  "voiceover": "Mark Zuckerberg owns about thirteen percent of Meta, but controls sixty-one percent of the votes."},
 {"type": "broll", "broll": clip("ipo-10-rocket.mp4", P), "eyebrow": "SpaceX · Musk", "headline": "48% of shares → 82% of votes",
  "stat": {"value": "82%", "label": "of the votes, from 48% of the shares"}, "receipt": "SpaceX 13G & IPO prospectus, 2026",
  "voiceover": "Elon Musk owns forty-eight percent of SpaceX, and controls eighty-two percent of the votes."},
 {"type": "broll", "broll": clip("own-circuit.mp4", P), "eyebrow": "Nvidia · Huang", "headline": "3.6% of the world's #2 company",
  "stat": {"value": "3.58%", "label": "Jensen Huang's stake"}, "receipt": "Nvidia 2026 proxy statement",
  "voiceover": "And Jensen Huang leads Nvidia with just three point six percent."},
 {"type": "broll", "broll": clip("africa-15-scale.mp4", P), "eyebrow": "The lesson", "headline": "Owning ≠ controlling",
  "voiceover": "Owning is not the same as controlling. Full top ten on our channel."},
]
for s in Q: s["duration"] = est(s["voiceover"])
short = dict(base, slug="short-founders-stakes", size=[1080, 1920], scenes=Q, countdown={"from": 5},
 voice=dict(VOICE, model="gemini-3.8-flash-lite-tts", lead_pad=300, tail_pad=450), timing={"lead_in": 500},
 disclaimer="Education, not financial advice.",
 endcard={"title": "Owning is not <em>controlling</em>", "subtitle": "Full top 10 on the channel", "handle": "@MzansiMoneyMatters",
          "voiceover": "Follow Mzansi Money Matters.", "duration": 2600},
 youtube={"title": "Apple's founders own 0%? Who really owns the giants #shorts", "privacy": "private", "synthetic_media": True,
  "category_id": "27", "tags": ["founder ownership", "Zuckerberg voting power", "Elon Musk SpaceX stake", "Jensen Huang", "Mzansi Money Matters"],
  "description": "Apple's founders hold essentially no shares today (Apple 2026 proxy). Zuckerberg: ~13% of Meta's shares, 60.6% of votes (Meta DEF 14C, Oct 2026). Musk: 48.4% of SpaceX, 82.4% of votes (13G, June 2026; IPO prospectus). Huang: 3.58% of Nvidia (2026 proxy).\n\n#Shorts #Stocks #MzansiMoneyMatters\n\nEducation, not financial advice. Narration is AI-generated. Video clips generated with TAAFT and Google Flow (Veo)."})
json.dump(long, open("content-founders.json", "w"), ensure_ascii=False, indent=2)
json.dump(short, open("content-short-founders.json", "w"), ensure_ascii=False, indent=2)
print("long %d scenes ~%.1f min | short ~%.0f s" % (len(S), sum(s["duration"] for s in S)/60000, sum(s["duration"] for s in Q)/1000))

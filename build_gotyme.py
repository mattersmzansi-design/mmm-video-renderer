"""GoTyme Bank (formerly TymeBank): 10 things to know before you open an account. Facts as at 12 Dec 2026.
Council-approved framing: 7 strengths + 3 trade-offs, ranked by wallet impact. Not sponsored."""
import json
def est(vo): return int(len(vo.split()) / 150 * 60000) + 1300

VOICE = {"engine": "gemini", "name": "Charon", "lead_pad": 400, "tail_pad": 700, "no_backup": True,
         "style": "Calm, confident, friendly documentary narrator. Measured pace, clear diction, like a trusted finance presenter speaking to young South Africans."}
def clip(f, portrait_canvas=False, portrait_clip=False):
    return {"file": f, "fit": "cover" if portrait_clip == portrait_canvas else "pad"}
AS_AT = "Prices as at 12 Dec 2026 · check the bank's current fees"

S = [
 {"type": "broll", "broll": clip("ipo-06-telecom-towers.mp4"), "eyebrow": "TymeBank is now GoTyme Bank", "headline": "10 things to know before you open an account",
  "body": "Not sponsored · no payment from the bank · education, not financial advice",
  "voiceover": "TymeBank is now called GoTyme Bank. Same bank, new name. If you're thinking of opening an account, here are ten things to know first: the good, and the trade-offs. This video is not sponsored, and it's education, not financial advice."},
 {"type": "broll", "rank": 10, "broll": clip("ipo-05-flip-phones.mp4"), "eyebrow": "#10 · The name change", "headline": "Same bank, same accounts, new app",
  "stat": {"value": "6 Sep 2026", "label": "old app switched off · USSD *120*543# still works"},
  "receipt": "GoTyme Bank newsroom; IT-Online, Aug 2026",
  "voiceover": "Number ten: the name change. Early this year TymeBank became GoTyme Bank. Your account number, card and balance stayed the same. But the old TymeBank app was switched off in September, so you now need the new GoTyme app. No smartphone? You can still dial star one two zero, five four three, hash."},
 {"type": "broll", "rank": 9, "broll": clip("crypto-12-dawn-city.mp4"), "eyebrow": "#9 · Who's behind it", "headline": "About 12 million customers",
  "stat": {"value": "~12m", "label": "customers reported (May 2026) · Capitec ~25m · first monthly profit Dec 2023"},
  "receipt": "Daily Investor, 2026; ITWeb, Feb 2026",
  "voiceover": "Number nine: who's behind it. GoTyme's main owner is African Rainbow Capital, Patrice Motsepe's investment group. It reports about twelve million customers, compared with roughly twenty-five million at Capitec. And it reported its first profitable month in December twenty twenty-three."},
 {"type": "broll", "rank": 8, "broll": clip("crypto-05-vault-door.mp4"), "eyebrow": "#8 · If a bank fails", "headline": "Deposits insured up to R100,000",
  "stat": {"value": "R100k", "label": "per person, per bank · applies at EVERY registered bank, not just GoTyme"},
  "receipt": "SARB · Corporation for Deposit Insurance (CODI)",
  "voiceover": "Number eight: safety. If a South African bank ever fails, the Reserve Bank's deposit insurance scheme covers your money up to one hundred thousand rand. That's true at GoTyme, but it's true at every registered bank too. So it's peace of mind, not a reason to pick one bank over another."},
 {"type": "broll", "rank": 7, "broll": clip("africa-13-school-clinic.mp4"), "eyebrow": "#7 · Opening an account", "headline": "From age 16, on your phone",
  "stat": {"value": "16+", "label": "open in the app with your ID · no branch visit needed"},
  "receipt": "GoTyme Bank website",
  "voiceover": "Number seven: getting in. You can open an account from age sixteen, right in the app, without visiting a branch. That's handy for students and first-time earners."},
 {"type": "broll", "rank": 6, "broll": clip("africa-01-earth.mp4"), "eyebrow": "#6 · Spending overseas & online", "headline": "No fee on international card payments",
  "stat": {"value": "R0", "label": "bank fee on overseas swipes & subscriptions · the exchange-rate margin isn't stated"},
  "receipt": "GoTyme Bank newsroom, May 2026",
  "voiceover": "Number six: spending in other currencies. GoTyme doesn't charge a fee when you pay overseas or for subscriptions like streaming in dollars. Just note that it doesn't publish the extra built into its exchange rate."},
 {"type": "broll", "rank": 5, "broll": clip("own-network.mp4"), "eyebrow": "#5 · Sending money instantly", "headline": "Free up to R5,000",
  "stat": {"value": "R0", "label": "instant payments up to R5,000 · flat R7 above that"},
  "receipt": "GoTyme Bank app listing, 2026",
  "voiceover": "Number five: instant payments. Sending money that arrives immediately, for example through PayShap, is free up to five thousand rand per payment. Above that, it's a flat seven rand."},
 {"type": "broll", "rank": 4, "broll": clip("bottom-c-gauge.mp4"), "eyebrow": "#4 · Trade-off: cash costs money", "headline": "No branches, no ATMs of its own",
  "stat": {"value": "R10", "label": "per ATM withdrawal under R1,000"},
  "receipt": "BusinessTech bank-fee comparison, 2026",
  "voiceover": "Number four, and this is a trade-off: cash. GoTyme has no branches and no ATMs of its own. Withdrawing under one thousand rand at an ATM costs ten rand each time. If you draw cash often, that adds up."},
 {"type": "broll", "rank": 3, "broll": clip("btc-4-hourglass.mp4"), "eyebrow": "#3 · Trade-off: app-only", "headline": "Banking is app-only",
  "stat": {"value": "#1", "label": "Hellopeter complaint category: account access & holds"},
  "receipt": "Hellopeter, Dec 2026 (customer-submitted reviews)",
  "voiceover": "Number three, another trade-off: it's app-only. Internet banking has closed, so everything happens in the app. On the review site Hellopeter, the most common complaints are about account access, including accounts put on hold for review. These are customer reports, but it's worth knowing."},
 {"type": "broll", "rank": 2, "broll": clip("crypto-09-coin-dominoes.mp4"), "eyebrow": "#2 · Saving: GoalSave", "headline": "6%, or up to 10% with conditions",
  "stat": {"value": "6% → 10%", "label": "10% needs 10 days' notice & no withdrawals · max R250,000 · rates can change"},
  "receipt": "gotyme.co.za GoalSave page, 2026",
  "voiceover": "Number two: saving. GoalSave pays six percent on any amount. You can earn up to ten percent, but only if you tell the bank ten days before you take money out, and you haven't withdrawn from that goal before. The total you can keep in GoalSave is two hundred and fifty thousand rand."},
 {"type": "broll", "rank": 1, "broll": clip("ipo-04-card.mp4"), "eyebrow": "#1 · No monthly fee", "headline": "R0 a month. Here's the real test",
  "stat": {"value": "R0", "label": "monthly account fee · low cost if you mostly swipe & pay digitally"},
  "receipt": "GoTyme Bank fees page, 2026",
  "voiceover": "And number one: there's no monthly account fee. Here's the real test. If you mostly swipe your card and pay digitally, GoTyme can cost you almost nothing. If you live on cash, those ATM fees can cancel out the saving."},
 {"type": "chart", "eyebrow": "Not the only R0 account", "headline": "Monthly account fee (rand)",
  "chart": {"kind": "bar", "labels": ["GoTyme", "Bank Zero", "African Bank MyWORLD", "Capitec"],
            "values": [0, 0, 0, 7.5], "display": ["R0", "R0", "R0", "R7.50"]},
  "receipt": "Bank fee comparisons, Nov 2026",
  "voiceover": "GoTyme isn't the only account with no monthly fee. Bank Zero and African Bank MyWORLD also charge nothing a month, while Capitec charges about seven rand fifty. So compare what you actually do: cash, cards, saving, and sending money."},
 {"type": "broll", "broll": clip("bottom-d-checklist.mp4"), "eyebrow": "Before you switch", "headline": "Match the bank to how you use money",
  "body": "Education, not financial advice. Not sponsored. " + AS_AT,
  "voiceover": "The bottom line: GoTyme is cheap for people who bank mostly on their phone, with savings rates of six percent, or up to ten percent if you meet the conditions. Cash users and people who want branch help should weigh the trade-offs. Education, not financial advice."},
]
for s in S: s["duration"] = est(s["voiceover"])

SOURCES = """Sources (checked 12 Dec 2026)
- Rebrand & app: ITWeb (4 Feb 2026) "TymeBank officially rebrands to GoTyme Bank"; IT-Online (Aug 2026) old TymeBank app retired 6 Sep 2026, USSD *120*543# remains; GoTyme newsroom (27 Jul 2026) internet banking discontinued.
- Customers & ownership: Daily Investor (2026) ~12 million customers; Capitec ~25m comparison; African Rainbow Capital main owner. ITWeb (Feb 2026): first month of profit Dec 2023.
- Deposit insurance: South African Reserve Bank, Corporation for Deposit Insurance (CODI) FAQ – up to R100,000 per depositor per bank, all member banks.
- Account opening from 16: GoTyme Bank website.
- International card fees: GoTyme newsroom (14 May 2026) – no fees on international card swipes or subscription payments.
- Instant payments: GoTyme Bank app store listing – free up to R5,000 per transaction; R7 above (also reported by BusinessTech in a GoTyme-sponsored article, 9 Sep 2026).
- ATM withdrawals: BusinessTech (2026) "What banks in South Africa charge to let you access your own money" – R10 under R1,000; no own ATM network.
- Complaints: Hellopeter GoTyme Bank page (Dec 2026) – most common complaint category "Account access & management" (customer-submitted reviews; not verified incident rates).
- GoalSave: gotyme.co.za GoalSave page and "How can I earn 10% interest with GoalSave?" (Apr 2026) – 6% base; up to 10% with 10 days' notice and no transfers out; cap R250,000.
- Monthly fees comparison: independent fee comparison re-checked 21 Nov 2026 and Moneywise digital-bank comparison 2026 (GoTyme R0, Capitec R7.50); Bank Zero and African Bank MyWORLD R0.
Fees and rates change – check the bank's current pricing guide before deciding."""

base = {"template": "template-countdown.html", "brand": {"name": "Mzansi Money Matters", "logo": "logo.jpg"},
        "voice": VOICE, "timing": {"lead_in": 900}, "countdown": {"from": 10}}
long = dict(base, slug="gotyme-10-things", scenes=S,
 disclaimer="Education, not financial advice · Not sponsored · " + AS_AT,
 endcard={"title": "Match the bank to <em>your</em> habits", "subtitle": "All sources in the description", "handle": "@MzansiMoneyMatters",
          "voiceover": "All sources are in the description. Subscribe to Mzansi Money Matters for more.", "duration": 4500},
 thumbnail={"kicker": "TymeBank is now GoTyme", "big": "10 THINGS TO KNOW", "line": "Before you open an <em>account</em>", "frame": 1},
 youtube={"title": "GoTyme Bank (formerly TymeBank): 10 Things to Know Before You Open an Account (2026)", "privacy": "private", "synthetic_media": True,
  "category_id": "27", "tags": ["GoTyme Bank", "TymeBank", "TymeBank now GoTyme", "GoTyme Bank review", "GoalSave 10%", "no monthly fee bank account South Africa", "digital bank South Africa", "Mzansi Money Matters"],
  "description": "TymeBank is now GoTyme Bank. Here are 10 things to know before you open an account – 7 strengths and 3 trade-offs, ranked by how much they affect your wallet.\n\nNot sponsored: Mzansi Money Matters received no payment or incentive from GoTyme Bank. Education, not financial advice. Fees and rates as at 12 December 2026 – check the bank's current pricing guide.\n\n0:00 TymeBank is now GoTyme\n\n" + SOURCES + "\n\n#GoTyme #TymeBank #MzansiMoneyMatters\n\nNarration is AI-generated (Google Gemini). Video clips generated with TAAFT. Research assisted by AI (Claude, by Anthropic) and checked against the sources above."})

P = True
Q = [
 {"type": "broll", "broll": clip("africa-07-joburg.mp4", P, True), "eyebrow": "Have a TymeBank account?", "headline": "TymeBank is now GoTyme",
  "receipt": "ITWeb, Feb 2026 · IT-Online, Aug 2026",
  "voiceover": "TymeBank is now GoTyme Bank, and the old app stopped working in September. Here's what changed for your money."},
 {"type": "broll", "broll": clip("ipo-05-flip-phones.mp4", P), "eyebrow": "What stayed the same", "headline": "Same account number, card & balance",
  "stat": {"value": "New app", "label": "download GoTyme Bank · no smartphone: *120*543#"}, "receipt": "GoTyme Bank newsroom, 2026",
  "voiceover": "Your account number, card and balance stayed the same. You just need the new GoTyme app, or the USSD code."},
 {"type": "broll", "broll": clip("crypto-09-coin-dominoes.mp4", P), "eyebrow": "Saving", "headline": "6%, or up to 10% with conditions",
  "stat": {"value": "10%", "label": "needs 10 days' notice & no withdrawals"}, "receipt": "gotyme.co.za GoalSave, 2026",
  "voiceover": "GoalSave pays six percent, or up to ten percent if you tell the bank ten days before withdrawing and don't dip in."},
 {"type": "broll", "broll": clip("bottom-c-gauge.mp4", P), "eyebrow": "Trade-off", "headline": "Cash costs R10 a withdrawal",
  "stat": {"value": "R10", "label": "ATM withdrawal under R1,000 · no own ATMs"}, "receipt": "BusinessTech fee comparison, 2026",
  "voiceover": "No monthly fee, but no ATMs of its own: ATM withdrawals under one thousand rand cost ten rand each."},
 {"type": "broll", "broll": clip("bottom-d-checklist.mp4", P), "eyebrow": "Not sponsored · education only", "headline": "10 things to know: full video on the channel",
  "voiceover": "Ten things to know before you open an account: full video on our channel."},
]
for s in Q: s["duration"] = est(s["voiceover"])
short = dict(base, slug="short-gotyme", size=[1080, 1920], scenes=Q, countdown={"from": 5},
 voice=dict(VOICE, model="gemini-3.8-flash-lite-tts", lead_pad=300, tail_pad=450), timing={"lead_in": 500},
 disclaimer="Education, not financial advice · Not sponsored · Dec 2026",
 endcard={"title": "Match the bank to <em>your</em> habits", "subtitle": "Full video on the channel", "handle": "@MzansiMoneyMatters",
          "voiceover": "Follow Mzansi Money Matters.", "duration": 2600},
 youtube={"title": "TymeBank is now GoTyme: what changed for your money #shorts", "privacy": "private", "synthetic_media": True,
  "category_id": "27", "tags": ["GoTyme Bank", "TymeBank", "TymeBank app", "GoalSave", "Mzansi Money Matters"],
  "description": "TymeBank is now GoTyme Bank (ITWeb, Feb 2026); the old TymeBank app was retired on 6 Sep 2026 (IT-Online); account numbers, cards and balances are unchanged; USSD *120*543#. GoalSave: 6%, up to 10% with 10 days' notice and no withdrawals, cap R250,000 (gotyme.co.za). ATM withdrawals under R1,000: R10 (BusinessTech, 2026).\n\nNot sponsored – no payment from the bank. Education, not financial advice. Fees as at 12 Dec 2026.\n\n#Shorts #GoTyme #TymeBank #MzansiMoneyMatters\n\nNarration is AI-generated. Video clips generated with TAAFT."})
json.dump(long, open("content-gotyme.json", "w"), ensure_ascii=False, indent=2)
json.dump(short, open("content-short-gotyme.json", "w"), ensure_ascii=False, indent=2)
print("long %d scenes ~%.1f min | short ~%.0f s" % (len(S), sum(s["duration"] for s in S)/60000, sum(s["duration"] for s in Q)/1000))

"""Short: What is Bitcoin? (30 s intro). TAAFT clips, Gemini voice."""
import json
def est(vo): return int(len(vo.split()) / 150 * 60000) + 1200
VOICE = {"engine": "gemini", "name": "Charon", "lead_pad": 250, "tail_pad": 350,
         "style": "Clear, confident, friendly explainer. Natural pace, warm and modern, like a trusted finance presenter."}
Q = [
 {"type": "broll", "broll": "btc-1-coin.mp4", "eyebrow": "Bitcoin in 30 seconds", "headline": "What is Bitcoin?",
  "body": "Digital money · launched 2009 · created by 'Satoshi Nakamoto'",
  "receipt": "Bitcoin white paper (Oct 2008); network launched 3 Jan 2009",
  "voiceover": "What is Bitcoin? It's digital money, launched in two thousand and nine by a creator known only as Satoshi Nakamoto."},
 {"type": "broll", "broll": "btc-2-globe.mp4", "eyebrow": "How it moves", "headline": "No bank in the middle",
  "body": "People send it directly to each other, over the internet.",
  "voiceover": "There's no bank in the middle. People send it directly to each other, over the internet."},
 {"type": "broll", "broll": "btc-3-blockchain.mp4", "eyebrow": "How it's recorded", "headline": "The blockchain",
  "body": "A public record of every payment, kept by thousands of computers worldwide.",
  "voiceover": "Every payment is recorded on a public ledger called the blockchain, kept by thousands of computers around the world."},
 {"type": "broll", "broll": "btc-4-hourglass.mp4", "eyebrow": "Fixed supply", "headline": "Only 21 million",
  "stat": {"value": "21,000,000", "label": "the most bitcoin that will ever exist", "count": {"from": 0, "to": 21000000}},
  "receipt": "Bitcoin protocol supply limit",
  "voiceover": "And only twenty-one million bitcoin will ever exist. Education, not financial advice."},
]
for s in Q: s["duration"] = est(s["voiceover"])
short = {"template": "template-countdown.html", "brand": {"name": "Mzansi Money Matters", "logo": "logo.jpg"},
 "slug": "short-what-is-bitcoin", "size": [1080, 1920], "voice": VOICE, "timing": {"lead_in": 500},
 "disclaimer": "Education, not financial advice.", "scenes": Q,
 "endcard": {"title": "Bitcoin, <em>explained</em>", "subtitle": "Follow for more money basics", "handle": "@MzansiMoneyMatters",
             "voiceover": "Follow Mzansi Money Matters.", "duration": 2600},
 "youtube": {"title": "What is Bitcoin? Explained in 30 seconds #shorts", "privacy": "private", "synthetic_media": True,
  "category_id": "27", "tags": ["what is bitcoin", "bitcoin explained", "bitcoin for beginners", "blockchain explained", "crypto basics", "Mzansi Money Matters"],
  "description": "Bitcoin in 30 seconds: digital money launched in 2009 by the pseudonymous Satoshi Nakamoto. No bank in the middle, every payment recorded on a public ledger (the blockchain), and a fixed limit of 21 million coins.\n\nSources: Bitcoin white paper (Satoshi Nakamoto, October 2008); Bitcoin network launch, 3 January 2009; Bitcoin protocol supply limit of 21 million.\n\n#Bitcoin #Crypto #Blockchain #Shorts #MzansiMoneyMatters\n\nEducation, not financial advice. Narration is AI-generated (Google Gemini). Video clips generated with TAAFT."}}
json.dump(short, open("content-short-btc-intro.json", "w"), ensure_ascii=False, indent=2)
print("~%.0f s" % (sum(s["duration"] for s in Q) / 1000 + 2.6))

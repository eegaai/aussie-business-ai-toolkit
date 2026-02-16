<div align="center">

# 🦘 Australian Business AI Toolkit

**AI-powered tools built specifically for Australian businesses.**

[![Built by EEGA AI](https://img.shields.io/badge/Built%20by-EEGA%20AI-6C3AED?style=for-the-badge)](https://eega.ai)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Node.js](https://img.shields.io/badge/Node.js-18+-339933?style=for-the-badge&logo=node.js&logoColor=white)](https://nodejs.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

*Open-source tools by [EEGA AI](https://eega.ai) — helping Aussie businesses work smarter with AI.*

[Tools](#-whats-included) · [Quick Start](#-quick-start) · [Hire Us](https://eega.ai)

</div>

---

## 🧰 What's Included

| Tool | Language | Description |
|------|----------|-------------|
| 🔍 **ABN Lookup** | Python | Validate and enrich Australian Business Numbers via ABR API |
| 📍 **Suburb Data** | Python | Australian suburb/postcode database with state mapping |
| 📧 **Email Templates** | Markdown | AI-ready email templates for outreach, follow-ups, and onboarding |
| 🎙️ **Voice Agent Configs** | JSON | Pre-built voice agent configurations for common industries |
| 📋 **Compliance Templates** | Markdown | Privacy policy, terms of service, and data handling templates for AU law |
| 🔎 **Lead Enrichment** | Python | Enrich business leads with ABN, industry, and location data |

## 🚀 Quick Start

```bash
git clone https://github.com/eegaai/aussie-business-ai-toolkit.git
cd aussie-business-ai-toolkit

# Python tools
pip install -r requirements.txt
python scripts/abn_lookup.py --abn 51824753556

# Or use individual scripts as needed
```

## 📁 Project Structure

```
aussie-business-ai-toolkit/
├── scripts/
│   ├── abn_lookup.py          # ABN validation & lookup
│   ├── lead_enrichment.py     # Enrich leads with AU business data
│   └── suburb_lookup.py       # Suburb/postcode lookup
├── templates/
│   ├── email/
│   │   ├── cold-outreach.md       # Initial outreach template
│   │   ├── follow-up.md          # Follow-up sequence
│   │   └── onboarding.md         # New client onboarding
│   └── compliance/
│       ├── privacy-policy.md      # AU Privacy Act compliant
│       ├── terms-of-service.md    # Standard AU ToS
│       └── ai-disclosure.md       # AI usage disclosure
├── configs/
│   ├── voice-agent-plumber.json   # Voice agent config
│   ├── voice-agent-dentist.json   # Voice agent config
│   └── voice-agent-realestate.json# Voice agent config
├── data/
│   └── au_suburbs.csv             # AU suburb/postcode reference
├── requirements.txt
└── README.md
```

---

## 🔍 ABN Lookup

Validate ABNs and pull business details from the Australian Business Register.

```python
from scripts.abn_lookup import lookup_abn

result = lookup_abn("51824753556")
print(result)
# {
#   "abn": "51824753556",
#   "entity_name": "Example Pty Ltd",
#   "status": "Active",
#   "type": "Australian Private Company",
#   "state": "NSW",
#   "postcode": "2000"
# }
```

**Use cases:**
- Validate client ABNs before invoicing
- Auto-fill business details in CRM
- Lead qualification — verify businesses are active

## 🔎 Lead Enrichment

Take a CSV of business names and enrich with ABN, industry classification, location, and contact data.

```bash
python scripts/lead_enrichment.py --input leads.csv --output enriched.csv
```

**Input CSV format:**
```csv
business_name,suburb,state
"Joe's Plumbing","Parramatta","NSW"
"Bright Smile Dental","Richmond","VIC"
```

**Output adds:** ABN, entity type, status, postcode, ANZSIC industry code.

## 📧 Email Templates

AI-optimised email templates in `templates/email/`. Each template includes:
- **Variables** to personalise (business name, industry, pain points)
- **AI instructions** — feed these to GPT/Claude to generate personalised versions
- **AU-specific** language and compliance (unsubscribe, sender details per Spam Act 2003)

### Example: Cold Outreach

```markdown
Subject: Quick question about {{business_name}}'s phone handling

G'day {{first_name}},

I noticed {{business_name}} in {{suburb}} — great reviews on Google...
```

## 🎙️ Voice Agent Configs

Pre-built JSON configurations for Retell AI / Vapi voice agents in `configs/`. Each config includes:

- System prompt
- Voice settings (Australian accent, pace, tone)
- Call flow logic
- Escalation rules
- Business hours

```json
{
  "agent_name": "Plumber Receptionist",
  "voice": { "provider": "11labs", "voice_id": "australian-male-friendly" },
  "system_prompt": "You are Sam, the AI receptionist for...",
  "business_hours": { "timezone": "Australia/Sydney", ... }
}
```

## 📋 Compliance Templates

AU-specific legal templates in `templates/compliance/`:

| Template | Covers |
|----------|--------|
| **Privacy Policy** | Australian Privacy Act 1988, APPs, data handling |
| **Terms of Service** | Standard AU business terms, ACL compliance |
| **AI Disclosure** | Transparent disclosure that AI is used in communications |

⚠️ *These are starting templates — always get legal review before publishing.*

## 📍 Suburb Data

`data/au_suburbs.csv` — comprehensive Australian suburb/postcode dataset:

```csv
postcode,suburb,state,lat,lng
2000,Sydney,NSW,-33.8688,151.2093
3000,Melbourne,VIC,-37.8136,144.9631
4000,Brisbane,QLD,-27.4705,153.0260
```

Use with `scripts/suburb_lookup.py`:

```python
from scripts.suburb_lookup import find_suburb

find_suburb("Bondi")
# [{"postcode": "2026", "suburb": "Bondi", "state": "NSW"}]

find_suburb(postcode="2026")
# [{"postcode": "2026", "suburb": "Bondi", "state": "NSW"},
#  {"postcode": "2026", "suburb": "Bondi Junction", "state": "NSW"}]
```

---

## 🤝 Need Custom AI Tools?

This toolkit covers the basics. **EEGA AI** builds custom solutions including:

- 🎙️ **AI Voice Agents** — answer every call, book every job
- 💬 **AI Chatbots** — 24/7 website support trained on your business
- 🔄 **Workflow Automation** — CRM, invoicing, lead nurturing on autopilot
- 📊 **AI Analytics** — turn your data into actionable insights
- 🧠 **Custom AI Models** — fine-tuned for your industry and data

All built for Australian businesses. All compliant with AU regulations.

👉 **[Book a free strategy call → eega.ai](https://eega.ai)**

## 📄 License

MIT — see [LICENSE](LICENSE). Built with ❤️ in Australia by [EEGA AI](https://eega.ai).

# Concentrate API Experiment Report

Total API calls: 72

## By prompt

### classify_intent

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=96, latency=2520ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=96, latency=2283ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=96, latency=2139ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=96, latency=2104ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=107, latency=2240ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=107, latency=1950ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=107, latency=2201ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=107, latency=2113ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `request`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=97, latency=2574ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `feedback`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=97, latency=2150ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `feedback`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=97, latency=2314ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `feedback`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=97, latency=2084ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `feedback`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=107, latency=2100ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `greeting`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=107, latency=2610ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `feedback`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=107, latency=2073ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `greeting`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=107, latency=2449ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `feedback`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=104, latency=2221ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=104, latency=2329ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=104, latency=2131ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=104, latency=2161ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=115, latency=2551ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=115, latency=2110ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=115, latency=2161ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=115, latency=2113ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `request`


### extract_actions_json

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=123, latency=2560ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[{"action": "Send the Q4 report", "assignee": "finance team"}]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=123, latency=2542ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[{"action": "Send the Q4 report", "assignee": "finance team"}]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=124, latency=2533ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[{"action": "Send the Q4 report to the finance team", "assignee": null}]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=123, latency=2404ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[{"action": "Send the Q4 report", "assignee": "finance team"}]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=142, latency=2630ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[{"action": "Send Q4 report to finance team", "assignee": null, "deadline": "Friday"}]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=142, latency=3167ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[{"action": "Send Q4 report to finance team", "assignee": null, "deadline": "Friday"}]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=146, latency=2503ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[
    {
        "action": "Send Q4 report to finance team",
        "assignee": null
    }
]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=142, latency=2828ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `[{"action": "Send Q4 report to finance team", "assignee": null, "deadline": "Friday"}]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=105, latency=2043ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=105, latency=1962ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=105, latency=2223ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=105, latency=2254ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=116, latency=2347ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=116, latency=2374ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=116, latency=2213ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=116, latency=2173ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `[]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=161, latency=3096ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `[{"action": "Review the attached contract", "assignee": null}, {"action": "Schedule a follow-up call with legal", "assignee": null}, {"action": "Include Sarah on the call", "assignee": null}]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=161, latency=3611ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `[{"action": "Review the attached contract", "assignee": null}, {"action": "Schedule a follow-up call with legal", "assignee": null}, {"action": "Include Sarah on the call", "assignee": null}]`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=165, latency=3002ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `[
    {"action": "Review the attached contract", "assignee": null},
    {"action": "Schedule a follow-up call with legal", "assignee": null},
    {"action": "Include Sarah on the call", "assignee": nu...`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=167, latency=3557ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: ````json
[{"action": "Review the attached contract", "assignee": null}, {"action": "Schedule a follow-up call with legal", "assignee": null}, {"action": "Include Sarah on the follow-up call", "assignee...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=184, latency=3192ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `[
    {"action": "Review the attached contract", "assignee": null},
    {"action": "Schedule follow-up call with legal", "assignee": null},
    {"action": "Include Sarah in follow-up call", "assignee"...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=184, latency=3130ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `[
    {"action": "Review the attached contract", "assignee": null},
    {"action": "Schedule follow-up call with legal", "assignee": null},
    {"action": "Include Sarah in follow-up call", "assignee"...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=184, latency=3165ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `[
    {"action": "Review the attached contract", "assignee": null},
    {"action": "Schedule follow-up call with legal", "assignee": null},
    {"action": "Include Sarah in follow-up call", "assignee"...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=184, latency=3215ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `[
    {"action": "Review the attached contract", "assignee": null},
    {"action": "Schedule follow-up call with legal", "assignee": null},
    {"action": "Include Sarah in follow-up call", "assignee"...`


### summarize

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=58, latency=2262ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `Please send the Q4 report to the finance team by Friday.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=58, latency=2330ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `Please send the Q4 report to the finance team by Friday.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=58, latency=2313ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `Please send the Q4 report to the finance team by Friday.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=58, latency=2680ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `Please send the Q4 report to the finance team by Friday.`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=130, latency=3822ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `I apologize, but the provided text appears to be a brief request or question about sending a Q4 report, not a substantive passage that requires summarization. The text is simply a short message asking...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=130, latency=3768ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `I apologize, but the provided text appears to be a brief request or question about sending a Q4 report, not a substantive passage that requires summarization. The text is simply a short message asking...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=105, latency=3072ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `I apologize, but the provided text appears to be a brief request about sending a Q4 report, which does not require a summary. It is simply a direct communication asking someone to send a specific docu...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=114, latency=3619ms
  - input: _Can you send the Q4 report to the finance team by Friday?_
  - output: `I apologize, but the provided text appears to be a brief request or question about sending a Q4 report, not a substantive passage that requires summarization. The text is too short to generate a meani...`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=63, latency=2462ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `The meeting was productive, and the speaker is open to providing further assistance if needed.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=63, latency=2352ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `The meeting was productive, and the speaker is open to providing further assistance if needed.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=63, latency=2525ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `The meeting was positive, and the speaker is open to providing further assistance if needed.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=63, latency=2242ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `The meeting was productive, and the speaker is open to providing further assistance if needed.`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=108, latency=3492ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `I apologize, but the provided text appears to be a brief, informal message that does not contain substantial content to summarize. The text seems to be a casual follow-up after a meeting, without prov...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=108, latency=3310ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `I apologize, but the provided text appears to be a brief, informal message that does not contain substantial content to summarize. The text seems to be a casual follow-up after a meeting, without prov...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=107, latency=3761ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `I apologize, but the provided text appears to be a brief, informal message that does not contain substantive content to summarize. The text seems to be a casual communication about a meeting, without ...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=102, latency=3431ms
  - input: _Hey, great meeting today. Let me know if you need anything e..._
  - output: `I apologize, but the provided text appears to be a brief, informal message that does not contain substantial content to summarize. The text seems to be a casual communication about a meeting, without ...`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=256
  - tokens=75, latency=2513ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `Review the attached contract and arrange a follow-up call with legal, ensuring that Sarah is included in the call.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.0, max_tokens=512
  - tokens=72, latency=2567ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `Review the attached contract and arrange a follow-up call with legal, including Sarah in the discussion.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=256
  - tokens=75, latency=2433ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `Review the attached contract and arrange a follow-up call with legal, ensuring that Sarah is included in the call.`

- **Model**: openai/gpt-4o-mini (OpenAI)
  - temp=0.7, max_tokens=512
  - tokens=69, latency=2569ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `Review the attached contract and arrange a follow-up call with legal, including Sarah.`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=256
  - tokens=112, latency=3236ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `I apologize, but there's no substantive text to summarize. The provided text appears to be a brief administrative note about reviewing a contract and scheduling a follow-up call. Without more context ...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.0, max_tokens=512
  - tokens=115, latency=3576ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `I apologize, but there's no substantive text to summarize in the provided passage. The text appears to be a brief administrative note about reviewing a contract and scheduling a follow-up call, withou...`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=256
  - tokens=90, latency=2687ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `I apologize, but there is no text provided to summarize. Could you please paste the text you would like me to summarize?`

- **Model**: anthropic/claude-haiku-3-5 (Anthropic)
  - temp=0.7, max_tokens=512
  - tokens=98, latency=2942ms
  - input: _Please review the attached contract and schedule a follow-up..._
  - output: `Here's a concise summary:

A contract requires review, and a follow-up call with the legal team is recommended. Sarah is requested to be present during this call.`


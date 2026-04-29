# AI Sales Call Coach

This is a simple AI agent that reviews a sales call transcript and gives coaching feedback for the sales rep.

I built it as a Python script using LangChain, OpenAI, and Pydantic structured output.

## What It Does

The agent reads a transcript from `test_transcript.txt` and returns feedback in this fixed format:

1. Objections raised
2. Pain points the customer mentioned
3. Commitments the rep made
4. Clear next steps
5. A score from 1-10 with a 1-line reason
6. Three specific things the rep could have done better

The working agent is in:

```text
sales_call_coach.py
```

## System Prompt

```text
You are an expert sales call coach.
Analyze the sales call transcript using only the information provided.
Do not invent objections, pain points, commitments, next steps, or quotes.
If something is not clearly mentioned, use "Not mentioned".
Give specific, practical coaching feedback that would help the sales rep improve.
When possible, include short evidence from what the customer or rep actually said.
Infer speaker roles from context. If speaker roles are unclear, mention that uncertainty.
Scoring guide:
1-3: Poor discovery, unclear next steps, weak objection handling.
4-6: Some useful moments, but important sales opportunities were missed.
7-8: Good call with clear value, decent discovery, and clear next steps.
9-10: Excellent discovery, strong objection handling, clear mutual action plan.
The improvements list must contain exactly three specific items.
The final feedback should be useful to a sales manager coaching the rep.
```

## How To Run

Install the packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your OpenAI key:

```env
OPENAI_API_KEY=your_api_key_here
```

Run the agent:

```bash
python sales_call_coach.py
```

The script reads `test_transcript.txt` and saves the result in `sample_output.md`.

## Test Transcript

```text
Rep: Hi Maya, thanks for joining today. I’m Alex from PipelinePilot. Before I jump in, could you share what made you take this call?

Customer: Sure. We run a 35-person sales team, and our managers are spending too much time reviewing calls manually. We use Gong right now, but coaching still feels inconsistent. Some reps get detailed feedback, others barely get any.

Rep: That makes sense. So the main issue is saving manager time?

Customer: That is one issue, but the bigger one is consistency. Our newer reps are ramping slowly because every manager gives feedback differently. We also miss common objections across calls.

Rep: Got it. How are you tracking coaching quality today?

Customer: Mostly spreadsheets and notes in Slack. It’s messy. We don’t really have a clean way to know which reps are improving.

Rep: That’s exactly where PipelinePilot helps. It analyzes calls, identifies objections, pain points, next steps, and gives coaching recommendations automatically.

Customer: Sounds useful, but I’m worried it might overlap with Gong. We already pay a lot for Gong, so I don’t want another tool doing the same thing.

Rep: Totally fair. We don’t replace Gong. We sit on top of call recordings and focus specifically on manager-ready coaching summaries and rep improvement plans.

Customer: Okay. Another concern is budget. We probably don’t have room this quarter unless there’s a strong business case.

Rep: Understood. If we can show that managers save five hours per week and reps ramp faster, would that help justify the spend?

Customer: Potentially, yes. But I’d need to see numbers. Our VP Sales will ask for ROI.

Rep: I can send a one-page ROI calculator after this call.

Customer: That would help. Also, how hard is implementation? Our ops team is already overloaded.

Rep: Setup usually takes less than a week. We connect to your call recording platform, configure scorecards, and run a pilot with one team.

Customer: Less than a week sounds good, but I’d want confirmation that it works with our Salesforce setup too.

Rep: Yes, we integrate with Salesforce. I can send documentation and have our solutions engineer join the next call to answer technical questions.

Customer: Good. One more thing: reps can be sensitive about AI reviewing their calls. We don’t want it to feel like surveillance.

Rep: That’s a common concern. Teams usually position it as coaching support, not monitoring. Managers can also customize what gets scored.

Customer: Makes sense. I’d want messaging templates for rolling it out to reps.

Rep: I can include rollout messaging examples in my follow-up.

Customer: Great.

Rep: Based on what you shared, it sounds like the big priorities are consistent coaching, manager time savings, tracking rep improvement, and making sure rollout feels positive for reps.

Customer: Yes, that’s accurate.

Rep: Would it make sense to schedule a 45-minute demo with your VP Sales and RevOps lead next week?

Customer: Yes, next Thursday afternoon could work. I’ll need to check with them.

Rep: Perfect. I’ll send over three things: the ROI calculator, Salesforce integration docs, and rollout messaging examples. I’ll also include a few time options for Thursday.

Customer: Sounds good. If the ROI looks strong and implementation is light, I think this could be worth exploring.

Rep: Great. I’ll send the follow-up by end of day today.

Customer: Thanks, Alex. Talk soon.

Rep: Thanks, Maya.
```

## Agent Output

```text
1. Objections raised
 - Concern about overlap with Gong Evidence: 'I'm worried it might overlap with Gong.'
 - Budget constraints this quarter Evidence: 'We probably don’t have room this quarter unless there’s a strong business case.'
 - Sensitivity of reps regarding AI reviewing calls Evidence: 'Reps can be sensitive about AI reviewing their calls.'
2. Pain points the customer mentioned
 - Inconsistent coaching feedback from managers Evidence: 'Coaching still feels inconsistent. Some reps get detailed feedback, others barely get any.'
 - Slow ramp-up for newer reps Evidence: 'Our newer reps are ramping slowly because every manager gives feedback differently.'
 - Messy tracking of coaching quality Evidence: 'Mostly spreadsheets and notes in Slack. It’s messy.'
3. Commitments the rep made
 - Send a one-page ROI calculator after the call Evidence: 'I can send a one-page ROI calculator after this call.'
 - Include documentation for Salesforce integration Evidence: 'I can send documentation and have our solutions engineer join the next call.'
 - Provide rollout messaging examples in the follow-up Evidence: 'I can include rollout messaging examples in my follow-up.'
4. Clear next steps
 - Schedule a 45-minute demo with VP Sales and RevOps lead Evidence: 'Would it make sense to schedule a 45-minute demo with your VP Sales and RevOps lead next week?'
 - Send follow-up materials by end of day Evidence: 'I’ll send the follow-up by end of day today.'
 - Check with VP Sales and RevOps lead for availability Evidence: 'I’ll need to check with them.'
5. Score from 1-10 with a 1-line reason
Score: 6/10 - Some useful moments, but important sales opportunities were missed.
6. Three specific things the rep could have done better
 - Deepen discovery on budget constraints
 - Clarify how PipelinePilot differentiates from Gong
 - Explore the customer's decision-making process further
```

## Why I Structured The Prompt This Way

The prompt gives the AI a clear role: it should act like a sales coach, not just summarize the call.

I also told it to use only the transcript and not invent anything. This keeps the feedback more trustworthy.

The scoring guide helps the agent give a more consistent score. The evidence instruction makes the feedback more specific and useful for coaching.



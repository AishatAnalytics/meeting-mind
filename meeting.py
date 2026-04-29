import os
import json
from datetime import datetime
from dotenv import load_dotenv
import anthropic
import time

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SAMPLE_TRANSCRIPT = """
Meeting: Q2 Product Planning
Date: April 28 2026
Attendees: Sarah (PM), John (Engineering), Lisa (Design), Mike (Marketing)

Sarah: Lets kick off. We need to finalize the Q2 roadmap today.
John: The API redesign is taking longer than expected. We need 2 more weeks.
Lisa: The new dashboard designs are ready for review. I will share them after this call.
Mike: Marketing campaign launches May 15th. We need the feature ready by then.
Sarah: John can we hit May 15th with the extra 2 weeks?
John: Only if we cut the analytics module from this sprint.
Sarah: Lets do that. Lisa please share designs by end of day. John cut analytics and target May 15th.
Mike: I also need copy for the landing page by May 5th. Who owns that?
Sarah: Lisa can you handle the landing page copy too?
Lisa: Yes I can do that by May 3rd to give buffer.
Sarah: Perfect. Lets also schedule a design review for next Tuesday at 2pm.
John: I will set up the staging environment by Friday for testing.
Mike: I need access to staging for the marketing team.
John: I will add you all by Friday.
Sarah: Great. Any blockers?
John: We need a decision on the database migration. Its been pending 3 weeks.
Sarah: I will get that decision from leadership by tomorrow EOD.
"""

def analyze_meeting(transcript):
    print("Analyzing meeting transcript with Claude AI...")

    prompt = f"""
You are an expert meeting facilitator. Analyze this meeting transcript and provide:

1. MEETING SUMMARY (2-3 sentences)
2. KEY DECISIONS MADE (bullet points)
3. ACTION ITEMS (with owner and deadline)
4. BLOCKERS AND RISKS
5. FOLLOW UP REQUIRED

TRANSCRIPT:
{transcript}

Be specific and actionable. Format clearly.
    """

    for attempt in range(3):
        try:
            message = client.messages.create(
                model="claude-opus-4-5",
                max_tokens=800,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < 2:
                time.sleep(5)

    return "Analysis unavailable"

def run():
    print("MeetingMind")
    print("===========\n")

    print("Step 1: Processing meeting transcript...")
    print(f"Transcript length: {len(SAMPLE_TRANSCRIPT.split())} words\n")

    print("Step 2: Analyzing with Claude AI...")
    analysis = analyze_meeting(SAMPLE_TRANSCRIPT)

    print("\n" + "="*50)
    print("MEETING ANALYSIS")
    print("="*50 + "\n")
    print(analysis)

    report = {
        'timestamp': datetime.now().isoformat(),
        'transcript_words': len(SAMPLE_TRANSCRIPT.split()),
        'analysis': analysis
    }

    with open('meeting_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

    print("\nReport saved to meeting_report.json")
    print("\nMeetingMind complete!")

if __name__ == "__main__":
    run()
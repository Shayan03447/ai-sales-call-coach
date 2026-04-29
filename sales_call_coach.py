import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

load_dotenv()

SYSTEM_PROMPT= """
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

"""

class feedback(BaseModel):
    point: str = Field(description="feedback point")
    evidence: str = Field(description="short supporting evidence from the transcript, or 'Not mentioned'")

class SalesCallFeedback(BaseModel):
    objections_raised: list[feedback] = Field(
        description="Objections raised by the customer during the call."
    )
    pain_points: list[feedback] = Field(
        description="Pain points or business problems mentioned by the customer."
    )
    rep_commitments: list[feedback] = Field(
        description="Commitments made by the sales rep."
    )
    next_steps: list[feedback] = Field(
        description="Clear next steps agreed during the call."
    )
    score: int = Field(
        ge=1,
        le=10,
        description="Overall score for the sales rep from 1 to 10.",
    )
    score_reason: str = Field(
        description="One-line reason explaining the score."
    )
    improvements: list[feedback] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three specific things the sales rep could have done better.",
    )

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze a sales call transcript and generate coaching feedback."
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        default="test_transcript.txt",
        help="Path to the sales call transcript file.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="sample_output.md",
        help="Path where the generated feedback markdown will be saved.",
    )
    return parser.parse_args()


# Transcript 

def load_transcript(file_path: str)-> str:
    transcript_path= Path(file_path)

    if not transcript_path.exists():
        raise FileNotFoundError(f"Transcript file not found: {file_path}")

    transcript= transcript_path.read_text(encoding="utf-8")

    if not transcript:
        raise ValueError("Transcript file is empty.")

    return transcript


def format_feedback_items(items: list[feedback]) -> str:
    if not items:
        return "Not mentioned"
    formatted_items = []
    for item in items:
        if item.evidence and item.evidence != "Not mentioned":
            formatted_items.append(f" - {item.point} Evidence: \'{item.evidence}\'")
        else:
            formatted_items.append(f" - {item.point}")
    return "\n".join(formatted_items)


def format_feedback(feedback: SalesCallFeedback) -> str:
    return f"""1. Objections raised
{format_feedback_items(feedback.objections_raised)}
2. Pain points the customer mentioned
{format_feedback_items(feedback.pain_points)}
3. Commitments the rep made
{format_feedback_items(feedback.rep_commitments)}
4. Clear next steps
{format_feedback_items(feedback.next_steps)}
5. Score from 1-10 with a 1-line reason
Score: {feedback.score}/10 - {feedback.score_reason}
6. Three specific things the rep could have done better
{format_feedback_items(feedback.improvements)}
"""

def build_chain():
    prompt=ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "Analyze this sales transcript: \n\n{transcript}"),
    ])

    model=ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_model=model.with_structured_output(SalesCallFeedback)
    return prompt | structured_model

def save_output(output: str, file_path: str) -> None:
    output_path = Path(file_path)
    output_path.write_text(output, encoding="utf-8")


def validate_environment() -> None:
    if not os.getenv("OPENAI_API_KEY"):
        raise EnvironmentError(
            "OPENAI_API_KEY is missing. Add it to your .env file."
        )

def main():
    try:
        validate_environment()
        args = parse_args()
        transcript = load_transcript(args.input_file)
        chain = build_chain()
        feedback = chain.invoke({"transcript": transcript})
        formatted_output = format_feedback(feedback)
        print(formatted_output)
        save_output(formatted_output, args.output)
        print(f"\nFeedback saved to: {args.output}")
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

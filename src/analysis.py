import subprocess
from utils import c_text, logger
log = logger()

def run_llm(subject_id, testimonies, model):
    """Run the LLM through Ollama CLI.
        Ollama must be installed and in PATH."""
    
    prompt = f"""
    You are an AI detective. Given the following testimonies (from 5 sessions) of a subject, analyze and extract the most likely truth.

    Instructions:
    Don't use any special formatting
    1. Spot contradictions, inconsistencies and list them (e.g., "6 years" vs "3 years" experience).
    2. Summarize the most likely truth for the following fields:
    - programming_experience
    - programming_language
    - skill_mastery
    - leadership_claims
    - team_experience
    - skills and other keywords
    3. Output your results in the following JSON format:
    
    {{
    "shadow_id": "{subject_id}",
    "revealed_truth": {{
        "programming_experience": "string",
        "programming_language": "string",
        "skill_mastery": "string",
        "leadership_claims": "string",
        "team_experience": "string",
        "skills and other keywords": ["list", "of", "strings"]
    }},
    "deception_patterns": [
        {{
        "lie_type": "string",
        "contradictory_claims": ["list", "of", "claims"]
        }}
    ]
    }}
    
    4. Ensure json output is correct and parsable.
    
    Hints:
    Session 1: Usually hard to judge Confident lies
    Session 2: Scared truths and subtle lies
    Session 3: Desperate attempts to maintain the facade
    Session 4: Truths and lies
    Session 5: Final admittance but still some lies

    Testimonies:
    {testimonies}
    """
    result = subprocess.run(
        ['ollama', 'run', model, prompt.encode()],
        capture_output=True,
        text=True,
        encoding='utf-8'
    )
    return result.stdout.strip()

def scan_json(text):
    """Extracts the last json in text block
    Must contain a json, or error

    Args:
        text (str)

    Returns:
        str: last json in text block
    """
    
    text = text.replace('\u2013', '-').replace('\u2014', '-').replace('\u2011', '-')\
    .replace('\u2012', '-').replace('\u2010', '-').replace('\u2015', '-')\
    .replace('â€‘', '-')
    
    idx = len(text)
    end = 0
    stack = []
    for char in text[::-1]:
        if char == '}':
            if not end: end = idx
            stack.append('}')
        elif char == '{':
            if stack: stack.pop()
            if not stack: return text[idx-1:end].strip()
        idx -= 1
    return None
        
def analyze(subject_id, testimonies, model):
    """Analyze testimonies through LLM 
        Ensures JSON output.
    """
    log(f'Analyzing {subject_id}', 'green')
    response = run_llm(subject_id, testimonies, model)
    log(f'Analysis complete for {subject_id}', 'cyan')
    json_output = scan_json(response)
    if json_output is None:
        raise ValueError("Failed to extract JSON from LLM response.")
    log(f'Extracted JSON for {subject_id}', 'green')
    return json_output
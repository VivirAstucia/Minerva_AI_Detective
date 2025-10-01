## Bonus Challenge : The Agentic Flow  
# Samurais_INNOV8_3

### Objective
Design an AI interviewer that makes decisions in real time.

### States
We define the following states of the agent:
- **Start**: Initial state where agent begins the interview.  
  Agent greets the subject, tries to know basic details of observer, makes the subject comfortable and then moves to the next state.
- **Questioning**: Agent asks questions to the subject.  
  Agent asks thought out questions in accordance with subject's earlier responses to map the skills of the subject.
- **Listening**: Agent listens to the subject's responses.  
  Agent not only listens to the subject's responses but also reads non-verbal feedback.
-  **Analyzing**: Agent analyzes the responses.  
  Agent analyzes the subject's responses and non-verbal feedbacks and matches them with the expected responses, to determine the observer's knowledge and behavior.
- **Adapting**: Agent adapts its questioning strategy and reflection of subject.  
  Agent determines new questioning strategies based on the analysis of subject's responses and non-verbal feedbacks.
- **Deciding**: Agent may decide whether to move to the next question or probe deeper or help.  
- **End**: Agent ends the interview.  
  Agent provides feedback to the subject, and ends the interview.The agent also outputs a summary of the interview.
  
### Signals/Events
We define the following events/signals:
- **Statements**: Correctness and relevance of the subject's statements. Also includes the amount of detailness.
- **Silent Pauses**: Duration and frequency of subject's silent pauses.
- **Hesitations**: Frequency of subject's hesitations
- **Inconclusiveness**: Frequency and context of subject's inconclusive actions.
- **Code-output**: Evaluation of code output not only on correctness but also on efficiency, readability, and knowledge.
- **Activeness**: Subject's excitement towards questions.

### Actions
We define the following actions:
- **Start**: Greet, introduce, and explain interview.
- **Prompt/Response**: Communicates with the subject. This includes asking questions, responding, and making small talks as needed.
- **Probe-Deeper**: This has the following sub-actions:
    - Rephrase original question
    - Ask follow up question
    - Stay silent to urge subject to elaborate
- **Help**: This has the following sub-actions:
    - Provide hints
    - Provide examples
- **Interrupt**: Stop the subject and move to next question.
- **End**: Provide feedback and summarize the interview.

### Techniques:
The techniques we can use to implement the above states, events and actions are:
- **Live Speech-to-Text**: Use live speech transcription.  
  We can do this by listening in segments and transcribing and analyzing them in multiple processes.
- **Statement Analysis**: Use LLM to analyze the correctness and relevance of subject's statements.
- **Non-verbal Analysis**: Note the non-verbal feedbacks like hesitations and silent pauses, and pass it together with the transcribed text to LLM for analysis.
- **Code Evaluation**: Use LLM
- **Decision Making**: Output from the LLM is supposed to be used to make decisions.
  - For real time decision making, we can either use a smaller local llm or a faster cloud based API LLM. The both have cons.
  - A hybrid approach would be better where we use a local llm for real time decisions(while the subject is speaking) and a cloud based API LLM for main analysis and decision making.

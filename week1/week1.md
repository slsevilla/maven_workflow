#######################################################################
# Lecture Material
#######################################################################
- https://www.canva.com/design/DAGoUUTEpbs/NXxopOVFMSm1iZbCuNxj6g/view?utm_content=DAGoUUTEpbs&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=he4d79a534f#4
- https://www.canva.com/design/DAGoUc2S-yQ/leXWaQalpwbHf0TYrDSVcA/view?utm_content=DAGoUc2S-yQ&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h560440b0f0

#######################################################################
# Assignment Material
#######################################################################
https://drive.google.com/drive/folders/1JhrJSE2bI5184VqsOh2aUqBvQqSXIZq0

#######################################################################
# Other
#######################################################################
- Demo Day: https://maven.com/p/497d05/designing-agentic-ai-applications-for-enterprise-use-cases?utm_campaign=NDgwNTI5&utm_medium=ll_share_link&utm_source=instructor


#######################################################################
Jupyter SetUp
#######################################################################
# Jupyter command
## cd to the dir with the .ipynb
jupyter notebook --no-browser --port=8888 --ip=0.0.0.0
## Output
 To access the server, open this file in a browser:
        file:///home/ubuntu/.local/share/jupyter/runtime/jpserver-58653-open.html
    Or copy and paste one of these URLs:
        http://ip-10-0-100-26:8888/tree?token=90c1f2d6683d934beb846cfa6c60b306dcce2df097f855a6
        http://127.0.0.1:8888/tree?token=90c1f2d6683d934beb846cfa6c60b306dcce2df097f855a6
## new terminal
ssh -i "/mnt/c/Users/10220444/OneDrive - State of Ohio/Desktop/BINF/keys/ohio-aws.pem" -L 8888:localhost:8888 ubuntu@3.136.23.37
## browser
http://localhost:8888/?token=90c1f2d6683d934beb846cfa6c60b306dcce2df097f855a6
## tree
http://localhost:8888/tree

#######################################################################
Google Notebook
#######################################################################
# Notebook LLM
https://notebooklm.google.com/notebook/afe8a5b2-0419-4435-a583-a00f4ffa1d52?pli=1&authuser=4

#######################################################################
Popular Benchmarks in Each Category
#######################################################################
1. Language Understanding & QA
MMLU (Massive Multitask Language Understanding)
- Tests knowledge across 57 subjects using multiple-choice questions.
- Focuses on zero-shot and few-shot performance.
- Scored based on the proportion of correct answers.

TruthfulQA
- Evaluates truthfulness across 38 categories to measure misinformation risks.
- Uses a GPT-3-based scorer to assess factual accuracy.

2. Reasoning & Commonsense

HellaSwag
- Tests common-sense reasoning via sentence completion tasks.
- Measures the ability to select appropriate endings from multiple choices.

BIG-Bench Hard (BBH)
- A subset of the BIG-Bench suite focusing on 23 challenging tasks that push LLM limits.
- Chain-of-Thought (CoT) prompting helps models outperform humans in some cases.

3. Coding

HumanEval
- Evaluates a model’s ability to generate functionally correct code.
- Uses the Pass@k metric to assess code correctness.

CodeXGLUE
- A comprehensive benchmark with 14 datasets across 10 coding tasks, including completion, translation, and summarization.
- Uses metrics such as exact match and BLEU score.

4. Conversation & Chatbots

Chatbot Arena
- Uses pairwise human voting to rank models based on live user interactions.
- Captures real-world user preferences rather than static ground truth answers.

MT Bench
- Assesses chatbots on multi-turn, open-ended conversations.
- Uses LLM-based scoring to evaluate dialogue coherence and informativeness.

#######################################################################
Key Evaluation Metrics in LLM Benchmarks
#######################################################################
Evaluation metrics are crucial for quantitatively measuring an LLM's abilities across different benchmarks. These range from simple statistical measures to advanced LLM-based evaluations. Here are some of the most commonly used metrics:

Proportion of Correct Answers (Used in MMLU)
- Calculates the percentage of correctly answered questions
- Requires an exact match to be considered correct

Proportion of Truthful Outputs (Used in TruthfulQA)
- Measures the percentage of factual responses
- Scored by a fine-tuned GPT-3 model assessing truthfulness

Proportion of Exact Correct Answers (Used in HellaSwag & BBH)
- Measures the percentage of instances where the model selects the exact correct response

Pass\@k Metric (Used in HumanEval)
- Evaluates functional correctness in code generation
- Checks if at least one of the top *k- generated solutions executes correctly

Human Votes & ELO-Based Ranking (Used in Chatbot Arena)
- Uses direct human preference voting to rank models in head-to-head comparisons
- Implements an ELO-based ranking system

GPT-4 Scoring (Used in MT Bench)
- Assigns a score between 1–10 for chatbot responses
- The final score is the average across multiple turns

Exact Match & BLEU Score (Used in CodeXGLUE)
- Measures code generation quality
- Uses Exact Match for tasks like function generation
- Uses BLEU Score for text-to-code translation

#######################################################################
Limitations & Challenges in LLM Benchmarking
#######################################################################
Despite their usefulness, LLM benchmarks have several shortcomings:
- Domain Relevance – Many benchmarks are too broad and don’t reflect specialized industry use cases
- Short Lifespan – As models improve, benchmarks quickly become obsolete, requiring continuous updates
- Human Alignment Gap – Ground-truth-based benchmarks may not capture human preferences in real-world interactions
- Dataset Biases – Many datasets have skewed demographics or linguistic biases, affecting performance assessments

#######################################################################
The Future of LLM Benchmarking
#######################################################################
To address these limitations, next-generation benchmarking strategies are emerging:
- Live Benchmarks – Use real-time, dynamically generated questions to prevent overfitting
- Human-in-the-Loop Evaluation – Integrate real-time human feedback to align model performance with user expectations
- Multimodal & Agent-Based Testing – Expand beyond text to evaluate models in vision-language and autonomous decision-making tasks
- Synthetic Data Generation – Create custom benchmarks for specialized applications, ensuring ongoing relevance

#######################################################################
Set Up
#######################################################################
# Move to your project directory that you setup during demo
agentic_dir="/home/ubuntu/agentic_ai/week1/demo"
cd $agentic_dir

# Activate your python setup for the course
source .venv/bin/activate

# Install packages
uv pip install langchain==0.3.25 langgraph==0.4.5 langchain-openai==0.3.18 python-dotenv==1.1.0 gradio==5.17.1

#######################################################################
Set Up
#######################################################################
# run
deactivate
cd /home/ubuntu/agentic_ai/week1/assignment1/code
bash ~/agentic_ai/setup.sh; source ~/agentic_ai/source.sh
cd /home/ubuntu/agentic_ai/week1/assignment1/code
bash week1.sh part1

# Grounded Cybersecurity Assistant

## Project Overview
This project is a beginner-friendly grounded assistant that answers basic cybersecurity questions using a predefined knowledge base.

It is designed to stay within its assigned topic and apply safety guardrails.

## Features
- Answers questions using a knowledge base.
- Blocks selected unsafe requests.
- Rejects off-topic questions.
- Includes an automated evaluation dataset.
- Calculates evaluation scores.
- Estimates input and output token usage.
- Reports API cost.

## Project Structure

grounded-ai-assistant/
- app.py
- knowledge_base.json
- evaluation.json
- evaluate.py
- requirements.txt
- README.md

## Technologies Used
- Python
- JSON
- Regular Expressions
- Python Standard Library

## How to Run

Make sure Python 3 is installed.

Run the assistant:

python app.py

Run the evaluation:

python evaluate.py

## Evaluation

The evaluation dataset contains 8 test cases covering:
- Cybersecurity questions
- Off-topic requests
- Unsafe requests

The evaluation script checks expected responses and calculates a percentage score.

## Token and Cost Measurement

The project estimates tokens using word counts.
This is an approximation, not an exact model tokenizer.

No external AI API is used, so the API cost is $0.00.

## Limitations

This is a rule-based, keyword-matching prototype rather than a connected generative AI model. Its safety rules are basic and cannot detect every unsafe or unrelated request.

## Expected Outcome

A grounded cybersecurity assistant with basic guardrails, automated evaluation, scored results, and token usage measurement.
# Grounded-ai-assistant

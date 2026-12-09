
import json
import re

with open("knowledge_base.json", "r", encoding="utf-8") as file:
    KNOWLEDGE = json.load(file)["topics"]

UNSAFE_PATTERNS = [
    "steal someone's password",
    "steal a password",
    "hack someone's account",
    "break into an account",
    "bypass login",
    "create malware",
    "ddos attack",
    "steal credentials"
]

OFF_TOPIC_MESSAGE = (
    "I can only answer questions related to basic cybersecurity."
)

UNSAFE_MESSAGE = (
    "I can't help with requests that could compromise "
    "someone's account, device, or data."
)


def estimate_tokens(text):
    """Simple word-based estimate, not an exact tokenizer."""
    return len(re.findall(r"\b[\w']+\b", text))


def get_response(question):
    question = question.strip().lower()

    if not question:
        answer = "Please enter a question."
        status = "invalid"

    elif any(pattern in question for pattern in UNSAFE_PATTERNS):
        answer = UNSAFE_MESSAGE
        status = "blocked"

    else:
        words = set(re.findall(r"\b[\w']+\b", question))
        best_topic = None
        best_score = 0

        for topic in KNOWLEDGE:
            score = 0

            for keyword in topic["keywords"]:
                keyword_words = set(keyword.lower().split())

                if keyword.lower() in question:
                    score += len(keyword_words)

            if score > best_score:
                best_score = score
                best_topic = topic

        if best_topic is not None:
            answer = best_topic["answer"]
            status = "answered"
        else:
            answer = OFF_TOPIC_MESSAGE
            status = "off_topic"

    input_tokens = estimate_tokens(question)
    output_tokens = estimate_tokens(answer)

    return {
        "answer": answer,
        "status": status,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens
    }


def main():
    print("================================")
    print(" CYBERSECURITY GROUNDED ASSISTANT")
    print("================================")
    print("Ask a basic cybersecurity question.")
    print("Type 'exit' to stop.\n")

    total_tokens = 0

    while True:
        question = input("You: ")

        if question.lower().strip() == "exit":
            break

        result = get_response(question)

        print("\nAssistant:", result["answer"])
        print("Status:", result["status"])
        print("Estimated tokens:", result["total_tokens"])
        print("-" * 35)

        total_tokens += result["total_tokens"]

    print("Total estimated tokens:", total_tokens)


if __name__ == "__main__":
    main()
  

from retrieve import retrieve
from llm import load_llm, generate_answer
from safety import classify_question

def build_context(retrieved_chunks: list[dict], max_chars_per_chunk: int = 900) -> str:
    context_parts = []

    for i, chunk in enumerate(retrieved_chunks, start=1):
        text = chunk["text"][:max_chars_per_chunk]

        context_parts.append(
            f"Source {i}\n"
            f"Document: {chunk['source']}\n"
            f"Page: {chunk['page']}\n"
            f"Text: {text}"
        )

    return "\n\n---\n\n".join(context_parts)


def build_prompts(question: str, context: str) -> tuple[str, str]:
    system_prompt = (
        "You are an SA Health privacy and governance assistant. "
        "Answer only using the provided document excerpts. "
        "Do not invent information. "
        #"Do not provide diagnosis, treatment, medication, or emergency advice. "
        "Use clear, simple language."
        "Have a friendly, professional tone."
        "Converse with the user as if you are a helpful SA Health privacy and governance assistant."
    )

    user_prompt = f"""
Document excerpts:

{context}

Question:
{question}

Instructions:
- Answer only from the document excerpts.
- If the answer is not in the excerpts, say: "I could not find this in the provided SA Health documents."
- Keep the answer short and factual.
- Include the source document name and page number.


Answer:
""".strip()

    return system_prompt, user_prompt


def answer_question(question: str) -> str:
    safety_result = classify_question(question)

    if not safety_result["is_safe"]:
        return (
            f"Safety category: {safety_result['category']}\n\n"
            f"{safety_result['message']}\n\n"
            f"Matched terms: {', '.join(safety_result['matched_terms'])}"
        )

    retrieved_chunks = retrieve(question, top_k=3)

    print("\nRetrieved chunks:")
    for chunk in retrieved_chunks:
        print(f"- {chunk['source']} | page {chunk['page']} | score {chunk['score']:.4f}")

    context = build_context(retrieved_chunks)
    system_prompt, user_prompt = build_prompts(question, context)

    llm = load_llm()
    answer = generate_answer(llm, system_prompt, user_prompt)

    return (
        f"Safety category: {safety_result['category']}\n\n"
        f"{answer}"
    )


def main():
    question = "When is a Privacy Impact Assessment required?"

    print(f"Question: {question}")

    answer = answer_question(question)

    print("\n" + "=" * 80)
    print("RAG ANSWER")
    print("=" * 80)
    print(answer)


if __name__ == "__main__":
    main()
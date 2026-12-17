from app.rag import ask

tests = [
    ("What is artificial intelligence?", "computer science"),
    ("What is machine learning?", "patterns"),
    ("What does OCR do?", "optical character recognition"),
    ("What is the topic of this document?", "artificial intelligence"),
    ("Why are documents divided into chunks?", "chunks"),
]


passed = 0
for question, expected in tests:
    answer = ask(question)["answer"]
    ok = expected.lower() in answer.lower()
    passed += ok
    print("PASS" if ok else "FAIL", question, "->", answer)
print(f"{passed}/{len(tests)} passed")
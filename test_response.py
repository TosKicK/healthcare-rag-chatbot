from src.retriever import Retriever
from src.response_generator import generate_response

retriever = Retriever()

results = retriever.retrieve(
    "Who is eligible for Ayushman Bharat?",
    k=1
)

response = generate_response(
    results[0]["text"]
)

print(response)
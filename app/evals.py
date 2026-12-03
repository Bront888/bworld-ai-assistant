# 5 evals to prove the RAG doesn't hallucinate
EVALS = [
    {"q": "Do you have a blackout curtains?", "Must contain": "Blackout curtains"},
    {"q": "How much are throw pillows?", "Must contain": "8000"},
    {"q": "Do you have sufas?", "Must contain": "don't have"},
    {"q": "What bedding do you have under 50000?", "Must contain": "Bedding"},
    {"q": "Do you have towels?", "Must contain": "Towel"}
]
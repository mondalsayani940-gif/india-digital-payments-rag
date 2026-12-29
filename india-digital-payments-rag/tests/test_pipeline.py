from src.generation.generator import generate_answer

def test_generation_falls_back_when_no_evidence():
    answer = generate_answer("UPI failed", [])
    assert "could not find relevant" in answer.lower()

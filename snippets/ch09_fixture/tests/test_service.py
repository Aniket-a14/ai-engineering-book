from app.service import answer

def test_answer():
    assert answer("hello") == "Reply to: hello"

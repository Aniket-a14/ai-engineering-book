import pytest

def reply(question, context):
    return "I do not know from the supplied notes." if not context else f"Answer from notes: {context}"

@pytest.mark.parametrize("context,expected", [
    ("", "I do not know from the supplied notes."),
    ("The lab opens at nine.", "Answer from notes: The lab opens at nine."),
])
def test_answer_stays_inside_evidence(context, expected):
    assert reply("When does the lab open?", context) == expected

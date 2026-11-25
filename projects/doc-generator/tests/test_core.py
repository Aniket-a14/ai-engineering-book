from doc_generator import generate, markdown

def test_mock_builds_source_linked_requirement():
    result = generate("The report must be exported as PDF.")
    assert result["status"] == "ready"
    assert result["items"][0]["source"]
    assert "Source:" in markdown(result)

def test_empty_brief_requests_clarification():
    assert generate(" ")["status"] == "clarify"

def test_bad_model_output_fails_closed_after_one_retry():
    class Bad:
        calls = 0
        def extract(self, brief, error=None):
            self.calls += 1
            return [{"id": "R1", "statement": "short", "priority": "urgent", "source": ""}]
    model = Bad()
    assert generate("A useful brief", model)["status"] == "invalid"
    assert model.calls == 2


def test_empty_model_list_is_not_success():
    class Empty:
        def extract(self, brief, error=None):
            return []
    assert generate("A useful brief", Empty())["status"] == "invalid"

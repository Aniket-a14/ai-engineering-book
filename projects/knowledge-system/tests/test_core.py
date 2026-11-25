from knowledge_system.core import answer, connect, ingest, search

def test_hybrid_search_cites_source_and_abstains(tmp_path):
    db = connect(tmp_path / "kb.sqlite")
    ingest(db, {"policy#1": "Project files remain for ninety days after closure."})
    hits = search(db, "How long are project files kept?")
    text, citations = answer("How long are project files kept?", hits)
    assert "policy#1" in text and citations == ["policy#1"]
    assert answer("What is the moon made of?", search(db, "moon cheese"))[0].startswith("I do not know")

def test_reingest_replaces_and_deletes_searchable_content(tmp_path):
    db = connect(tmp_path / "kb.sqlite")
    ingest(db, {"doc#1": "Keep files for 90 days."})
    ingest(db, {"doc#1": "Keep files for 30 days."})
    assert "30 days" in search(db, "30 days")[0][1]
    db.execute("DELETE FROM chunks WHERE id=?", ("doc#1",))
    db.commit()
    assert search(db, "30 days") == []


def test_access_scope_filters_before_retrieval(tmp_path):
    db = connect(tmp_path / "kb.sqlite")
    ingest(db, {"secret#1": "Payroll closes on Friday."}, scope="team-a")
    assert search(db, "Payroll Friday") == []
    assert search(db, "Payroll Friday", scope="team-a")[0][0] == "secret#1"
    assert db.execute("SELECT revision, access_scope FROM chunks").fetchone() == ("1", "team-a")

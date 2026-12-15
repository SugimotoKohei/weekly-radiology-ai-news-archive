from dataclasses import replace

import pytest

from src import pipeline
from src.newsletter_generator import DEFAULT_TEMPLATE_PATH, NewsletterGenerator, NewsletterTemplate
from src.pubmed_client import PubMedClient, PubMedPaper


def _paper(pmid, title):
    return PubMedPaper(pmid, title, "", "Test Journal", None, None, [], 0, [],
                       "https://example.invalid/not-pubmed")


def _generated(*headings):
    return "\n".join([
        "## 今週の Top Picks", "", *headings, "- 成果: 日本語の本文",
        "", "## 総括・編集後記", "", "今週のまとめ。",
    ])


def _generator():
    return NewsletterGenerator("test", NewsletterTemplate.from_file(DEFAULT_TEMPLATE_PATH))


def test_replay_issue_52_through_pipeline_and_render_email(monkeypatch, tmp_path):
    titles = {
        "43181014": "Renal mass classification",
        "43181631": "Neck abscess detection",
        "43181334": "Epicardial adipose tissue quantification",
        "43180407": "Routine knee MRI for adolescent age estimation",
        "43182273": "Headache subtype classification with synthetic 7 Tesla MRI",
    }
    # Reproduce the five headings from #52 even if the public archive is later fixed.
    generated = _generated(*(
        f"### Abstract Supplement: Biomarkers. (PMID: [{pmid}](https://pubmed.ncbi.nlm.nih.gov/{pmid}/))"
        for pmid in titles
    ))
    papers = [_paper(pmid, title) for pmid, title in titles.items()]
    monkeypatch.setattr(PubMedClient, "get_recent_papers", lambda *a, **k: papers)
    monkeypatch.setattr(NewsletterGenerator, "_invoke", lambda *a: generated)
    monkeypatch.setattr(pipeline, "_issues_dir", lambda: tmp_path)
    monkeypatch.setenv("GEMINI_API_KEY", "test")
    monkeypatch.setenv("BUTTONDOWN_API_KEY", "test")
    monkeypatch.setenv("BUTTONDOWN_STATUS", "draft")
    monkeypatch.setenv("SUMMARY_IMAGE_ENABLED", "false")
    monkeypatch.setenv("EMAIL_BODY_FORMAT", "html")
    delivered_to_stub = []

    class OfflineButtondown:
        def __init__(self, api_key):
            assert api_key == "test"

        def send_email(self, **kwargs):
            delivered_to_stub.append(kwargs)
            return {}

    monkeypatch.setattr(pipeline, "ButtondownClient", OfflineButtondown)
    pipeline.run_pipeline()
    assert len(delivered_to_stub) == 1
    assert delivered_to_stub[0]["status"] == "draft"
    html = delivered_to_stub[0]["body"]
    saved, = tmp_path.glob("*.md")
    result = saved.read_text(encoding="utf-8")
    assert "Abstract Supplement: Biomarkers." not in result
    assert "Abstract Supplement: Biomarkers." not in html
    assert "日本語の本文" in result
    headings = [line for line in result.splitlines() if line.startswith("### ")]
    assert len(headings) == 5
    for line, (pmid, title) in zip(headings, titles.items()):
        url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        assert line == f"### {title} (PMID: [{pmid}]({url}))"
        assert title in html and url in html


@pytest.mark.parametrize("heading", [
    "### Wrong title (PMID: [43142433](https://pubmed.ncbi.nlm.nih.gov/43124233/))",
    "### Wrong title (PMID: 43142433) ([PubMed](https://example.invalid/bad))",
    "### Wrong title (PMID: 43142433)",
    "### PMID: 43142433",
])
def test_issue_51_wrong_url_and_legacy_formats(heading, monkeypatch):
    gen = _generator()
    monkeypatch.setattr(gen, "_invoke", lambda *a: _generated(heading))
    result = gen.generate([_paper("43142433", "PubMed source title")], "2026-12-15")
    assert "### PubMed source title (PMID: [43142433](https://pubmed.ncbi.nlm.nih.gov/43142433/))" in result
    assert "43124233" not in result and "example.invalid" not in result
    assert "日本語の本文" in result


@pytest.mark.parametrize("headings", [
    ("### PMID: 999",),
    ("### PMID: 42", "### PMID: 42"),
    ("### No PMID",),
    (),
    ("### Wrong (PMID: 42) (PMID: 43)",),
])
def test_bad_selection_retries_then_uses_only_source_records(headings, monkeypatch):
    gen = _generator()
    attempts = []

    def invoke(payload):
        attempts.append(payload)
        return _generated(*headings)

    monkeypatch.setattr(gen, "_invoke", invoke)
    result = gen.generate([_paper("42", "One verified paper"), _paper("43", "Another verified paper")],
                          "2026-12-15", max_retries=1)
    assert len(attempts) == 2
    assert "Fallback Mode" in result
    assert result.count("https://pubmed.ncbi.nlm.nih.gov/42/") == 1
    assert result.count("https://pubmed.ncbi.nlm.nih.gov/43/") == 1
    assert "### PMID:" not in result and "example.invalid" not in result


def test_conflicting_pubmed_records_stop_before_generation(monkeypatch):
    gen = _generator()
    monkeypatch.setattr(gen, "_invoke", lambda *a: pytest.fail("must not invoke Gemini"))
    paper = _paper("42", "First title")
    with pytest.raises(ValueError, match="Conflicting PubMed records"):
        gen.generate([paper, replace(paper, title="Conflicting title")], "2026-12-15")


def test_mixed_xml_title_keeps_inline_content():
    from xml.etree import ElementTree as ET

    xml = ET.fromstring(
        "<PubmedArticle><MedlineCitation><PMID>42</PMID><Article>"
        "<ArticleTitle>Clinical T<sub>2</sub> MRI &amp; CT</ArticleTitle>"
        "</Article></MedlineCitation></PubmedArticle>"
    )
    paper = PubMedClient()._parse_article(xml)
    assert paper is not None
    assert paper.pmid == "42"
    assert paper.title == "Clinical T2 MRI & CT"

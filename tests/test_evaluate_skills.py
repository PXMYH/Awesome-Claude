"""Tests for evaluate_skills.py"""

import pytest
from unittest.mock import patch, MagicMock
import json
import sys
from pathlib import Path

# Add scripts to path
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

import requests

import evaluate_skills
from evaluate_skills import parse_evaluation_response, EVALUATION_PROMPT


class TestParseEvaluationResponse:
    """Tests for parse_evaluation_response function."""

    def test_parses_valid_json_response(self):
        response = {
            "choices": [{
                "message": {
                    "content": json.dumps({
                        "prompt_quality": {"score": 4.5, "reasoning": "Good quality"},
                        "usefulness": {"score": 4.0, "reasoning": "Very useful"},
                        "summary": "A great skill",
                        "tags_suggested": ["api", "rest"]
                    })
                }
            }]
        }

        result = parse_evaluation_response(response)

        assert result["prompt_quality"]["score"] == 4.5
        assert result["usefulness"]["score"] == 4.0
        assert result["summary"] == "A great skill"
        assert "api" in result["tags_suggested"]

    def test_handles_markdown_code_block(self):
        response = {
            "choices": [{
                "message": {
                    "content": "```json\n{\"prompt_quality\": {\"score\": 4.0, \"reasoning\": \"test\"}, \"usefulness\": {\"score\": 3.5, \"reasoning\": \"test\"}, \"summary\": \"test\", \"tags_suggested\": []}\n```"
                }
            }]
        }

        result = parse_evaluation_response(response)
        assert result["prompt_quality"]["score"] == 4.0

    def test_returns_default_on_invalid_json(self):
        response = {
            "choices": [{
                "message": {
                    "content": "This is not JSON"
                }
            }]
        }

        result = parse_evaluation_response(response)

        assert result["prompt_quality"]["score"] == 3.0
        assert result["usefulness"]["score"] == 3.0
        assert "Unable to evaluate" in result["prompt_quality"]["reasoning"]

    def test_returns_default_on_missing_keys(self):
        response = {}

        result = parse_evaluation_response(response)

        assert result["prompt_quality"]["score"] == 3.0
        assert result["summary"] == "Evaluation failed"


class TestEvaluationPrompt:
    """Tests for the evaluation prompt template."""

    def test_prompt_contains_placeholders(self):
        assert "{skill_name}" in EVALUATION_PROMPT
        assert "{category}" in EVALUATION_PROMPT
        assert "{skill_content}" in EVALUATION_PROMPT

    def test_prompt_requests_json_format(self):
        assert "JSON" in EVALUATION_PROMPT or "json" in EVALUATION_PROMPT

    def test_prompt_includes_scoring_criteria(self):
        assert "Prompt Quality" in EVALUATION_PROMPT
        assert "Usefulness" in EVALUATION_PROMPT
        assert "1-5" in EVALUATION_PROMPT


class TestMainStopsNewEvaluations:
    """main() must end in bounded time: the GitHub job limit is 360 minutes."""

    GOOD_RESPONSE = {
        "choices": [{
            "message": {
                "content": json.dumps({
                    "prompt_quality": {"score": 4.0, "reasoning": "ok"},
                    "usefulness": {"score": 4.0, "reasoning": "ok"},
                    "summary": "Fine",
                    "tags_suggested": [],
                })
            }
        }]
    }

    def run_main(self, monkeypatch, tmp_path, call_openrouter):
        skills = [
            {"id": f"skill-{i}", "name": f"Skill {i}", "category_display": "Test", "raw_content": "x"}
            for i in range(20)
        ]
        (tmp_path / "raw_skills.json").write_text(json.dumps(skills))
        monkeypatch.setattr(evaluate_skills, "DATA_DIR", tmp_path)
        monkeypatch.setattr(evaluate_skills, "CACHE_DIR", tmp_path)
        monkeypatch.setattr(evaluate_skills, "call_openrouter", call_openrouter)
        monkeypatch.setattr(evaluate_skills.time, "sleep", lambda seconds: None)

        evaluate_skills.main()

        return json.loads((tmp_path / "evaluations.json").read_text())

    def test_stops_calling_a_model_that_is_down(self, monkeypatch, tmp_path):
        calls = []

        def model_down(prompt):
            calls.append(prompt)
            raise requests.HTTPError("404 Client Error: Not Found")

        evaluations = self.run_main(monkeypatch, tmp_path, model_down)

        assert len(calls) == evaluate_skills.EVALUATION_MAX_FAILURES_IN_A_ROW
        assert len(evaluations) == len(calls)
        assert all(e["summary"] == "Evaluation failed" for e in evaluations.values())
        assert "404 Client Error" in evaluations["skill-0"]["prompt_quality"]["reasoning"]

    def test_starts_no_evaluation_after_the_time_budget(self, monkeypatch, tmp_path):
        calls = []
        monkeypatch.setattr(evaluate_skills, "EVALUATION_TIME_BUDGET_MINUTES", -1)

        evaluations = self.run_main(monkeypatch, tmp_path, lambda prompt: calls.append(prompt))

        assert calls == []
        assert evaluations == {}

    def test_one_failure_does_not_stop_a_working_model(self, monkeypatch, tmp_path):
        calls = []

        def fails_once(prompt):
            calls.append(prompt)
            if len(calls) == 3:
                raise requests.HTTPError("502 Server Error: Bad Gateway")
            return self.GOOD_RESPONSE

        evaluations = self.run_main(monkeypatch, tmp_path, fails_once)

        assert len(calls) == 20
        assert len(evaluations) == 20
        assert sum(e["summary"] == "Evaluation failed" for e in evaluations.values()) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

import pytest
import json
from unittest.mock import patch, MagicMock
from backend.agents.executor import execute_query
from backend.models.schemas import VerifiedClaim

@patch("backend.tools.gemini_client.get_client")
def test_executor_with_verified_claims(mock_get_client):
    """Test execution with clear, verified information"""
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.text = json.dumps({
        "answer": "The sky is blue during a clear day.",
        "summary": "Verified sources confirm the sky is blue.",
        "confidence": 0.99
    })
    mock_client.models.generate_content.return_value = mock_response
    mock_get_client.return_value = mock_client

    query = "What color is the sky?"
    claims = [
        VerifiedClaim(
            claim="The sky is blue during a clear day.",
            status="verified",
            confidence=0.99,
            sources=["http://science.com"]
        )
    ]
    
    result = execute_query(query, claims)
    
    assert "blue" in result.answer.lower()
    assert result.confidence >= 0.8
    assert len(result.summary) > 0

@patch("backend.tools.gemini_client.get_client")
def test_executor_with_contradicted_claims(mock_get_client):
    """Test execution when claims contradict each other"""
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.text = json.dumps({
        "answer": "Pluto is considered a dwarf planet.",
        "summary": "Sources conflict on Pluto's status, but the verified claim identifies it as a dwarf planet.",
        "confidence": 0.8
    })
    mock_client.models.generate_content.return_value = mock_response
    mock_get_client.return_value = mock_client

    query = "Is Pluto a major planet?"
    claims = [
        VerifiedClaim(
            claim="Pluto is considered a dwarf planet by the IAU.",
            status="verified",
            confidence=0.95,
            sources=["http://nasa.gov"]
        ),
        VerifiedClaim(
            claim="Pluto is the 9th major planet in the solar system.",
            status="contradicted",
            confidence=0.1,
            sources=["http://old-textbook.com"]
        )
    ]
    
    result = execute_query(query, claims)
    
    # The executor should rely on the verified claim
    answer_lower = result.answer.lower()
    assert "dwarf planet" in answer_lower
    # Should flag the contradiction somehow
    assert "conflict" in result.summary.lower() or "contradict" in result.summary.lower()

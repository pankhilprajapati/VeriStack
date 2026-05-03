import pytest
import json
from unittest.mock import patch, MagicMock
from backend.agents.planner import plan_query

@patch("backend.tools.gemini_client.get_client")
def test_planner_qa_classification(mock_get_client):
    """Test that factual questions are classified as QA"""
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.text = json.dumps({
        "type": "qa",
        "steps": ["retrieve", "extract", "verify", "generate"]
    })
    mock_client.models.generate_content.return_value = mock_response
    mock_get_client.return_value = mock_client

    query = "What is the capital of France?"
    result = plan_query(query)
    
    assert result.type == "qa"
    assert result.steps == ["retrieve", "extract", "verify", "generate"]
    
    # Ensure the LLM was actually called
    mock_client.models.generate_content.assert_called_once()

@patch("backend.tools.gemini_client.get_client")
def test_planner_research_classification(mock_get_client):
    """Test that broad topics are classified as research"""
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.text = json.dumps({
        "type": "research",
        "steps": ["retrieve", "extract", "verify", "generate"]
    })
    mock_client.models.generate_content.return_value = mock_response
    mock_get_client.return_value = mock_client

    query = "Analyze the impact of quantum computing on modern cryptography."
    result = plan_query(query)
    
    assert result.type == "research"
    assert result.steps == ["retrieve", "extract", "verify", "generate"]
    mock_client.models.generate_content.assert_called_once()

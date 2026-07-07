import pytest
from click.testing import CliRunner
from inventory.cli import cli

@pytest.fixture
def runner():
    return CliRunner()

@patch("inventory.cli.requests.get")
def test_list_items(mock_get, runner):
    
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [
        {"id": 1, "name": "Mock Product", "price": 10.0, "stock": 5}
    ]
    result = runner.invoke(cli,["list-items"])
    assert result.exit_code == 0
    assert "Mock Product" in result.output
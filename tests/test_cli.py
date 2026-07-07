import pytest
from click.testing import CliRunner
from inventory.cli import cli

@pytest.fixture
def runner():
    return CliRunner()

def test_list_items(runner):
    result = runner.invoke(cli,["list_items"])
    assert result.exit_code == 0
    assert "id" in result.output or "[]" in result.output
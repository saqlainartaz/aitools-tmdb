from project import menu_items
from project import router
from project import check_api_keys
from src import environ_loader
import pytest


def test_print():

    """
    Tests whether `menu_items()` returns the main menu in the exact expected format.
    """

    assert menu_items() ==        """
+---------------- MENU -------------------+
-------------------------------------------
|          1. Movies Portal               |
|          2. AI Chat                     |
|          3. Writer AI                   |
|          4. Check API keys              |
|          5. Exit                        |
+-----------------------------------------+
"""


def test_router_exit():
    """
    Tests that selecting option '5' exits the program with SystemExit.
    """
    with pytest.raises(SystemExit):
        router("5")


def test_check_api_keys():
    """
    Tests that missing API keys are  identified after loading a non-existent file.
    """

    environ_loader.load_env(".random")
    assert check_api_keys() == ["TMDB_API_KEY", "GROQ_API_KEY"]

import pytest

@pytest.fixture()
def db(request):

    database = Database()
    database.connect()          # SETUP
    yield database              # PROVIDE TO TEST

    database.close()            # TEARDOWN
"""
@pytest.fixture(autouse=True)
def log_test_name(request):
    print(f"\n[START TEST] {request.node.name}")
    yield
    print(f"[END TEST] {request.node.name}")"""


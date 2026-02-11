def test_add_user(db):
    db.add_user("Alice")
    assert db.get_users() == ["Alice"]


def test_multiple_users(db):
    db.add_user("Alice")
    db.add_user("Bob")
    assert len(db.get_users()) == 2


def test_db_is_connected(db):
    assert db.connected is True
import sqlite3

import pytest

from agent import db


def test_restore_rejects_rebooked_room(tmp_path):
    path = str(tmp_path / "test.db")
    conn = sqlite3.connect(path)
    conn.executescript("""
        CREATE TABLE reservations(id INTEGER PRIMARY KEY, room_id TEXT, status TEXT,
                                  check_in TEXT, check_out TEXT);
        INSERT INTO reservations VALUES (1,'101','cancelled','2027-01-01','2027-01-03');
        INSERT INTO reservations VALUES (2,'101','paid','2027-01-02','2027-01-04');
        INSERT INTO reservations VALUES (3,'101','cancelled','2027-01-04','2027-01-05');
    """)
    conn.close()
    with pytest.raises(db.SoldOutError):
        db.update_reservation_status(1, "paid", path)
    assert db.update_reservation_status(3, "paid", path)

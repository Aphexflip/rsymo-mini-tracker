import os
import tempfile
from pathlib import Path
import pytest
from rsymo_mini_tracker import (
    add_task, list_tasks, mark_done, delete_task, TrackerError, default_path
)


@pytest.fixture
def tmp_file(tmp_path, monkeypatch):
    f = tmp_path / "test.json"
    monkeypatch.setenv("RSYMO_TRACKER_FILE", str(f))
    return f


def test_add_and_list(tmp_file):
    add_task(tmp_file, "first")
    add_task(tmp_file, "second")
    tasks = list_tasks(tmp_file)
    assert len(tasks) == 2
    assert tasks[0]["text"] == "first"
    assert tasks[0]["done"] is False
    assert tasks[1]["id"] == 2


def test_mark_done(tmp_file):
    t = add_task(tmp_file, "do this")
    mark_done(tmp_file, t["id"])
    tasks = list_tasks(tmp_file)
    assert tasks[0]["done"] is True


def test_delete(tmp_file):
    t = add_task(tmp_file, "temp")
    delete_task(tmp_file, t["id"])
    assert list_tasks(tmp_file) == []


def test_delete_missing(tmp_file):
    with pytest.raises(TrackerError):
        delete_task(tmp_file, 999)


def test_ids_not_reused(tmp_file):
    add_task(tmp_file, "a")
    add_task(tmp_file, "b")
    delete_task(tmp_file, 1)
    t = add_task(tmp_file, "c")
    assert t["id"] == 3

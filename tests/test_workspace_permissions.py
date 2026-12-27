import os
import pytest
from pathlib import Path
from constare.workspace import Runs
from constare.model import Host

def test_runs_unwritable_directory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    # Setup a read-only parent directory
    parent = tmp_path / "ro"
    parent.mkdir()
    runs_dir = parent / "constare" / "runs"
    
    # Mock host to point XDG_CACHE_HOME to our read-only parent
    monkeypatch.setenv("XDG_CACHE_HOME", str(parent))
    host = Host(project=tmp_path, home=tmp_path, path=os.environ.get("PATH", ""), env=os.environ, contained=False)
    
    # Make parent read-only
    parent.chmod(0o555)
    
    try:
        with pytest.raises(OSError) as exc:
            with Runs(host, keep=False):
                pass
        assert "Permission denied" in str(exc.value)
    finally:
        parent.chmod(0o755)

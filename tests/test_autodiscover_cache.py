import dbm
import dbm.dumb
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

from exchangelib.autodiscover import cache


class ShelveOpenWithFailoverTest(TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name, "cache_dir", "cache")

    def _open_twice(self):
        for _ in range(2):
            with cache.shelve_open_with_failover(self.file) as db:
                db["key"] = "value"

    def test_backend_with_file_suffixes(self):
        with patch.object(dbm, "_defaultmod", dbm.dumb):
            self._open_twice()

    def test_non_posix(self):
        # A fake 'os' module without the Unix-only functions, as on Windows
        with patch.object(cache, "os", SimpleNamespace(name="nt")):
            self._open_twice()

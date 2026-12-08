"""In-memory rule-based event correlation."""
from collections import deque
from threading import RLock
import time
import uuid

class Engine:
    def __init__(self, window=300, limit=10, clock=time.monotonic):
        self.window, self.limit, self.clock = window, limit, clock
        self.incidents, self.recent = {}, {}
        self.lock = RLock()

    def ingest(self, source, resource, signature, severity="warning"):
        if not all(isinstance(x, str) and 0 < len(x) <= 256 for x in (source, resource, signature)):
            raise ValueError("Invalid event fields")
        if severity not in ("info", "warning", "critical"):
            raise ValueError("Invalid severity")
        with self.lock:
            now = self.clock()
            key = (source, resource, signature)
            q = self.recent.setdefault(key, deque())
            while q and q[0] <= now - self.window:
                q.popleft()
            if len(q) >= self.limit:
                return {"status": "suppressed"}
            q.append(now)
            for i in self.incidents.values():
                if i["key"] == key and i["status"] == "open" and now - i["last_seen"] < self.window:
                    i["count"] += 1
                    i["last_seen"] = now
                    if severity == "critical" or i["severity"] == "info":
                        i["severity"] = severity
                    return {"status": "correlated", "id": i["id"]}
            ident = str(uuid.uuid4())
            self.incidents[ident] = dict(id=ident, key=key, severity=severity, count=1, status="open", last_seen=now)
            return {"status": "created", "id": ident}

    def list(self):
        with self.lock:
            return [dict(i) for i in self.incidents.values()]

    def resolve(self, ident):
        with self.lock:
            if ident not in self.incidents:
                return False
            self.incidents[ident]["status"] = "resolved"
            return True

import datetime
import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from pathlib import Path

BEGIN = "<!-- sakura:gate-v1 -->"
END = "<!-- /sakura:gate-v1 -->"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(obj):
    return hashlib.sha256(encode(obj).encode()).hexdigest()


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="microseconds")


@contextmanager
def writer(root):
    if os.name != "posix":
        yield
        return
    import fcntl
    fd = os.open(root, os.O_RDONLY)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("Another gate action is running") from None
        yield
    finally:
        os.close(fd)


def load_work(root):
    path = root / "WORK.md"
    require(not path.is_symlink(), "Symlinked ledger")
    if not path.exists():
        return "", None
    require(path.is_file() and path.stat().st_size <= 4_000_000, "Invalid ledger")
    text = path.read_bytes().decode()
    if BEGIN not in text and END not in text:
        return text, None
    require(text.count(BEGIN) == text.count(END) == 1 and text.index(BEGIN) < text.index(END),
            "Ambiguous ledger markers")
    block = text.split(BEGIN)[1].split(END)[0].strip()
    require(block.startswith("```json\n") and block.endswith("\n```"), "Incomplete ledger")
    data = json.loads(block[8:-4])
    require(isinstance(data, dict) and data.get("schema") == 1, "Unknown ledger schema")
    require(isinstance(data.get("criteria"), dict) and isinstance(data.get("inputs"), list)
            and isinstance(data.get("issues"), dict) and isinstance(data.get("receipts"), dict)
            and isinstance(data.get("confirmed"), bool) and isinstance(data.get("independent"), bool),
            "Invalid gate fields")
    return text, data


def write_work(root, original, data):
    path = root / "WORK.md"
    block = json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False)
    require(BEGIN not in block and END not in block, "Reserved marker")
    block = BEGIN + "\n```json\n" + block + "\n```\n" + END
    if BEGIN in original:
        updated = original.split(BEGIN)[0] + block + original.split(END)[1]
    else:
        updated = original + ("\n\n" if original else "# WORK\n\n") + block + "\n"
    require(len(updated.encode()) <= 4_000_000, "Archive completed records first")
    lock = root / ".sakura-work.lock"
    with lock.open("x") as handle:
        tmp = None
        try:
            handle.write(str(os.getpid()))
            require(load_work(root)[0] == original, "Concurrent WORK.md change. Reconcile first")
            with tempfile.NamedTemporaryFile(dir=root, delete=False) as out:
                tmp = Path(out.name)
                out.write(updated.encode())
                out.flush()
                os.fsync(out.fileno())
            if path.exists():
                tmp.chmod(path.stat().st_mode & 0o777)
            require(load_work(root)[0] == original, "Concurrent WORK.md change. Reconcile first")
            os.replace(tmp, path)
        finally:
            if tmp:
                tmp.unlink(missing_ok=True)
            lock.unlink(missing_ok=True)
    return updated

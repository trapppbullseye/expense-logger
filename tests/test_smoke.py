"""Smoke checks — no network, no fixtures."""
import subprocess, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTRY = os.path.join(ROOT, 'app.py')

def test_entry_exists():
    assert os.path.exists(ENTRY)

def test_compiles():
    r = subprocess.run([sys.executable, '-m', 'py_compile', ENTRY],
                       capture_output=True)
    assert r.returncode == 0, r.stderr.decode()[:400]

if __name__ == '__main__':
    test_entry_exists(); test_compiles(); print('ok')

# Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError` | venv not active | `source .venv/bin/activate` |
| exit code 1 | bad input | run with `--verbose` to see the parsed args |
| exit code 2 | missing dependency | `pip install -r requirements.txt` |

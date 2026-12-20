# Running on a schedule

```
*/30 * * * * cd /opt/expense-logger && .venv/bin/python app.py >> logs/run.log 2>&1
```

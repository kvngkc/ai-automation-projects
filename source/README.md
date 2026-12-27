# Source and tests

- `code/`: the instructions given to the AI (`.txt`) and the checks (`.js`), numbered by project
- `build.py`: puts them together into the `workflow.json` files
- `cases.py`, `test.py`, `brk.py`: the made-up cases, the tests, and the attempts to break them
- `results/`: every answer from the latest run
- `01-…` and `02-…`: the same for the first two projects, which were built separately
- `readme.py`: writes the project pages from the results

To run the tests you need a local n8n on port 5678 with two Header Auth credentials called "Phone key" and "AI key", and an AI server that speaks the OpenAI format on port 8088. Set `N8N_EMAIL`, `N8N_PASSWORD` and `WEBHOOK_KEY`, then:

```
python3 -c "from run import *; load()"
python3 test.py 03 04 05 06 07 08 09 10 11 12
python3 brk.py trick
python3 brk.py off
```

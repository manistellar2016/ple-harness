# ple-harness

Agent harness for the [Physical-Engineering’s Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam) competition.

The entry is a WebSocket server. For each task, the evaluator sends the project instruction, the harness drives a Google-sponsored model through tools in the isolated task container, and the model writes the required engineering deliverable.

## Model

`submission.yaml` sets:

```yaml
model_api: google-cloud/gemini-4-hydrogen
```

The harness reads the model endpoint and key from the environment variables supplied by the evaluator. This repository contains no API keys.

Runtime settings in `submission.yaml`:

- `REASONING_EFFORT`: `high`
- `MAX_OUTPUT_TOKENS`: `32000`

## How a task runs

1. `serve.py` starts the WebSocket server from `taskbridge.py`.
2. `harness.py` opens a tool-calling loop against the model.
3. The model uses `bash`, `read_file`, `write_file`, and `edit_file`, plus any MCP tools the task exposes.
4. The loop ends when the model returns a final answer with no further tool call. That answer becomes the task’s final message.

The task container has no internet access. The harness reaches only the model endpoint provided for the run.

## Repository layout

| Path | Role |
|---|---|
| `submission.yaml` | Install and serve commands, model id, and runtime settings |
| `serve.py` | WebSocket entrypoint |
| `harness.py` | Model loop, tools, retries, and context compaction |
| `taskbridge.py` | Protocol bridge between the evaluator and the harness |
| `requirements.txt` | Python packages installed into the harness environment |
| `artifacts/` | Dev-set deliverables exported from the local evaluation run |
| `LICENSE` | Apache License 2.0 |

## Dev-set artifacts

`artifacts/` holds the unpacked outputs of the public 29-task dev set. `artifacts/manifest.json` records the run that produced each task folder.

This commit includes usable artifacts for 14 tasks:

- `cooling-water-flush-plan`
- `data-center-site-model`
- `data-hall-device-takeoff`
- `data-hall-mep-routing`
- `data-hall-mep-routing-offset`
- `division-26-specifications`
- `eor-review-corrections`
- `fire-test-validation-memo`
- `foundation-strategy`
- `heat-rejection-life-cycle-cost`
- `landscape-sheet-revision`
- `mv-conveyance-study`
- `roof-deck-design`
- `seismic-diaphragm-shear`

A dev task with no artifact folder scores 0. The harness must not read `artifacts/` at build time or run time.

Local scores in the manifest were graded with judge model `gemini-4-hydrogen`. Competition organizers re-score the committed artifacts with the official judge.

## Local checks

From a clone of the [PLE competition kit](https://github.com/google-research/ple):

```bash
uv run python -m kit artifacts ../ple-harness
uv run python -m kit check ../ple-harness
```

`kit artifacts` reviews the exported files. `kit check` builds the harness, starts the server, and runs the smoke checks. Local `google-cloud` runs need a model proxy and an env file kept outside git.

## License

Apache License 2.0. See [LICENSE](LICENSE).

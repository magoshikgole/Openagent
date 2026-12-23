# OpenAgent Orchestrator

An experimental, dependency-free Python framework for AI-assisted drafting, independent review and revision across local and cloud models.

## Quick start

Requires Python 3.10+. Clone this repository and start an OpenAI-compatible server such as vLLM or llama.cpp.

```sh
git clone https://github.com/magoshikgole/Openagent.git
cd Openagent
python openagent.py --model YOUR_MODEL "Explain a topic"
python -m unittest discover -s tests -v
```

Use `--url` to change the default endpoint (`http://localhost:8000/v1`). Use `--reviewer` and `--review-url` to configure a second model. Set `OPENAGENT_API_KEY` and optionally `OPENAGENT_REVIEW_KEY` in your environment for authenticated endpoints. For Anthropic use `--anthropic --url https://api.anthropic.com/v1 --model YOUR_CLAUDE_MODEL`; use `--review-anthropic` for a separate Anthropic reviewer.

## Architecture

Task → writer → reviewer → writer revision → JSON result. Provider adapters support OpenAI-compatible and Anthropic Messages endpoints. Models such as Qwen, Gemma and Nemotron can be used through compatible inference servers. No model weights are bundled.

## Security and limitations

Use trusted endpoints only; prompts and reviews are transmitted to the configured providers. Remote endpoints require HTTPS. Do not enter secrets or sensitive data. Model outputs are untrusted and review does not guarantee accuracy. The tool does not execute generated code. Live provider integration has not been verified. This is an early-stage prototype, not a production service.

## Roadmap

Persistent memory, dashboard, model benchmarking, retry policies, stronger prompt isolation, packaging and integration testing are planned. No adoption or performance claims are made.

## Contributing

Open an issue with a reproducible example or submit a pull request with tests. Licensed under MIT.

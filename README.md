# agent-watchdog-provider-template

Cookiecutter template for creating [Agent Watchdog](https://github.com/newton-nn/agent-watchdog) provider adapters.

## Usage

```bash
cookiecutter gh:newton-nn/agent-watchdog-provider-template
```

You'll be prompted for:
- `port` — the port to implement (mission_control, notifier, identity, auth, ingress, policy)
- `provider_name` — unique provider identifier
- `version`, `description`, `author`, `license`

## What you get

- Full `pyproject.toml` with entry-point registration
- Adapter scaffold implementing the chosen port interface
- Contract test suite using the Agent Watchdog SDK
- Post-generation hook validation

## License

MIT

# Smart Group Expense Manager

Lightweight Python application to manage shared group expenses, compute balances,
and suggest settlements between group members.

## Features

- Create / update / delete users and groups
- Add members to groups
- Add expenses with multiple split strategies (equal, custom shares, percentage)
- Compute net balances for a group
- Suggest settlement transactions to clear debts

## Quickstart

Prerequisites:
- Python 3.10+ (recommended)
- (Optional) Docker & Docker Compose if you prefer containerized run

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the interactive CLI from the project root:

```powershell
python .\main.py
```

Or explicitly run the CLI command:

```powershell
python .\main.py cli
```

Show version:

```powershell
python .\main.py version
```

## Docker (optional)

The repository includes `Dockerfile` and `docker-compose.yml`. Build and run with:

```powershell
docker compose up --build
```

If the compose command fails on Windows, ensure Docker Desktop is running and
that the project path is accessible to Docker.

## Project layout (important files)

- `main.py` — project entrypoint and dependency wiring
- `interface/cli.py` — interactive command line UI
- `services/` — business logic services (user, group, expense, balance)
- `persistence/` — simple repository layer for data persistence
- `domain/` — domain models and split strategies
- `tests/` — unit tests

## Running tests

```powershell
python -m pytest -q
```

## Development notes

- `main.py` sets the working directory to the project root and injects services
	into the CLI for easier testing.
- The CLI accepts an injected `services` dict (from `main.create_services()`)
	to allow non-interactive testing.

## Contributing

Feel free to open issues or submit PRs. For larger refactors, please open an issue
first to discuss design.

## License

This project does not include a license file. Add one if you plan to publish.

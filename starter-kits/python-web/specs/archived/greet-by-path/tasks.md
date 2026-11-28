# Tasks — Greet by Path (Python / FastAPI)

Discrete, executable, each with a demoable outcome. Test-first.

## Phase 1 — Contracts (done)

- [x] **T1** Write `contracts/greet.md`, `data-model.md`, `quickstart.md`.
  - *Demo:* the contract lists `GET /greet/{name}` with examples.

## Phase 2 — Test (red)

- [x] **T2** Add a `greet_by_path` HTTP test to `tests/test_app.py`; confirm it fails (404).
  - *Demo:* `pytest -k greet_by_path` fails before the route exists.

## Phase 3 — Implementation (green)

- [x] **T3** Add `greet_by_path` route in `src/greetapi/app.py`.
  - *Demo:* `pytest` green; `GET /greet/Ada` → `{"message": "Hello, Ada!"}`.

## Phase 4 — Proof & docs

- [x] **T4** Extend `scripts/verify.sh` to drive `GET /greet/Ada`.
  - *Demo:* `make verify` prints `{"message": "Hello, Ada!"}` for the path route.
- [x] **T5** Update `features/greeting.md` with the path route.
  - *Demo:* the feature map lists `GET /greet/{name}`.

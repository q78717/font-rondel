# font-rondel: Claude Notes

Goals and features: README.md. Read DESIGN.md §3 Technical Architecture and §5 Build & QA Verification before changing sources or the build. Shared tooling is the `font-tools` repo (pinned in `requirements.txt`); `.font-tools.mk` is synced from it.

## Commands
- `make build` · `make test` · `make qa` · `make proof` · `make images` · `make update` · `make sync-check` (targets come from `.font-tools.mk`).

## Rules
- Layout follows the Google Fonts template (DESIGN.md §4): sources in `sources/`, built fonts in `fonts/`, `METADATA.pb`, `OFL.txt`.
- Built fonts must stay byte-identical unless a change to them is intended; check with font-tools' build comparison.
- Don't edit `.font-tools.mk` here: change font-tools, release it, then bump the pin and sync.

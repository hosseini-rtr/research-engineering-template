# Convenience targets for template maintainers (optional; plain commands
# in CONTRIBUTING.md work too).
.PHONY: test examples validate-openspec

test:
	uv run pytest

examples:
	./scripts/generate_examples.sh

validate-openspec:
	openspec validate --specs

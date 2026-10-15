# Fixture tooling

Workflow CLI v0.1.0 is available for artifact-only formatting, validation and graph queries.
Product Go source and the product test checkout are absent from this synthetic fixture. Product
checks below are future recipes, not commands to run here.

- Decoder contract: go test ./internal/decoder -run '^TestDecodeDestinationContract$'
- File caller: go test ./internal/filepreview -run '^TestDecodeBlockCaller$'
- Network caller: go test ./internal/networkpreview -run '^TestDecodeBlockCaller$'

Record future product revision, exact command, expected result and evidence path in each owning
Task. Workflow CLI results establish artifact validity and readiness only; they do not prove Go
behavior.

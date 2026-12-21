# Hirsel for Zed

Install Hirsel and add the executable to PATH. For a checkout, run
`zed: install dev extension` from Zed's command palette and select
the `zed` directory in this repository. Zed builds the extension with the Rust toolchain and
`wasm32-wasip2` target pinned in `rust-toolchain.toml`, and fetches and builds the
source and configuration Tree-sitter grammars from the revisions in
`extension.toml`. Zed opens `.hirsel` (including `app.hirsel` composition files) and `.hdata`
files as Hirsel Config and uses the Hirsel
server for diagnostics, hover, completion, and formatting.

To format Hirsel buffers when you save, add this to your Zed settings.

```json
{
  "languages": {
    "Hirsel": {
      "formatter": "language_server",
      "format_on_save": "on"
    },
    "Hirsel Config": {
      "formatter": "language_server",
      "format_on_save": "on"
    }
  }
}
```

See [Updating Tree-sitter](../README.md#updating-tree-sitter) for the shared grammar and queries.

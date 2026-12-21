# Hirsel editors

[Install Hirsel](https://github.com/hirsel-lang/hirsel) and run `hirsel --version` to check that the executable is on
PATH. `hirsel lsp` serves the Language Server Protocol over standard input and
output. Editor clients start the command when you open a Hirsel file.

## VS Code and Cursor

[Build from source](./vscode#build-from-source)

In VS Code, look for the extension ID `hirsel.hirsel` in the Extensions view.
Cursor users can look for the same ID in Open VSX.
[VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=hirsel.hirsel) ·
[Open VSX](https://open-vsx.org/extension/hirsel/hirsel)

To install a release directly, download `hirsel-VERSION.vsix` from the Assets
section of an `editor-vVERSION` release. In either editor, run **Extensions:
Install from VSIX...** from the command palette and select the file.
[GitHub Releases](https://github.com/hirsel-lang/hirsel/releases)

Open a `.hirsel` (including `app.hirsel`) or `.hdata` file. `hirsel lsp` checks
`app.hirsel` as a pure composition unit without running project setup or
launching processes. Use `hirsel inspect app.hirsel --json` for the same checked
plan on the command line. The Hirsel status bar item shows the language
server state. Click it to open the Hirsel output channel. The extension searches
PATH, `~/.local/bin`, `~/.cargo/bin`, then `~/.hirsel/bin` on Linux and macOS. To select a specific executable, set
`hirsel.executable` to its absolute path in your user settings.

## Neovim

Use Neovim 0.11 or later. From a clone of
[hirsel-lang/editors](https://github.com/hirsel-lang/editors), build the
Tree-sitter parsers with Git, Python 3.11 or later and a C compiler.

```sh
nvim/scripts/install-parser.sh
```

In `init.lua`, add the adapter to your runtime path and enable the server.

```lua
vim.opt.runtimepath:prepend("/path/to/editors/nvim")
vim.api.nvim_create_autocmd("FileType", {
  pattern = { "hirsel", "hirsel_data" },
  callback = function(args)
    vim.treesitter.start(args.buf)
  end,
})
vim.lsp.enable("hirsel")
```

Open a `.hirsel` or `.hdata` file under the project's `hirsel.hdata`.
The adapter also documents format on save.
[Neovim adapter](./nvim)

## Zed

Install Rust with rustup and make `hirsel` available on Zed's PATH. In Zed, run
**zed: install dev extension** from the command palette and select the `zed` directory
in a clone of [hirsel-lang/editors](https://github.com/hirsel-lang/editors). Zed builds the extension and fetches the pinned
Tree-sitter parsers. Open a `.hirsel` or `.hdata` file to start the server.
[Zed adapter](./zed)

## Updating Tree-sitter

The two grammar entries in [Zed's manifest](zed/extension.toml) pin the same
public commit of [Hirsel](https://github.com/hirsel-lang/hirsel). Neovim and
VS Code use Git and Python 3.11 or later to fetch the parser sources and
queries from that revision. The local Git cache is in `.grammar.git`.

To upgrade, set both revisions to the same full commit from Hirsel main.
Run `python3 grammar.py --stage` and review the Neovim and Zed query changes.
Run `python3 grammar.py` to check the staged queries against the pin.
Zed omits the injections file when it contains only comments.

Run `nvim/scripts/test-editor.sh` with Neovim 0.11 or later on PATH.
See [VS Code](vscode/README.md) for the WASM build, editor tests and packaging.

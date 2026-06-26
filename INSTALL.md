# Install notes

## Local development mode

```bash
claude --plugin-dir ./idea-to-capital
```

## Reload after editing

Inside Claude Code:

```text
/reload-plugins
```

## Validate manually

Inside Claude Code, check:

```text
/help
/agents
```

You should see the `idea-to-capital` namespaced skills and the packaged agents.

## Windows note

The plugin itself is Markdown-first and should work on Windows, macOS, or Linux.

The optional hook scripts are Python. If you enable hooks on Windows and `python` is not available in PATH, either install Python or change the hook command to your Python launcher.

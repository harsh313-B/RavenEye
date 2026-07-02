# RavenEye MCP Server

This directory contains the Model Context Protocol (MCP) server integration for the RavenEye project. It exposes RavenEye's multi-agent capabilities as tools, allowing external AI clients or MCP hosts (e.g., Claude Desktop, cursor, etc.) to trigger runs, scan sources, and generate report briefs.

## Requirements

- Python 3.10+
- Official Model Context Protocol SDK (`mcp` package)
- Other RavenEye dependencies (e.g. `requests`, `feedparser`, `beautifulsoup4`)

## Exposed Tools

The server exposes exactly these four tools:

1. **`run_pipeline`**
   - **Description**: Runs the entire RavenEye pipeline (collecting RSS and GitHub entries and generating a report).
   - **Arguments**: None
   - **Returns**: File path to the generated markdown report brief (string).

2. **`scan_rss`**
   - **Description**: Scans the configured RSS feeds and collects relevant entries.
   - **Arguments**: None
   - **Returns**: List of formatted RSS entry text snippets (list of strings).

3. **`scan_github`**
   - **Description**: Scans GitHub for trending repositories matching configuration criteria.
   - **Arguments**: None
   - **Returns**: List of formatted GitHub entry text snippets (list of strings).

4. **`generate_report`**
   - **Description**: Generates a markdown report brief from a list of entry text snippets.
   - **Arguments**:
     - `entries` (list of strings): A list of formatted entry text snippets (such as those returned by `scan_rss` or `scan_github`).
   - **Returns**: File path to the generated markdown report brief (string).

---

## Running the Server

The server is built using the official Python MCP SDK's `FastMCP` class. It communicates via standard input/output (`stdio`), which is the standard protocol for integrating local MCP servers with AI clients.

### Running Directly with Python

You can start the server in `stdio` mode by running:

```bash
python3 Integrations/server.py
```
*(Note: It will run continuously, waiting for JSON-RPC messages on stdin. Press `Ctrl+C` to terminate).*

### Running with MCP Dev/Inspector

The official SDK includes a development and inspection tool called `mcp dev` to test servers interactively:

```bash
mcp dev Integrations/server.py
```
This command starts the server and spins up a local web inspector (usually at `http://localhost:5173` or similar) where you can manually trigger tools, inspect schemas, and verify outputs.

---

## Testing the Server

You can run automated verification tests using the included test command (which invokes tools programmatically on the server instance using the SDK's `call_tool` API):

```bash
python3 -c "import sys; sys.path.insert(0, '.'); import mcp.server; import asyncio; res = asyncio.run(mcp.server.mcp.call_tool('generate_report', {'entries': ['## [HIGH] Test Category\n### Test Title\nLink: http://example.com\nSummary: test\n---\n']})); print('Generated Brief File:', res[0][0].text)"
```

### Example Integration Configuration

To integrate this server into **Claude Desktop**, add the following configuration to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "raveneye": {
      "command": "python3",
      "args": [
        "/absolute/path/to/RavenEye/mcp/server.py"
      ],
      "env": {
        "PYTHONPATH": "/absolute/path/to/RavenEye"
      }
    }
  }
}
```
Replace `/absolute/path/to/RavenEye` with the actual absolute path to your workspace directory.

# Connecting Agents to External Tools and Applications
**Technical topic:** Model Context Protocol (MCP)

## Learning objective
Use a standard connection to discover and call tools provided by another program. Connect locally or over HTTP and allow only the tools the agent needs.

## Why do we need it?
Consider this practical task: Connect to a local tool server that returns a product price. The concepts below describe the parts of the system involved.

## Terms explained

### MCP
Model Context Protocol, a standard interface for tools and context.

### MCPToolset
ADK integration for tools from MCP servers.

### StdioConnectionParams
Configuration for a local process using standard input and output.

### StreamableHTTPConnectionParams
Configuration for a server using HTTP.

### tool_filter
Restricts which discovered tools are exposed.

## Practical example
Connect to a local tool server that returns a product price.

## Code and exercises
Continue with the [existing lesson and its code links](mcp_and_a2a.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between MCP and MCPToolset using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)

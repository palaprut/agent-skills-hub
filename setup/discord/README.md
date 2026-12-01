# Discord MCP on Windows

This local MCP server uses a Discord bot for one server. It can list readable text channels, read message history, and post text when explicitly requested. It uses MCP over stdio.

## Restore the setup

1. Create or reuse a bot in the Discord Developer Portal and install it to the intended Discord server. Grant **View Channel** and **Read Message History** in the channels it should read. Add **Send Messages** only where it should post. Enable **Message Content Intent** if the bot needs to read regular message bodies and Discord permits it for the app. [Discord bot setup](https://docs.discord.com/developers/quick-start/getting-started) · [Permissions](https://docs.discord.com/developers/topics/permissions) · [Message Content Intent](https://docs.discord.com/developers/events/gateway#message-content-intent)
2. Copy [`server.py`](server.py) to a local folder such as `C:\Tools\DiscordMCP`. In that local copy, replace `YOUR_DISCORD_SERVER_ID` with the numeric server ID from Discord Developer Mode.
3. In PowerShell, create the environment with Python 3.10 or newer and install the versions used by the backed-up setup.

   ```powershell
   Set-Location 'C:\Tools\DiscordMCP'
   python -m venv venv
   .\venv\Scripts\python.exe -m pip install 'mcp==1.30.0' 'keyring==25.7.0'
   ```

4. Store the bot token for the Windows account that will run the harness. Replace the placeholder with the same numeric server ID and enter the token at the prompt. Keep the token in Windows Credential Manager.

   ```powershell
   .\venv\Scripts\python.exe -m keyring set 'OpenAI DiscordMCP' 'YOUR_DISCORD_SERVER_ID'
   ```

5. In Codex, add or update the `discord` entry in `~/.codex/config.toml` using the actual absolute paths. In another harness, register the same executable and script argument as a local stdio MCP server. [Codex MCP configuration](https://developers.openai.com/codex/mcp)

   ```toml
   [mcp_servers.discord]
   command = 'C:\Tools\DiscordMCP\venv\Scripts\python.exe'
   args = ['C:\Tools\DiscordMCP\server.py']
   ```

6. Start a fresh session and run `list_channels`. Check that it returns the expected channels from the configured server. Use `read_messages` on a channel you intend to read. Use `send_message` only when explicitly requested for the destination.

## Read every visible text channel

The server ID is enough to discover channels; a user does not need to supply each channel ID. With the configured MCP server, call `list_channels`, then `read_messages` for every returned channel. To read the full history, request up to 100 messages at a time and pass the oldest message ID from each batch as `before` in the next call. Stop when a batch has fewer than 100 messages. This covers the text and announcement channels visible to the bot; threads require separate discovery.

If the MCP connection returns `401`, check the bot token stored in Windows Credential Manager and restart the MCP session after correcting it. A direct Discord API check can distinguish an MCP credential problem from a revoked token. Read the token from the credential store without printing it, then make these **GET** requests with `Authorization: Bot <token>` and a `User-Agent` header:

1. `/api/v10/users/@me` — confirm that the token authenticates as the expected bot.
2. `/api/v10/guilds/<server-id>/channels` — discover the server's channels. Select channel types `0` (text) and `5` (announcement).
3. `/api/v10/channels/<channel-id>/messages?limit=100` — read each channel. Repeat with `&before=<oldest-message-id>` until fewer than 100 messages return.

Keep the token out of command arguments, logs, chat transcripts, and the repository. Do not publish message contents or server-specific IDs in this setup guide. A transient API error can be retried; an MCP `401` still needs its stored credential fixed. Posting is a separate action and requires an explicit request naming the destination.

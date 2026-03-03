# STASS — Google Classroom MCP Server

STASS is a [FastMCP](https://github.com/jlowin/fastmcp) server that bridges AI assistants and Google Classroom. It exposes Google Classroom data (courses, assignments, materials) as MCP tools that any MCP-compatible client can call.

## What It Does

- Lists all active courses for the authenticated Google user
- Retrieves details for a specific course
- Fetches assignments with due dates, descriptions, and attachment links
- Fetches course materials (PDFs, Google Docs, Drive files, YouTube videos)

Everything is exposed over HTTP as standard MCP tools, so any MCP client (e.g. Claude Desktop, custom agents) can call these endpoints directly.

---

## Project Structure

```
stass/
├── main.py                    # Entry point — starts the MCP HTTP server
├── pyproject.toml             # Project metadata and dependencies
├── credentials.json           # Google OAuth 2.0 credentials (not committed)
├── token.json                 # Cached OAuth token (auto-generated, not committed)
├── core/
│   ├── fastmcp.py             # FastMCP server instance ("stass")
│   └── G_classroom.py         # Google OAuth 2.0 authentication & API connection
├── helpers/
│   └── google_classroom.py    # Core business logic — raw API calls & data shaping
└── Tools/
    ├── __init__.py
    └── google_classroom.py    # MCP tool definitions (@mcp.tool decorated endpoints)
```

---

## Available MCP Tools

| Tool | Description |
|------|-------------|
| `list_all_user_courses` | Returns all active courses for the authenticated user |
| `get_course_by_id_tool(course_id)` | Returns details of a specific course |
| `get_course_assignments_and_info_by_id(course_id)` | Returns assignments, deadlines, and linked materials |
| `get_course_materials_and_info_by_id(course_id)` | Returns course materials (docs, PDFs, Drive files, videos) |

---

## Setup

### Prerequisites

- Python 3.13+
- A Google Cloud project with the **Google Classroom API** enabled
- OAuth 2.0 credentials for a **Desktop application** (download as `credentials.json`)

### Install Dependencies

```bash
# Using uv (recommended)
uv sync

# Or with pip
pip install fastmcp google-api-python-client google-auth google-auth-httplib2 google-auth-oauthlib
```

### Google OAuth Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable the **Google Classroom API**
3. Create **OAuth 2.0 credentials** (Desktop app type)
4. Download the credentials file and save it as `credentials.json` in the project root

### First Run (Authentication)

On first run, a browser window will open asking you to sign in with your Google account and grant the required permissions. After that, a `token.json` file is created and reused for subsequent runs.

---

## Running the Server

```bash
python main.py
```

This starts an HTTP-based MCP server. Connect any MCP client to it to start querying Google Classroom.

---

## Google Classroom API Scopes

The server requests the following OAuth scopes:

| Scope | Purpose |
|-------|---------|
| `classroom.courses.readonly` | List courses |
| `classroom.courseworkmaterials.readonly` | Read lecture slides and materials |
| `classroom.announcements.readonly` | Read course announcements |
| `classroom.coursework.me` | Submit coursework |
| `classroom.student-submissions.me.readonly` | View own submissions |

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `fastmcp` | >=3.0.0 | MCP server framework |
| `google-api-python-client` | >=2.190.0 | Google API client |
| `google-auth` | >=2.48.0 | Google authentication |
| `google-auth-httplib2` | >=0.3.0 | HTTP transport for auth |
| `google-auth-oauthlib` | >=1.2.4 | OAuth 2.0 flow |

---

## Notes

- `credentials.json` and `token.json` contain sensitive data — do not commit them to version control.
- If you change the API scopes in `core/G_classroom.py`, the cached token will be automatically invalidated and re-generated on next run.
- All API calls are async using `asyncio`.

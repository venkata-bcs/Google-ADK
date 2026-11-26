# Verification status

- Python syntax: 88 files passed AST parsing.
- Markdown links: 132 local links resolved.
- Offline smoke runs: 29 scripts completed successfully, including all 20 solutions. These are smoke checks, not comprehensive functional assertions.
- The environment could not install google-adk from its available package index, so ADK-dependent examples and app imports were not runtime-tested.
- Gemini live calls, MCP transport, approval UI, managed services and Docker/cloud deployment have not been verified.
- ADK 1.18.0 is a pinned teaching baseline, not the latest release. See the official current release and security guidance before production use.

Run `python tests/check_course.py --adk` locally after installation to exercise SDK-dependent demonstrations without calling Gemini. Then follow the manual evaluation cases for live integration checks. No cloud services were deployed.

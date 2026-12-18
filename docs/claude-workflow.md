# How we work with Claude

```
            claude.ai Project "WiFiSense AI"                 Claude Code (terminal)
   ┌───────────────────────────────────────────┐   ┌──────────────────────────────────┐
   │ Project knowledge: plan, architecture,     │   │ Opened in this repo; reads       │
   │ decisions, CLAUDE.md                       │   │ CLAUDE.md automatically          │
   │                                           │   │                                  │
   │ One chat per topic:                        │   │ Writes/edits files, runs tests,  │
   │  • Planning & design                       │   │ runs the server                  │
   │  • Hardware & circuits                     │   │                                  │
   │  • Learning / concept explanations         │   │ One session per task             │
   └───────────────┬───────────────────────────┘   └───────────────┬──────────────────┘
                   │ decisions → docs/decisions.md                 │ commits
                   └────────────────────► GitHub repo ◄────────────┘
                                         (single source of truth)
```

## Rules of thumb
- **The repo is the memory.** Anything worth keeping goes into `docs/` or `CLAUDE.md`, not just a chat.
- **New chat per topic or task.** Long chats get slow and lose focus. Start fresh and let project knowledge supply context.
- **Chat for thinking, Claude Code for doing.** Design and learning in chat; edits, runs and tests in Claude Code.
- **Commit after each working step** with a clear message, so you can undo anything.
- **Track work as GitHub Issues** (one per task), and close them from commits.

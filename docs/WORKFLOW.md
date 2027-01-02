# Workflow

```mermaid
flowchart LR
  A[Pick next task] --> B[Agent states plan] --> C[Small change] --> D[Run check]
  D -- fail --> C
  D -- pass --> E[log_step.py] --> F[git commit] --> G[You review and say next]
```

- One task per commit. Push after each task: `git push`.
- AGENT_LOG.md holds the check command, exit code and output, recorded by the tool itself.
- To see exactly what changed in a step: `git log --oneline`, then `git show <id>`.
- Decisions that change the design go in DECISIONS.md.
- dev data is for building. Test data is run once, in T14.
- At each phase gate in PLAN.md, review and approve before continuing.

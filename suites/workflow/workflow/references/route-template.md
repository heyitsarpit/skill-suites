# Route template

A route lives at `workflow/routes/<epic>.md`, one per piece of work. It records which playbooks the
work needs and links the records each one produced. Progress comes from those records; the route
only says what is planned and where to look.

```markdown
# Route: <short name>

Goal: <one line from the Plan>. Plan: @plan.<Id>. Epic: @task.<Epic>

- [x] Plan (`playbook-plan`): workflow/plans/<id>.plan
- [ ] Specify (`playbook-specify`): modules <names>
      Run: "Use playbook-specify for the Tasks in @task.<Epic>."
- [ ] Build (`playbook-build`): <Task IDs> in dependency order
- [ ] Performance pass (`playbook-performance`), when: <trigger, such as "works end to end">
      Target: <workload and budget from the Plan, or "to agree">
- [ ] Ship (`playbook-ship`): <stage the user wants, such as "PR for review">
```

Rules:

- One line per step: the playbook, what it covers, and a ready-to-paste instruction when useful.
- A conditional step names its trigger after `when:`.
- Tick a step only when its linked records show it done. Never tick on intent.
- Add steps when findings require them. Keep removed steps struck through with the reason.

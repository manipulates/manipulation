# Contributing

Corrections, sources, and new entries are welcome.

## Scope

Entries should help people recognize and respond to manipulation, in personal life and in security. Don't write instructions that optimize someone's ability to manipulate others. Describe the pattern, the mechanism, and the defense.

## Adding a tactic

1. Copy an existing file in `tactics/` and rename it to the kebab-case slug.
2. Fill in the front matter fields (`title`, `slug`, `category`, `number`, `summary`, `related`).
3. Keep the same sections in the same order: What it is, What it looks like, In social engineering, Signs, What to do, Related.
4. Add a row to the table in `README.md`.
5. Link related tactics by relative path.

## Adding an attack technique

Copy a file from `attacks/`. Keep the sections What it is, Example, Tactics it relies on, Signs, Defenses, and an optional Reference. Link the tactics it uses. Prefer a documented public incident for the example and name the source.

## Style

- Plain language. Explain jargon the first time.
- Describe behaviors and patterns, never diagnose people.
- Give concrete examples. Real incidents and public reports beat hypotheticals, and a source link beats both.
- Say so when a tactic doesn't map well to security, rather than forcing it.
- Write the way you would explain it to a friend.

## License

Contributions are released under the same [CC BY-NC-SA 4.0](LICENSE) license as the rest of the guide. Only submit writing you have the right to share.

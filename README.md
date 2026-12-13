# SW_eng · Software Engineering Governance Skill

By Jenx

SW_eng helps app owners apply engineering judgment even when they rely on an AI assistant for the technical work. It guides the assistant through architecture, implementation, debugging, security, and verification. Material changes include a project record so another engineer can find the relevant code, understand why it works that way, and verify or repair it.

## Try it

Ask an assistant with GitHub or local file access to read [SKILL.md](SKILL.md) first. If your assistant cannot read GitHub links, clone this repository and point it to the local file.

```text
Use SW_eng from https://github.com/batprincess13/sw-eng-skill/blob/main/SKILL.md.
Review this pull request for correctness, security, and regression risk. Run
authorized checks where available and report findings with their evidence.
```

The [Operating Manual](OPERATING_MANUAL.md) defines the workflow. The [User Interface](USER_INTERFACE.md) covers questions, approvals, and reporting. The [module guide](standards/applicability.md) helps the assistant choose the relevant technical references.

## Preview status

This is a public preview for manual use. Automated checks cover structure, links, and selected policy text. See [testing and acceptance](tests/TESTING.md) for behavioral and platform checks. Native ChatGPT and Claude activation require separate validation.

```sh
python -m unittest discover -s tests -v
```

## License and credits

Original SW_eng contributions are available under the [MIT License](LICENSE). See [upstream credits](SOURCES.md) and [the adaptation log](tests/ADAPTATION_LOG.md) for sources and what was adapted.

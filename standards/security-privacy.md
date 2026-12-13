# Security and privacy review

Security is a cross-cutting consideration; the depth of review scales with exposure and harm.

## Inspect as applicable
- Assets and trust boundaries; authentication, session handling, and authorization on every protected operation.
- Least privilege for humans, services, tokens, tools, and AI agents.
- Input validation, output encoding, injection defenses, cross-origin controls, and file-upload handling.
- Secret management and configuration; avoid tokens, passwords, and personal data in source control or logs.
- Sensitive-data minimization, storage/transit protections, access controls, retention, deletion, and backups.
- Dependency provenance, update strategy, known vulnerabilities, and supply-chain controls.
- Auditability, rate limits, abuse protection, recovery, and incident response proportionate to exposure.
- AI-specific risks: tool abuse, prompt injection, untrusted retrieved content, inadvertent disclosure, and destructive actions.

## Verification discipline
Do not claim a system is secure based on reading requirements alone. Prefer executable tests, configuration inspection, dependency scanning, threat modeling, and appropriate specialist review. Record what was and was not checked. Never expose private data or credentials in assessment outputs.

## Scope note
Applicable privacy law and regulatory obligations depend on jurisdiction, data, users, and business context; avoid asserting legal compliance without appropriate evidence and expertise.

## Internet-facing deployment baseline (mandatory when applicable)
Assume public IPs, DNS names and publicly trusted certificates are discoverable immediately. Obscurity, an unpublished URL or a silent port is not an access control.
- Inventory intended public services and actual listening interfaces, including IPv4/IPv6, provider firewalls, host firewalls, reverse proxies and container mappings. Default-deny unsolicited inbound traffic; expose only justified services. Restrict administrative access to trusted networks/VPN where feasible. On managed hosting verify equivalent provider controls; do not install unnecessary firewall software.
- For self-managed SSH, verify key-based access and a recovery path before disabling password and direct root login or changing firewall rules. Avoid administrative lockout. Apply least privilege and maintain supported, patched host software.
- Never expose an unauthenticated Docker daemon/API or socket. Bind internal container services privately; Docker-published ports can bypass UFW. Verify effective container-aware and provider firewall rules, not merely UFW status. Do not disable Docker firewall management as a blanket fix.
- Keep .env, credentials, private keys, backups and repository metadata outside public document roots and build artifacts; exclude secrets from Git and client bundles, restrict file permissions, use server-side secret storage, and rotate any exposed credentials. Static hosting cannot keep secrets embedded in frontend code.
- Require HTTPS for sensitive traffic; validate certificates and redirects as applicable. Enforce authentication and server-side authorization for protected pages, APIs, records and administrative actions. Keep databases and internal services private unless a documented, secured business requirement justifies exposure.
- Check relevant dependencies and host/container images for known vulnerabilities; remediate material exploitable findings. Apply proportionate login/API abuse controls, rate limits, safe error handling and security logging without recording secrets.
- Establish monitoring and actionable alerts, protected backups and a tested restoration path for persistent or material data. Assign responsibility for patching, incident response and recovery.
- Before public exposure, inspect effective configuration and run applicable security checks in a controlled environment. After authorized deployment, independently verify actual externally reachable services, HTTPS, denied access to sensitive files and protected endpoints, and representative authorization failures on owned/authorized targets. Use non-destructive checks; never scan unrelated systems. Verify response bodies as well as status codes where needed (e.g., SPA fallback).
- Record each applicable control, environment, observed evidence and Pass/Fail/Unverified/Not applicable with rationale. A failed or unverified material control blocks production readiness; follow the release gate. No claim of absolute security or regulatory compliance follows from this baseline.

References for implementation: https://docs.docker.com/engine/network/packet-filtering-firewalls/ ; https://docs.docker.com/engine/network/packet-filtering-firewalls/#docker-and-ufw ; https://certificate.transparency.dev/ ; https://owasp.org/www-project-application-security-verification-standard/ . Consult current platform documentation for the actual environment.

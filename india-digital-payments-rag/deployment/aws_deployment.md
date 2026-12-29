# AWS Deployment Plan

**Status:** Planned; not deployed by this starter repository.

1. Build and test the app locally.
2. Containerize the API/app with Docker.
3. Choose an AWS deployment architecture and estimate costs before provisioning.
4. Store documents in private S3 only if needed; apply least-privilege IAM.
5. Run the service on an appropriately sized compute service.
6. Put secrets in a managed secret store or environment configuration, never in Git.
7. Restrict network access; do not expose development/debug endpoints publicly.
8. Add HTTPS, logging that excludes sensitive user input, monitoring, and a shutdown plan.

## Cost and security checklist
- Create a billing budget and alert before creating resources. Alerts are not a hard spending cap.
- Use least-privilege IAM roles; do not put access keys in source code.
- Restrict SSH/admin access to trusted IPs or avoid public SSH.
- Check ongoing costs for disks, snapshots, storage, load balancers, and public IP addresses.
- Stop or delete resources when finished and verify that billable resources are removed.
- Never upload real customer payment details, credentials, OTPs, or bank statements.

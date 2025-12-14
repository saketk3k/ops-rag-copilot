# Database Restart Procedure - Postgres
**Tags:** db, restart, postgres, prod

## Symptoms
- High connection usage
- Slow query performance
- Deadlocks detected

## Procedure
1. Notify the #ops-alerts channel on Slack.
2. Log into the bastion host: `ssh bastion@10.0.0.1`.
3. Connect to the primary DB instance.
4. Run `sudo systemctl restart postgresql-14`.
5. Verify status with `systemctl status postgresql-14`.
6. Monitor logs for 5 minutes: `tail -f /var/log/postgresql/postgresql.log`.

## Rollback
If the service fails to start, revert configuration changes and restore from snapshot `snap-latest`.

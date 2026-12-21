# Wazuh and Snort lab guide

**Muhammad Soban** · [Report](report.pdf) · [Evidence register](../evidence/README.md) · [Project](../README.md)

For a quick demonstration, open the extracted **Walkthrough.html** and use cases 02, 03 and 04. Show the signature, its console output and the raw log behind a misleading alert. The steps below also describe how to check the same defensive workflow in an isolated lab you control. The captures reflect my original environment. The example configuration and proposed tests are review aids.

## 1. Map the lab

| Machine | Role in my setup | Checkpoint |
| --- | --- | --- |
| VM 1 | Wazuh manager, indexer and dashboard | A search returns recent, timestamped records. |
| VM 2 | Kali Linux lab traffic source | The lab network can reach the intended sensor. |
| VM 3 | Ubuntu, Snort and Wazuh agent | Snort writes an alert log and the agent reads it. |

Use an isolated virtual network and align the VM clocks. Record the time zone, selected interface, software versions and test window. Keep snapshots so that test configuration changes can be reverted. For a fresh build, follow the [Wazuh central components quickstart](https://documentation.wazuh.com/current/quickstart.html) for your release, then use its agent deployment instructions to enroll the Ubuntu machine. Keep the enrollment material outside the project.

On Ubuntu, check the agent service and identify the sensor version.

```sh
systemctl status wazuh-agent --no-pager
snort -V
```

[E01](../evidence/e01-agent.png) shows the agent and log collector running. [E03](../evidence/e03-snort-version.png) identifies Snort 2.9.15.1. Use the [Snort documentation](https://www.snort.org/documents) for the installed generation. The local rule screenshot comes from a Snort 2 environment.

## 2. Check collection and sensor output

1. Identify the actual alert file and inspect one record locally. Check whether it uses fast or full output. Verify the agent has read access.
2. In a test copy of the agent configuration, use a single local-file entry for that source. Match the parser to the output. This example assumes fast output and an illustrative path. Replace the path with your sensor’s real file. See the [Wazuh localfile reference](https://documentation.wazuh.com/current/user-manual/reference/ossec-conf/localfile.html).
3. Validate the configuration for the installed version before applying it. Keep the previous working copy. Confirm the collector reports no file or parser errors after the change.
4. Use an ordinary, approved connectivity check between your own lab machines. Note the time and look for the new sensor record. Then inspect the same short time window in Wazuh.

```xml
<localfile>
  <log_format>snort-fast</log_format>
  <location>/var/log/snort/alert</location>
</localfile>
```

**Read the evidence.** [E04](../evidence/e04-config-check.png) shows a successful Snort configuration check. [E05](../evidence/e05-icmp-rule.png) contains the local signature. [E06](../evidence/e06-snort-output.png) shows the same SID and revision in the output.

```text
alert icmp any any -> any any (msg:"ICMP Ping Detected"; sid:1000001; rev:1;)
```

This transcription is for interpretation. The condition is broader than the message. Count matching packets separately from unique exchanges. Check for SID collisions before adding any rule to a lab.

In Wazuh, set the time window first and filter by the sensor’s agent name. Display timestamp, agent name, rule ID, description and level. [E02](../evidence/e02-ids-events.png) shows rule 20101. **1000001 is the Snort signature ID. 20101 is a Wazuh rule ID.** To establish a one-to-one match, compare the original sensor message, timestamp, protocol and endpoints inside the expanded event. E02 and E06 were captured on different dates.

| If the check fails | What to inspect next |
| --- | --- |
| No local alert | Confirm the selected interface sees the expected lab traffic and the local rules are loaded. |
| File grows but no indexed event appears | Check the path, permissions, output format, agent connectivity and dashboard time filter. |
| Duplicate rows | Check for overlapping collection entries and compare timestamps, direction and raw records. |
| Only a generic IDS message appears | Open the full event and check the decoded fields before assigning a specific signature. |

## 3. Review custom Wazuh detections

Compare [the editor](../evidence/e07-local-rules.png) with [indexed rows](../evidence/e08-events.png) and [the triage queue](../evidence/e15-queue.png). The editor captures a draft. The descriptions changed between captures, and some lines are clipped. Treat these as separate observations.

| Local ID | Draft parent | What I can establish | Next check |
| --- | --- | --- | --- |
| 100010 | 5716 | The dashboard shows a level 10 SSH alert. The displayed child rule has no explicit frequency or time window. | Compare one event with an independently labeled sequence before claiming a threshold. |
| 100011 | 5402 | [E09](../evidence/e09-sudo-denial.png) includes a sudoers denial. | Review actor, terminal, command, result and whether the action was expected. |
| 100012 | 5501 | [E10](../evidence/e10-session.png) shows a level 12 account alert on a session opening. | Require a creation event and supporting identity evidence. |

## 4. Check the rule against the log

Read the alert description last. First identify the program, account, host, source timestamp and action in the original message. In E10, PAM opened a session for an existing test identity. In [E11](../evidence/e11-user-context.png), the program changed user information. Neither record independently establishes a new identity.

**Proposed acceptance tests.** Use sanitized, labeled log samples with the [Wazuh log analysis test workflow](https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/log-data-analysis.html) for your installed release. Record the decoded fields and final rule for each sample before and after a change.

| Sample | Expected account-creation decision |
| --- | --- |
| Known session opening from E10 | No creation alert |
| Profile update from E11 | No creation alert |
| Independently verified account creation from an approved lab change | One creation alert tied to the correct host and user |

Preserve the original rule and test results. A corrected deployment and measured improvement remain future work. The source captures are insufficient to calculate a false-positive rate.

## 5. Reconstruct host activity

In [E12](../evidence/e12-status.png), the command asks for service status. Record the actor and time. Check for an actual state transition before reporting service interruption.

For the separate July 21 exercise, read [E13](../evidence/e13-changes.png) from earliest to latest. Package activity appears at 12:47:42, a listener change at 12:48:46 and another package event at 12:48:47. Compare old and new listeners, the owning service and maintenance approvals. Time proximity alone leaves causality open.

## 6. Build a queue and hand off a finding

In the captured Wazuh visualization editor, the data source is `wazuh-alerts-*`. Split by `rule.description`, order by count descending and choose ten rows. Compare [the table](../evidence/e14-distribution.png) with [the bar chart](../evidence/e16-chart.png). The [CSV](../evidence/counts.csv) transcribes the ten table entries. Their sum is 1,325. The leading category accounts for 62.6% of that subtotal. These counts cannot establish the number of unique incidents.

**Sample handoff from [E15](../evidence/e15-queue.png)**

- **Observed** — July 16, 10:33:09, rule 100010. At 10:35:20 rule 100012 appears on the same displayed host. At 10:37:39 rule 533 reports a listener change.
- **Assessment** — Review the authentication events and check the account label against the underlying record. The available rows leave the relationship between these events unresolved.
- **Decision** — Preserve event identifiers, host, time zone, actor and relevant log extracts. Ask the system owner to confirm the maintenance window. Escalate a verified unauthorized change or corroborated unexpected access.
- **Close criteria** — Document the supporting records, owner confirmation, disposition and any rule test needed. Keep sensitive raw logs in the restricted lab environment.

## Evidence boundaries

The report and walkthrough use selected original excerpts. Additional checks above describe a validation plan. No live traffic, production infrastructure or independent incident confirmation is implied. Assignment 3 covered a separate web access-control exercise. Its relevant defensive lesson is to verify authorization against the requested object and record the actor, object and outcome. It supplies no Wazuh evidence here.

# Evidence register

[Project overview](../README.md) · [Guide](../docs/guide.md) · [PDF](../docs/report.pdf)

Each figure is a rectangular excerpt from an original lab screenshot. The boundaries exclude unrelated desktop content and sensitive details. The text inside the selected area is unchanged. Some original terminal windows already clipped long lines. Image numbers refer to the DOCX media file number or the PDF image order across pages. [index.json](index.json) records pixel bounds (left, top, right, bottom) and SHA-256 digests of the distributed PNGs. These hashes check file integrity within this package.

| Exhibit | Exercise | Image | Observation |
| --- | --- | --- | --- |
| [E01](e01-agent.png) | Assignment 1 | 12 | The agent service is active. The process list includes wazuh-logcollector and wazuh-syscheckd. |
| [E02](e02-ids-events.png) | Assignment 1 | 13 | The visible rows show ubuntu-agent, level 6 and rule 20101. The 953 hits cover the entire query window. |
| [E03](e03-snort-version.png) | Week 4, task 1 | 23 | The version banner records Snort 2.9.15.1 GRE, build 15125. This matters when reading the local rule syntax. |
| [E04](e04-config-check.png) | Week 4, task 1 | 25 | Snort reports successful configuration validation. This check alone cannot show whether traffic matched a rule. |
| [E05](e05-icmp-rule.png) | Week 4, task 2 | 9 | The visible local rule uses SID 1000001, revision 1. Its message says ping, but the condition covers ICMP broadly. |
| [E06](e06-snort-output.png) | Week 4, task 2 | 11 | The console repeats [1:1000001:1] with ICMP Ping Detected. Addresses are outside this excerpt. |
| [E07](e07-local-rules.png) | Week 4, task 2 | 1 | The editor shows rules 100010, 100011 and 100012. Some descriptions extend beyond the original terminal width. |
| [E08](e08-events.png) | Week 4, task 2 | 31 | The dashboard shows 100011 and 100012 at level 12. Their surrounding rows include a separate privileged-command rule. |
| [E09](e09-sudo-denial.png) | Week 4, task 2 | 7 | Rule 100011 appears with user NOT in sudoers. The record supports a denied attempt. The terminal clipped the first column. |
| [E10](e10-session.png) | Week 4, task 2 | 2 | Rule 100012 labels this as a new account. The source line instead records a PAM session opening for testuser. |
| [E11](e11-user-context.png) | Assignment 2 | 11 | The chfn decoder and full_log identify a change to user information. The log source is /var/log/auth.log. |
| [E12](e12-status.png) | Assignment 6 | 8 | The sudo event contains systemctl status wazuh-manager. This shows a status query, with no evidence here of a service stop. |
| [E13](e13-changes.png) | Assignment 7 | 9 | At 12:47:42 the dashboard shows package activity. Rule 533 follows at 12:48:46, then another package event at 12:48:47. |
| [E14](e14-distribution.png) | Week 4, task 2 | 43 | The top-ten table shows 830 invalid-user messages, 103 PAM login failures and 100 custom SSH alerts. One activity can generate several records. |
| [E15](e15-queue.png) | Assignment 8 | 1 | Rule 100010 appears at 10:33:09. Rule 100012 appears at 10:35:20. The same view contains package activity and a listening-port change. |
| [E16](e16-chart.png) | Week 4, task 2 | 42 | The horizontal bar chart orders rule descriptions by count. A high-volume category is a place to begin sampling. |

## Source selection

Assignments 1 and 2 supply deployment and record-level context. Week 4 tasks 1 and 2 cover sensor checks, local rules and dashboard work. Assignment 6 supplies the service query, Assignment 7 supplies the host timeline and Assignment 8 supplies the triage view. The Word copy of Assignment 6 was counted once. Assignment 3 is a separate web application topic and appears only as a defensive note in the guide. The source set ends at Assignment 8.

The viewer and report present an analysis of saved evidence. Tests proposed in the guide describe follow-up work. The package includes no production logs, VM images or deployable rule set.

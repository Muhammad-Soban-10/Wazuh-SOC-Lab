# Wazuh SOC Lab

**Muhammad Soban** · Security operations · Ubuntu, Snort and Wazuh

I built a three-VM lab to collect network and host events, write local detection rules and investigate the alerts they produced. One level 12 alert said a user had been created. The underlying log showed a session opening. [See the original record](evidence/e10-session.png) and [how I would test the rule](docs/guide.md#4-check-the-rule-against-the-log).

[Read the illustrated report](docs/report.pdf) · [Follow the lab guide](docs/guide.md) · [Explore the evidence](evidence/README.md)

![Offline walkthrough showing the custom Wazuh alert table](docs/preview.png)

## Run the demonstration

Choose **Code → Download ZIP**, extract the whole folder and open [Walkthrough.html](Walkthrough.html) in a browser. Select an exhibit, open the image for a closer look, then expand **Review** for the analysis. No server, credentials or running VMs are required. The viewer uses recorded evidence and does not connect to a live SOC.

## What I checked

| Question | Evidence | Result |
| --- | --- | --- |
| Did the agent send events? | [Agent status](evidence/e01-agent.png) and [Wazuh search](evidence/e02-ids-events.png) | Indexed IDS rows identify the Ubuntu agent and rule 20101. |
| Did the Snort rule match? | [Signature](evidence/e05-icmp-rule.png) and [console](evidence/e06-snort-output.png) | SID 1000001 and revision 1 appear in both. |
| What did the custom rules report? | [Editor](evidence/e07-local-rules.png), [dashboard](evidence/e08-events.png) and [sudo log](evidence/e09-sudo-denial.png) | The log confirms a denied sudo attempt. The account-creation label needs additional evidence. |
| What changed on the host? | [Command context](evidence/e12-status.png) and [change timeline](evidence/e13-changes.png) | A service status check and a later listener change merit different follow-up. |
| Where should I start triage? | [Top ten](evidence/e14-distribution.png) and [queue](evidence/e15-queue.png) | Invalid-user messages account for 830 of 1,325 records across the displayed categories. |

## Scope and verification

This is a portfolio of lab work from July 2026. The [evidence register](evidence/README.md) links 16 cropped screenshots to their original exercises. The guide distinguishes captured results from proposed tests. Different days and query windows are kept separate. Raw coursework, operational credentials and traffic-generation instructions are excluded.

Run `python verify.py` with Python 3.10+ to check exhibit hashes, walkthrough coverage, local links and the transcribed counts. The check validates this package only. It does not rerun Wazuh or Snort.

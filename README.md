# Did the guest restart?

Replay an OpenShift Virtualization guest outage and check VM identity, boot ID and alert state across three recorded observations.

```mermaid
flowchart TD
  A[Guest HTTP probe] --> C[Alert rule]
  B[VMI running] --> C
  C --> D[Compare continuity evidence]
```

## Run the example

Use Python 3.9+ from the repository root. No cluster is needed for the replay. The replay cannot rule out events between samples.

```sh
python3 replay.py
```

![Example run](example.png)

[Field guide](https://thomasphall.github.io/posts/openshift-vm-unresponsive-alert/) · [Thomas Hall](https://github.com/thomasphall)

Personal project. Linked articles and excerpts by Thomas Hall are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Reproduce in a disposable lab

Follow the field guide for namespace creation, monitoring and guest startup. Review the images and manifests first. The workload uses a floating Fedora tag. The optional CRC monitor skips TLS verification for a local endpoint and is unsuitable for production. The alert is scoped to vm01 in vm-alert-lab. A failed HTTP check alone cannot diagnose the guest.

![Recorded firing alert](alert-firing.png)

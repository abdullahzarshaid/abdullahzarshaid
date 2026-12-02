# FARIDA: Controller-assisted security for low-power IoT routing

**Abdullah Bin Zarshaid · MSc research project**

**FARIDA** stands for **Fast Accurate Robust Intrusion Detection Application**, the name given to the prototype in the thesis.

In a low-power IoT network, each sensor sees only part of the network. In my MSc thesis, I explored whether a software-defined controller could combine those observations, support routing decisions, and share a response without moving all of the analysis onto the sensors. The result was FARIDA, a research prototype built on an SDN-WISE-derived stack.

The thesis compared three simulated network layouts. Average packet delivery was **99.0% in the single-hop mesh**, **73.1% in the first multi-hop layout** and **79.7% in the second** under the reported settings. These figures describe packet delivery in the simulation. The original evaluation did not establish detection accuracy.

[Original topology figures](#original-thesis-topologies) · [What I built](#what-i-built-and-evaluated) · [Data and reproduction](#reproduce-the-table-summary) · [Research portfolio](README.md)

## Original thesis topologies

The original thesis figures show where the controller, sink and sensor motes sit in the three designs. Individual Cooja simulations could use different mote placements.

![Original single-hop mesh scenario diagram from the thesis](topologies/farida-topology-7-2.png)

**Figure 7.2 · Single-hop mesh, printed page 81.** The sink connects the Java controller to the wireless motes. In this design, each sensor mote can reach the sink directly.

<details>
<summary>Figures 7.3 and 7.4 · Original multi-hop layouts</summary>

![Original multi-hop topology 1 scenario diagram from the thesis](topologies/farida-topology-7-3.jpg)

**Figure 7.3 · Multi-hop topology 1, printed page 82.** The arrangement includes sensor motes that relay traffic towards the sink.

![Original multi-hop topology 2 scenario diagram from the thesis](topologies/farida-topology-7-4.jpg)

**Figure 7.4 · Multi-hop topology 2, printed page 83.** A second arrangement for studying how relay paths affect routing performance.

</details>

## What I built and evaluated

- **A controller-side research prototype.** The Java controller maintained a network view using reports from Contiki motes. FARIDA compared recent observations with a reference view and used that comparison to inform a controller-level response.
- **A path from observation to enforcement.** The design separated what the motes reported, how the controller interpreted it, and how the network applied a controller decision. This made each part of the design inspectable in the simulated setting.
- **A simulation and measurement workflow.** I compared single-hop and multi-hop network arrangements in Cooja and recorded packet delivery and convergence. The thesis also discusses routing delay and control traffic.

```mermaid
flowchart LR
    A["Contiki motes<br/>Local network observations"] --> B["Java controller<br/>Reference and current network views"]
    B --> C["FARIDA<br/>Controller-level comparison and decision"]
    C --> D["Network response<br/>Simulated enforcement"]
```

Conceptual view adapted from the thesis. SDN-WISE, Contiki and Cooja are upstream projects. FARIDA was the thesis prototype on top of that foundation. [SDN-WISE original research](https://hdl.handle.net/20.500.11769/73380) · [Contiki and Cooja](https://github.com/contiki-os/contiki/wiki/An-Introduction-to-COOJA)

## How a low-power IoT network routes traffic

A wireless sensor node, or mote, can pass a packet to a neighbour within radio range. A relay takes over if the sink is out of reach. The packet travels one hop at a time, and the sink connects the wireless simulation to the Java controller. A change in a single link can interrupt several traffic paths, which is why I compared delivery, delay and control traffic across single-hop and multi-hop layouts.

I studied **RPL** as a point of comparison for my SD-IoT routing design. RPL groups IPv6 routes around a root in a low-power and lossy network. A node's Rank describes its relative position in that graph. Traffic towards the root passes through parents of successively lower Rank. The archived FARIDA implementation used SDN-WISE packet types on Contiki Rime and gave the controller a network-wide view for route selection. [IETF RPL specification](https://www.rfc-editor.org/rfc/rfc6550.html) · [SDN-WISE project](https://sdnwiselab.github.io/)

## Intrusion detection and prevention design

- **Detection at the controller.** Use reports from motes to compare recent routing observations with a reference view. A change merits investigation because ordinary link variation and node movement can alter the topology too.
- **Prevention in the network.** Study how Contiki motes apply a controller decision to isolate a suspect node. A mistaken isolation can interrupt traffic from otherwise healthy nodes when they depend on that relay.
- **Evaluation.** The thesis measured network performance across three topologies. Independent scenario labels would let a follow-on study measure false alerts, incorrect isolation, time to enforcement and packet delivery after response.

## What survives in the code archive

| Research artifact | Evidence in the archive |
| --- | --- |
| Java controller and graph | `Controller.java` and `NetworkGraph.java` are byte-identical between the July implementation archive and the performance snapshot. The upstream integration already contains the Cooja bridge, topology graph and basic path selection. FARIDA explored comparing reference and current observations and coordinating a response from the controller. |
| Contiki node project | The node build uses Contiki's Rime stack and SDN-WISE packet types. The thesis compares the routing concepts with RPL. The archived prototype itself follows the SDN-WISE-derived implementation. |
| Experiment tooling | Cooja scenario files, versions of the Java measurement tool (`ScriptSDNWISE.java`) and a workbook covering convergence, packet loss, control overhead, rule installation and delay survive. Differences between snapshots mean the exact source and settings for each thesis result still need reconciling. |

[Upstream SDN-WISE controller integration](https://github.com/hieunq95/sdn-wise-trickle/tree/master/contiki/tools/sdnwise-controller)

## Routing threats I studied

| Topic | Evidence in the MSc thesis |
| --- | --- |
| Sinkhole defence | Chapter 6 describes the controller-side defence and coordinated response in the simulated network, printed pp. 64 to 70. |
| HELLO flood | Section 6.8 documents a simulation scenario for signalling and neighbour-discovery risk, printed p. 69. |
| Blackhole, rank attacks and denial of service | Chapter 3 discusses these in prior work, printed pp. 36 and 38. |
| Wormhole, Sybil and ID cloning | Chapter 9 identifies these as potential extensions, printed p. 109. |

I learned to trace a route decision back to node observations and investigate whether variation came from the network or the measurement. To justify a defensive response, the controller needs enough evidence to distinguish an ordinary connectivity change from a security problem. Chapter 8 reports routing performance, and the archived results do not provide per-threat detection or mitigation metrics. [IETF routing threat terminology (RFC 7416)](https://www.rfc-editor.org/rfc/rfc7416.html)

### What the recovered archive supports

The archive contains a single-hop Cooja performance scenario and separate regular and simulation test node trees. The performance records include 32 text log files across 11 run directories, with alternate exports of some runs. The workbook covers convergence, packet loss, control overhead, rule installation and delay. The recovered records do not map those measurements to individual attack scenarios. The wormhole paper preserved with the thesis is a literature reference. Chapter 9 identifies wormhole coverage as future work.

## What the thesis recorded

Table 8.2 reports packet delivery for **eight simulated Tmote Sky motes**, **30-minute simulations** and **ten reported entries per topology**. The simulator's transmission and reception success settings were idealized at 100%. The means below are descriptive calculations from those entries.

| Simulated topology | Mean packet delivery | Observed range |
| --- | ---: | ---: |
| Single-hop mesh | 98.995% | 97.61% to 100.00% |
| Multi-hop arrangement 1 | 73.092% | 68.09% to 77.14% |
| Multi-hop arrangement 2 | 79.677% | 73.80% to 82.38% |

The text below the original table describes the two multi-hop means as 65% to 75%. The second column of multi-hop results gives a mean of 79.677% when calculated from the ten listed values. Figure 7.4 also shows a four-hop path, while the nearby text gives conflicting hop counts. A fresh simulation would need to record the actual paths and link each run to the exact scenario, controller and firmware revisions.

### Reproduce the table summary

Run this command from the repository root with Python 3.11 or later:

```text
python -B research/farida_summary.py research/farida-table-8-2.json
```

The [Python calculator](farida_summary.py) reads the [Table 8.2 transcription](farida-table-8-2.json) and reports the count, mean and observed range for each topology. It recalculates the summary from the reported percentages. A Cooja rerun, packet-weighted aggregate and detection accuracy require separate evidence.

```text
Single-hop mesh       10 observations   98.995% mean
Multi-hop layout 1    10 observations   73.092% mean
Multi-hop layout 2    10 observations   79.677% mean
```

### Handling ordinary topology changes

I checked mote availability across the three topologies and measured how long the controller took to register a mote being removed or added. I used the controller's online and offline status and its network graph to observe the changes. These tests helped me examine how the controller responds to routine topology changes, which can also produce anomalies. See Chapter 8, printed pages 103 to 107, including Tables 8.14 and 8.15.

The table shows why topology needs to be part of the experiment design. Packet delivery differed across the three arrangements before drawing any conclusion about a security control. Table 8.1 also records an anomalous convergence result. The thesis identifies clock synchronization and controller startup as possible contributors. The recovered source and measurement files include differing configurations that still need to be matched to individual runs. The values here describe the archived simulation and have not been independently reproduced. Detection accuracy, false isolation and deployment performance remain separate questions.

## Research direction: machine learning for routing defence

My follow-on research proposal explored energy-efficient IoT security using machine learning alongside software-defined networking. I proposed a separate evaluation in environments using RPL and 6LoWPAN. This direction grew out of the FARIDA prototype.

1. **Recover one reference experiment.** Tie a controller revision, firmware, Cooja scenario and measurement record to the same run. Establish a reusable baseline for delivery, delay and control overhead.
2. **Compare a model with the original rules.** In an offline simulation study, try a simple, interpretable model that flags observations for human review. Separate whole runs and topologies between training and evaluation to avoid reporting results on near-duplicates.
3. **Test the cost of errors.** Include legitimate changes in node availability, connectivity and load. Report false alerts, triage delay and resource cost. Measure detection only with independently labelled examples and keep response decisions under human review.

## Thesis and source notes

Abdullah Bin Zarshaid. *Secure Centralized SD-IoT Routing in IoT Based Network*. MSc thesis, FAST-NUCES. See Chapter 6 for the FARIDA design, Chapter 7 Figures 7.2 to 7.4 for the scenario layouts, and Chapter 8 Tables 8.1 and 8.2 for convergence and packet delivery (printed pages 89 and 90).

[FARIDA on my personal website](https://www.abdullahzarshaid.com/work/farida/) · [Personal research portfolio](https://www.abdullahzarshaid.com/research/)

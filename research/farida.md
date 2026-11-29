# FARIDA: Controller-assisted security for low-power IoT routing

**Abdullah Bin Zarshaid · MSc thesis project · FAST-NUCES, Karachi · 2019**

**FARIDA** stands for **Fast Accurate Robust Intrusion Detection Application**, the name given to the prototype in the thesis.

In a low-power IoT network, each sensor sees only part of the network. In my MSc thesis, I explored whether a software-defined controller could combine those observations, support routing decisions, and share a response without moving all of the analysis onto the sensors. The result was FARIDA, a research prototype built on an SDN-WISE-derived stack.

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

Conceptual view adapted from the thesis. SDN-WISE, Contiki and Cooja are upstream projects. FARIDA was the thesis prototype on top of that foundation. [SDN-WISE original research](https://www.iris.unict.it/handle/20.500.11769/73380) · [Contiki and Cooja](https://github.com/contiki-os/contiki/wiki/An-Introduction-to-COOJA)

## What the thesis recorded

Table 8.2 reports packet delivery for **eight simulated Tmote Sky motes**, **30-minute simulations** and **ten reported entries per topology**. The simulator's transmission and reception success settings were idealized at 100%. The means below are descriptive calculations from those entries.

| Simulated topology | Mean packet delivery | Observed range |
| --- | ---: | ---: |
| Single-hop mesh | 99.0% | 97.61% to 100.00% |
| Multi-hop arrangement 1 | 73.1% | 68.09% to 77.14% |
| Multi-hop arrangement 2 | 79.7% | 73.80% to 82.38% |

The table shows why topology needs to be part of the experiment design. Packet delivery differed across the three arrangements before drawing any conclusion about a security control. Table 8.1 also records an anomalous convergence result. The thesis identifies clock synchronization and controller startup as possible contributors. The recovered source and measurement files include differing configurations that still need to be matched to individual runs. The values here describe the archived simulation and have not been independently reproduced. Detection accuracy, false isolation and deployment performance remain separate questions.

## What I would test next

1. **Recover one reference experiment.** Match a controller revision, mote firmware, Cooja scenario, run identifier and measurement record. Record the versions and declare the units before comparing results.
2. **Measure benign network behaviour first.** Use a common clock and independent seeds to compare delivery, delay and control traffic across topology and load changes. Publish per-run summaries with uncertainty.
3. **Evaluate the defensive decisions separately.** On approved synthetic test material, measure how often a legitimate network change leads to an incorrect isolation decision, how long decisions take, and how much control traffic they cost.

## Thesis and source notes

Abdullah Bin Zarshaid. *Secure Centralized SD-IoT Routing in IoT Based Network*. MSc thesis, FAST-NUCES, Karachi, 2019. Based on the archived 26 November 2019 submission copy. See Chapter 6 for the FARIDA design, Chapter 7 for the simulation methods, and Chapter 8 Tables 8.1 and 8.2 for convergence and packet delivery (printed pages 89 and 90).

[Personal research portfolio](https://www.abdullahzarshaid.com/research/)

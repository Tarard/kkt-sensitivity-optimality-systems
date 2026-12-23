# Public robotics data for optimality and control research

Curated 2026-12-23. This is a reproducibility index for studying physically distorted observations and dynamics, actuator degradation, constraint switching, and control-relevant information. It is not a new benchmark result or evidence of robot control performance. Source data remain with their original authors; this directory stores URLs, SHA-256 checksums, analysis scripts, and small derived summary tables only. No raw-data redistribution or personal/unpublished data.

## Start here: arm telemetry already inspected

| Dataset | Download / authors | Signals and use | Status / caveat |
|---|---|---|---|
| Neural Actuation Dataset (NAD; Dou et al.) | [Hugging Face](https://huggingface.co/datasets/frankzydou/NAD), [RSS project](https://people.csail.mit.edu/frankzydou/projects/NeuralActuator/index.html); MIT | OMX, SO-101 and Franka; joint signals, leader commands, current/velocity, and link torque on Franka, some force labels. All eight Parquet splits (485 records; 417,146 rows), ~16 MB. | Downloaded and analyzed. OMX mechanical restriction is not motor damage. Hand-led commands differ across records. Franka logged targets can lag movement; one duplicate pair crosses the split. |
| UR5 position degradation (NIST) | [NIST data and header](https://www.nist.gov/el/intelligent-systems-division-73500/degradation-measurement-robot-arm-position-accuracy) | 125 Hz target/actual joint positions and velocities, current, estimated/commanded torque, temperature, TCP data. Separate independent pose-deviation workbook provided by NIST. | Six half-speed logs (two payloads × three recordings) + header downloaded; 95 matched path segments. Raw target time series slightly differ; pose metrology pairing not verified. Full-speed and cold-start logs not downloaded. |

### Reproduce

From this directory, in Python 3.11+ (validated using Python 3.12.16):

```sh
python -m pip install -r requirements.txt
python download.py --dataset all
python download.py --verify-only
cd nad
python analyze.py
python match.py
python prediction.py
python support.py
python support_q3only.py
python franka_lift.py
cd ../nist
python compare.py
```

The downloader retrieves the precise 15 artifacts (~97 MB total) recorded in [manifest.json](manifest.json), checks byte sizes and SHA-256, and refuses to replace mismatches. All 15 files were freshly downloaded and their checksums verified on 2026-12-23. It does not retrieve videos or larger prospective datasets. Use `--dataset nad` or `--dataset nist` separately. The original source NIST CSVs are Python tuple logs rather than ordinary tabular CSVs; the analysis parser uses literal parsing, not evaluation of code. The scripts intentionally use the release's splits; the duplicate warning in the notes is important. Results are exploratory and frame-level observations are correlated. No requirement to download any dataset until needed.

### Results already obtained

- [NAD first-pass findings](nad/RESEARCH_NOTE.md): trajectory summaries and baseline short-horizon prediction. Current features modestly improve held-out command-conditioned prediction; an additional residual fit performs worse.
- [NAD support check](nad/SUPPORT_NOTE.md): none of 332 held-out windows meet strict joint-state/command overlap across both modes with three supporting trajectories. One-joint matching misleadingly looks better.
- [Franka load exploration](nad/FRANKA_NOTE.md): increased torque and position discrepancy as load increases; timing of logged target excludes using it as dynamic reference.
- [NIST matched paths](nist/NOTE.md): six recordings and 95 matched segments, close geometry but 1.5–1.9% timing differences across loads. Path 3 joint-2 current RMS 3.29→4.33, all-joint position RMS discrepancy ~0.0071→0.0092 degrees. Not a causal or counterfactual controller test.
- Small derived CSV summaries in [results/](results/), with original source links and caveats above. Scripts regenerate their fuller intermediate outputs locally; original raw files are excluded from Git.

## High-priority candidates: not downloaded or validated here

| Dataset | Original source and contents | Why / qualification |
|---|---|---|
| ME-AD — Mitsubishi Electric Research Laboratories, Giacomuzzo et al. (2026) | [Zenodo v1](https://zenodo.org/records/20817531), [paper](https://doi.org/10.1016/j.rcim.2026.103453), [lab page](https://www.merl.com/research/downloads/ME-AD); CC BY-SA 4.0. About 10.8 GB archive; ~17,000 cyclic manipulation records, ~280 Hz q, dq, ddq and torque on six joints. | Highest priority for real progressive actuator deterioration. Actual run-to-failure data rather than simulated fault injection. Full commanded target/input channels, matching across operation profiles, and independence of torque readings not verified. Paper evaluates diagnosis, not adaptive control. |
| PACE, Bjelonic & Hutter (ETH, 2025) | [ETH research collection](https://www.research-collection.ethz.ch/items/ea53e17a-76eb-460f-81ba-6e65f7078539), [code](https://github.com/leggedrobotics/pace-sim2real); dataset CC BY 4.0, ~2.2 GB. Drive, joint, leg and locomotion tests. | Useful for physically interpretable actuator identification and simulator calibration. No claim that degradation or control switching is covered. |
| Unitree Go2 state estimation (DFKI, DLR, Bremen) | [Zenodo v1](https://zenodo.org/records/19336009). ROS2 Humble: 9 indoor and 18 outdoor trajectories, IMU/leg odometry at 1000 Hz, Vicon or RTK/GNSS reference. | Useful for contact/state-estimation error and synchronized telemetry. Raw bags not inspected; verify other channels and clock alignment before analysis. |

Download these larger sets from their source pages only when needed; check space, terms, file integrity and exact record versions. ME-AD includes pickle files: prefer raw CSVs unless processed assets can be safely verified; do not execute untrusted serialized objects.

## Other publicly available sensor data checked in exploratory work

- [DEissen / floor-type-detection-dataset](https://github.com/DEissen/floor-type-detection-dataset), Unitree Go1. Earlier exploratory contact event tests used two logs under `measurement_25_07__15_03` and IMU/body motion/contact force observations. Higher-order finite differences did not consistently outperform first differences when matching temporal windows and accounting for duplicate readings. Contact event labels are force proxies, not ground-truth noise events; results do not prove a control benefit.
- [MichaelMarav / ProbabilisticContactEstimation](https://github.com/MichaelMarav/ProbabilisticContactEstimation). Earlier soft-pad / oily-floor contact exploratory tests also did not establish a stable high-order advantage. Raw source and data access are linked upstream; no reproduction script or exact input hashes for these earlier tests are archived here.

Observe each upstream license when using or redistributing its data. This index does not relicense any upstream files.

## Research protocol

First identify a physical failure and control requirement; distinguish sensor measurement error, actuator response, and external perturbations. Establish whether the same starting state and commanded trajectory are repeated. Hold out entire runs and configurations, check duplicate records and sampling clocks, and verify independent physical reference measurements. Measure control-relevant uncertainty and compare against conventional control / identification baselines. Do not infer the feasibility of an untried input from observational tracking data. Any safety or closed-loop claim requires independent validation.

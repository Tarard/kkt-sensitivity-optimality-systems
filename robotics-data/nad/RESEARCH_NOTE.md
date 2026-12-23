# NAD first-pass research, 2026-12-23

Source: https://huggingface.co/datasets/frankzydou/NAD (MIT; see upstream dataset card). Paper/project: https://people.csail.mit.edu/frankzydou/projects/NeuralActuator/index.html . The downloader retrieves all eight tabular Parquet splits for 485 released trajectory records, 417,146 rows: OMX 350/318,692; SO-101 100/65,916; Franka 35/32,538. OMX nominal trajectories may appear in multiple labeled subsets; these are not 485 independent trials. No video or raw CSV copies. Scripts run using Python numpy/pandas/scipy/scikit-learn/pyarrow. Run from this directory.

## Research question
Can feedback control remain effective when commanded actuator behavior, physical dynamics, and sensor measurements are distorted but constrained by physics? Which distortions are control-relevant, and which are distinguishable given telemetry? Separate observation uncertainty from unmodeled actuator dynamics and external disturbances. Do not equate motor condition with actual damage: the NAD restriction is a rubber-band load applied to joint 3. No independent torque or sensor noise ground truth for OMX/SO-101.

## Experiment 1: condition vs tracking and current
`python analyze.py`: each trajectory contributes one summary. Nominal/controlled-restriction pairs for empty/200 g; 10 trajectories per group. Joint 3 MAE deg / mean absolute current mA (equal weighting over trajectories): empty nominal 0.744/150.890; restricted 0.797/163.188. 200g nominal 0.999/196.730; restricted 0.813/158.809. Mean durations vary 26.108 vs 19.241 s and 22.615 vs 16.826 s: task phases/command distributions confound comparisons. Simple logistic using trajectory error and current, training on one payload and evaluating other, AUC .09/.37 depending direction; not a fair reproduction of the paper's temporal model and not proof of intrinsic non-identifiability. `match.py` demonstrates highly variable support overlap when matching on four positions/velocities and third joint goal error; no robust condition separation established. Normal empty trajectories are reused exactly across subsets, so don't mix them between train/test.

## Experiment 2: prediction across restricted operation
`python prediction.py`: direct ridge prediction of future joint-3 angle displacement from current position/velocity, target error and PLANNED future target at selected horizon for joints 1–4, optionally current of joints 1–4. This is offline command-conditioned forecasting, not a closed-loop controller. No future measured state or current used. Train on normal training trajectories of motor-condition subset, test on authors' held-out validation and test trajectories (two traces per condition/payload; overlapping sample windows are not independent). For adaptation, fit a ridge residual head using restricted train/001 from both payloads; do not use test for fitting. At h=30 (~0.51 s, nominal 17 ms), MAE degrees:

| condition | hold current position | planned target at horizon | kinematic | +current | +current with residual adaptation |
|--|--:|--:|--:|--:|--:|
| empty nominal | 1.538 | 0.724 | 0.162 | 0.151 | 0.244 |
| 200g nominal | 0.640 | 0.975 | 0.175 | 0.167 | 0.252 |
| empty restricted | 0.507 | 0.718 | 0.144 | 0.130 | 0.140 |
| 200g restricted | 0.907 | 0.826 | 0.153 | 0.140 | 0.161 |

Current features yield modest short-horizon prediction improvements, and one-batch residual adaptation actually worsens prediction on these held-out trials. Nominal-trained predictor generalizes in these limited conditions, so do not claim a new controller is necessary on this basis. Consider more severe/varied and genuinely matched conditions, independent reference sensors, excitation, intervention data, force constraints and energy/actuator authority as a subsequent study.

A physical model: M(q)ddq+C(q,dq)dq+g(q)=tau_a+J(q)^T f_ext. Without independent measurements or structural priors, the transformation (tau_a,f_ext)->(tau_a+J^T delta,f_ext-delta) leaves the same dynamics. This is an identifiability limitation, not a claim that the dataset proves all faults are indistinguishable. Control might remain possible if all observationally compatible models admit common stabilizing/safe actions; investigate the robustness/feasibility margin, not just tracking prediction accuracy. The source paper itself warns that its implicit torque surrogate need not identify physical actuator torque.

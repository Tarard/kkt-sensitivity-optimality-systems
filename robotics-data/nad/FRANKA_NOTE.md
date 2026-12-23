# Franka lift-and-hold: descriptive load comparison
Source: https://huggingface.co/datasets/frankzydou/NAD (Franka Parquet splits), MIT license.
Run franka_lift.py from this folder. 35 labeled records (7 per payload, 200–600 g); 200_006 and 200_007 have identical analyzed arrays across splits, so the nominal held-out 200g record is not independent. Do not claim a held-out predictive test. The plot is descriptive.
 
Important data limitation: logged cmd_pos updates occur AFTER the actual movement in these files, e.g. 200_001 moves around 4.3–7.2 s, and the large logged setpoint step appears 7.92 s. vel_d2 is zero during the lift. The continuous commanded trajectory is therefore not verified from these columns. We cannot calculate dynamic tracking error or assert identical inputs in these data. Nor is the measured-minus-commanded torque necessarily torque error (gravity compensation and signal definitions need verification).
 
Compare stationary windows 2.0–2.5 s and +0.30 to +0.50 s relative to the large negative joint-2 logged setpoint step. The largest initial seven-joint pairwise position difference is 1.94 degrees, maximum initial speed 0.60 deg/s; the largest final logged target difference is 1.54 degrees. Median across labeled records, 200g to 600g:
- Final seven-joint RMS difference from logged setpoint: 0.062 -> 0.234 deg.
- Joint 2 link torque magnitude: 19.06 -> 20.96 Nm.
- Joint 2 signed motor-link angle magnitude: 0.0764 -> 0.0834 deg.
- Joint 2 maximum measured torque magnitude over [-4.1,0] s before logged target update: 33.99 -> 35.84 Nm.
 
The load association is consistent even in the final quasi-static window, but not a causal isolation of load from pose, and the logged target may be a post-hoc position reference. Not a degraded actuator experiment, no external absolute ground truth, no prescribed controller change, no reachability or noise-separation result. Need time-indexed desired trajectory / control command, independent torque or pose feedback, and carefully repeated initial state across known interventions. NIST UR5 preprogrammed experiments are a candidate; inspect raw logs before claiming command matching.

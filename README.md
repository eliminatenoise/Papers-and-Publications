# Papers & Publications

<!-- READ ONLINE -->
| Paper | Read online | PDF |
| --- | --- | --- |
| **Brain2Body** | [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/brain2body-simple.html) · [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/brain2body-technical.html) | [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/brain2body-simple.pdf) · [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/brain2body-technical.pdf) |
| **NeuroTranslation** | [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html) · [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html) | [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.pdf) · [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.pdf) |

In Brain2Body, [guidance options](https://eliminatenoise.github.io/Papers-and-Publications/papers/brain2body-simple.html#guidance-options) distinguish information a learner uses from help that physically moves the hand. In NeuroTranslation, [the simulated handle](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#handle-spike) shows how calculated forces affected a sensory forecast in one recording.

In a [human reaching study](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#human-wrist-coverage), the forecast circle grew wider with added model features. It covered more wrist positions. The score worsened because it also accounted for the extra width. [Methods and paired results](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#human-wrist-coverage)
<!-- END EDITIONS -->

**NeuroTranslation proposes how a brain could direct a body with different anatomy, including a robot.** It examines a physics engine's role in training and deployment, the recordings needed to test the full movement and feedback loop, and results from a simulated arm. **Brain2Body** asks how to tell whether someone has learned a movement they previously needed help to perform.

The Simple editions explain the work step by step. The Technical editions give the methods and results in more compact form.

## NeuroTranslation

A hand and a two-jaw gripper can lift the same cup using different movements. The paper describes how a model could learn that task from brain, muscle, movement and force data, check a command against the receiving body's mechanics, then use feedback to correct the next command. Earlier studies demonstrated robotic control across distance and the benefit of returning touch information. The proposed advance is to make transfer work across unfamiliar bodies and tasks. [Remote control study](https://doi.org/10.1038/35042582) · [Robotic touch study](https://doi.org/10.1126/science.abd0380)

In one wrist study, holding the last angle gave 7.92° of error a quarter of a second later. Using recent angles and the time since the cue reduced it to 4.05°. Adding scalp electrical readings raised it to 4.52° on the same three people. That comparison puts a number on the value of the extra recording. NDT3 addresses a related task using spikes recorded inside the brain. The wrist study uses its own recordings and scoring rule. [Wrist results and methods](https://github.com/eliminatenoise/NeuroTranslation/tree/main/benchmarks/wrist-pointing-temporal) · [NDT3 paper](https://papers.nips.cc/paper_files/paper/2025/file/a00000e6a2208172700510bcd69d48e9-Paper-Conference.pdf)

For seven people performing the same guided task, a model reading recent motion and measured torque forecast wrist torque 300 ms ahead with a mean error of 0.633 N·m. Repeating the latest torque gave 0.809 N·m. The gain averaged 0.176 N·m per person (95% interval from resampling the seven people, 0.120 to 0.248 N·m; 7,033 scored windows). With surface muscle readings added, the mean error was 0.709 N·m: 0.076 N·m more on average, with a 95% interval from 0.010 N·m less to 0.213 N·m more. [Technical results](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#wrist-torque-forecast) · [Simple results](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#wrist-torque-forecast).

A simulation replayed measured lift forces from one person's 18 lifts against a virtual block. Adding a frozen five-pass EEG forecast to the grip controller lowered actuator drive but led to more two-millimetre slips in five of six tested conditions and a tie in one. In a separate treadmill study, body weight alone estimated vertical load more closely than a model combining walking speed and muscle rhythm at the speed omitted from fitting: the mean errors in eight people were 17.04 N and 23.02 N. Neither comparison reports an interval. Grip comparison: [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#grip-block-motion) · [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#grip-block-motion). Treadmill comparison: [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#treadmill-load-reference) · [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#treadmill-load-reference).

The paper proposes checking how well forecast probabilities match measured slip rates when sensor readings are late or missing. The test reports how often the controller issues a forecast and assesses changes to the controller separately. [Technical protocol](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#forecast-calibration) · [Simple protocol](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#forecast-calibration)

Recent ultrasound lengths beat both five-pass forecasts at all eleven walking paces. In a separate study, a compact model forecast heel height with less error than the frozen five-pass model for all six walkers at a treadmill setting left out of fitting (5.761 versus 7.457 mm with heel-to-belt distance). [Technical results](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#heel-position-forecast) · [Simple results](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#heel-position-forecast)

In one macaque recording, hand position and handle force helped restore 32 of 49 shuffled neural channel names after 16 calibration trials. [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#channel-assignment) · [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#channel-assignment).

On a separate day from the same macaque, correcting the simulated forces reduced hand forecast error from 2.126 to 2.022 mm. The trials left the difference from direct position correction unresolved. [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#handle-physics) · [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#handle-physics).

Motion-only forecasts trained on Han transferred differently to two other macaques. A separate motion-and-force model reduced error by 0.219 mm against a linear baseline in the first 200 ms after a recorded disturbance. [Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#handle-transfer) · [Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#handle-transfer) · [Results](https://eliminatenoise.github.io/Papers-and-Publications/papers/handle-transfer-results.json) · [Try the Han handle experiment](https://eliminatenoise.github.io/NeuroTranslation/area2-handle-dynamics/).

NDT3 forecasts helped train the last step of NeuroTranslate 0.1 on macaque L. Normalized muscle-forecast error fell by 14.4% against fitting to recordings alone. On macaque X, the existing model gave smaller errors than L's transferred readout. The comparisons used previously studied recordings. [Technical results](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html#ndt3-readout-transfer) · [Simple results](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html#ndt3-readout-transfer).

[Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-technical.html) · [Download PDF](https://raw.githubusercontent.com/eliminatenoise/Papers-and-Publications/main/papers/neurotranslation-technical.pdf)

[Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/neurotranslation-simple.html) · [Download PDF](https://raw.githubusercontent.com/eliminatenoise/Papers-and-Publications/main/papers/neurotranslation-simple.pdf)

## Brain2Body

Bouton and colleagues linked brain recordings to forearm stimulation to enable hand movement. Lorach and colleagues linked brain recordings to spinal stimulation for walking and also reported improved walking with the interface switched off. Brain2Body proposes a test of teaching. Its piano experiment compares learners given guidance with learners given equal practice, then tests what they can play after guidance stops and on an unfamiliar task. The paper sets out the experiment and the evidence it would take to show lasting learning. [Hand movement study](https://doi.org/10.1038/nature17435) · [Walking study](https://doi.org/10.1038/s41586-023-06094-5)

[Technical](https://eliminatenoise.github.io/Papers-and-Publications/papers/brain2body-technical.html) · [Download PDF](https://raw.githubusercontent.com/eliminatenoise/Papers-and-Publications/main/papers/brain2body-technical.pdf)

[Simple](https://eliminatenoise.github.io/Papers-and-Publications/papers/brain2body-simple.html) · [Download PDF](https://raw.githubusercontent.com/eliminatenoise/Papers-and-Publications/main/papers/brain2body-simple.pdf)

## Backslash of the Brain

Use the atlas to locate structures discussed in the papers. It adds guided routes for sensing and movement to labelled brain surfaces, microscope sections and organ models. The routes explain published anatomy. The experiments in the papers supply separate evidence about function.

[Read the atlas](https://eliminatenoise.github.io/Interoceptomics/atlas/backslash/atlas.pdf) (PDF)

[Open the 3D atlas](https://eliminatenoise.github.io/Interoceptomics/atlas/backslash/)

## Downloads and sources

- [Download the offline articles, PDFs and study files (ZIP)](https://raw.githubusercontent.com/eliminatenoise/Papers-and-Publications/main/downloads/NeuroTranslation-Brain2Body-Papers.zip).
- [Download the manuscript source and build instructions (ZIP)](https://raw.githubusercontent.com/eliminatenoise/Papers-and-Publications/main/downloads/NeuroTranslation-Brain2Body-Papers-Source.zip). The archive includes the editable TeX files, bibliography, figure, fonts and builders for HTML and PDF.
- [Check the download hashes](https://github.com/eliminatenoise/Papers-and-Publications/blob/main/SHA256SUMS).
- [Find the recordings and results for each NeuroTranslation study](https://github.com/eliminatenoise/NeuroTranslation/tree/main/papers).
- [See the atlas methods and credits](https://github.com/eliminatenoise/Interoceptomics#backslash-of-the-brain).

The project dedicates its rights in the paper text to the public domain under [CC0 1.0](https://github.com/eliminatenoise/Papers-and-Publications/blob/main/LICENSE). The datasets, cited publications, software and fonts retain their own terms. [Credits and licences](papers/NOTICE.md).

The earlier NeuroTranslation download addresses are compatibility copies for existing citations. Each paper release checks those copies against [the canonical file hashes](https://github.com/eliminatenoise/Papers-and-Publications/blob/main/SHA256SUMS).

[Machine-readable resources (JSON)](https://eliminatenoise.github.io/Papers-and-Publications/agent-resources.json)

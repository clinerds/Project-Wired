# Project W.I.R.E.D

**Wiring-Induced Reflexes in Embodied Drosophila**

A small-scale, from-scratch replication of the "fruit fly connectome plays Doom" idea. The plan is to build a simple spiking-neuron simulation in Python, put it inside a tiny game world, wire it with real fruit fly connectome data, and finish with a research paper.

The paper direction is an **ablation / parameter-sensitivity study** on a small connectome-constrained circuit: which neurons or parameters does a behavior actually depend on, and does the *real* wiring matter compared to shuffled wiring?

> This README is generated from the project's task tracker. Status is as of **29 November 2026**.

---

## The idea in plain words

A connectome is a complete wiring diagram of a brain: which neuron connects to which, and how strongly. A spiking-neuron simulation takes that wiring and runs it as a network of simple "leaky integrate-and-fire" neurons. If you feed such a network a world to sense (eyes) and a way to act (motors), you get a **closed loop**: world → eyes → wiring → motors → movement → world.

WIRED builds that loop in small, checkable steps: hand-wired toy fly first, real neurons later, experiments last.

---

## Progress at a glance

| Phase | Name | Done | Total |
|---|---|---|---|
| P0 | Setup | 4 | 4 |
| P1 | Foundations (neuron → closed loop) | 9 | 11 |
| P2 | Learning (matrices, ML, plasticity) | 0 | 8 |
| P3 | Doom-like world | 0 | 6 |
| P4 | Real wiring (connectome data) | 0 | 10 |
| P5 | Experiments | 0 | 8 |
| P6 | Paper | 0 | 8 |
| | **Total** | **13** | **55** |

Currently working on: **P1.10** (break it and flip it). Run 1 (baseline) is done, runs 2–4 are next.

---

## Completed tasks

### P0: Setup

| Task | Completed | What was done |
|---|---|---|
| **P0.1** Check Python is installed | 14 Oct 2026 | Confirmed Python runs from the terminal, so the interpreter is ready before creating a virtual environment. |
| **P0.2** Create the wired folder and editor setup | 14 Oct 2026 | Created the project folder and opened it in a code editor, giving the code and experiments one dedicated workspace. |
| **P0.3** Virtual environment + numpy + matplotlib | 14 Oct 2026 | Created a project-local virtual environment and installed NumPy (for arrays and weight matrices later) and Matplotlib (for plotting results). Keeps dependencies isolated and the project reproducible. |
| **P0.4** Git + GitHub repo | 14 Oct 2026 | Set up Git and the GitHub repository. Version control tracks experimental changes and supports reproducibility for the paper. |

### P1: Foundations

**P1.1 Python refresher** (19 Oct 2026)
Refreshed only the Python the neuron code uses: classes, `__init__`, `self`, functions, `for`/`range` loops, `if/else`, and the conditional expression `a if condition else b`. Enough to read and modify the early WIRED code without a full Python course.

**P1.2 Core vocabulary** (19 Oct 2026)
Reviewed the terms the simulation depends on:
- **Neuron**: a cell or model unit that processes signals
- **Synapse**: a connection through which one neuron influences another
- **Spike**: a brief output event when a neuron fires
- **Weight**: the strength (and, in a signed model, direction) of a connection
- **Threshold**: the voltage a neuron must reach to fire
- **Excitatory / inhibitory**: input that makes the receiver more / less likely to fire

**P1.3 Leaky integrate-and-fire neuron** (20 Oct 2026)
Learned the LIF model. Each step the voltage leaks, input is added, and the neuron checks whether it hit the threshold. `TAU` controls how fast voltage leaks, `THRESH` is the firing level, `v` is the current membrane voltage, and the voltage resets to zero after a spike. Key point: a neuron integrates input over time instead of reacting to a single instant.

**P1.4 BUILD, Stage 1: a single neuron** (22 Oct 2026, `neuron.py`)
Built a `Neuron` class that tracks voltage, whether it spiked, and a spike count. With `TAU = 20`, `THRESH = 1.0`, `push = 0.08` over 200 steps, it spikes at steps 19, 39, 59 … 199 as expected. Also tried other input strengths to see how firing changes.

**P1.5 BUILD, Stage 2: two neurons, one wire** (29 Oct 2026)
Connected an eye neuron to an output neuron with weight 0.7. Over 200 steps the eye spiked 37 times and the output neuron 18 times. Tested weight 1.0 too. Takeaway: a connected neuron does not fire for every incoming spike; voltage, threshold and weight decide.

**P1.6 BUILD, Stage 3: the 4-neuron fly with crossed wiring** (29 Oct 2026)
Built `left_Eye`, `right_Eye`, `left_Motor`, `right_Motor`, wired crosswise (left eye drives right motor and vice versa, weight 1.0). Verified all four cases:

| Light | Result |
|---|---|
| Left only | Right motor spikes, left motor silent |
| Right only | Left motor spikes, right motor silent |
| Both sides | Both motors spike |
| None | Nothing spikes |

These results validate the behavior of the simplified model, not real fly biology.

**P1.7 LEARN: what a closed loop is** (30 Oct 2026)
Learned open loop vs closed loop. In a closed loop, movement changes the situation, which produces new sensory input, which affects the next action. A closed loop does not by itself mean intelligence or learning: even a fixed circuit can use feedback. Understanding was checked with two questions, both answered correctly.

**P1.8 BUILD, Stage 4: closed loop with a moving threat** (17 Nov 2026, `stage4.py`)
First time the whole system runs as a loop. Done in stages:
- **Threat**: moves on a sine wave; distance uses `abs` so it is never negative.
- **A. Boundary trapping fix**: when the fly is cornered against a wall it makes a committed dash past the threat (`DASH_SPEED`), so it no longer stays pinned.
- **B. Sensory input**: threat position becomes a left-strength and right-strength, `1 / (1 + distance)`, given to the side the threat is on. Closer threat means a bigger push.
- **C. Wiring and neurons**: reuses the P1.6 four-neuron crossed-wiring fly inside the loop, fed by the sensory strengths.
- **D. Motor output**: left/right motor spikes now move the fly (`MOVE_PER_SPIKE`), replacing the old direct `if/elif` flee. A `SENSE_GAIN` constant scales the sensory strengths.
- **Result**: the neural flee works; the wall dash is the one part still written as a hand-made rule.

Why it is a closed loop: the fly's movement changes its distance to the threat, which changes the sensor strengths, the spikes, and then the movement again, so output feeds back into input. The old `if/elif` version also looped, but had no neurons: no voltage, no memory of recent steps, no graded firing.

**P1.9 BUILD: plot fly vs threat with matplotlib** (18 Nov 2026, folder `p-1.9`)
Added history lists (`steps_history`, `fly_position`, `threat_position`) appended once per step, then plotted both on one graph with axis labels, title and legend. Observed: the threat is a clean sine wave and the fly flees it, with flat stretches at the walls and a sudden jump on the cornered dash. The fly line is **jerky** and **lags** the threat. Reasons found:
1. Spikes are all-or-nothing, so `MOVE_PER_SPIKE` moves the fly in whole chunks.
2. Neurons need time to charge (leak plus threshold), so weak far-away input gives a delay.
3. The eye-then-motor chain adds that delay twice.
4. The sine threat reverses before the circuit has reacted.

Ideas carried into P1.10: raise `SENSE_GAIN`, lower `TAU`, change `MOVE_PER_SPIKE`, one at a time.

---

## In progress

**P1.10 EXPERIMENT: break it and flip it**
Change one thing at a time on the closed-loop fly and write a prediction before every run. Plots are saved per run, with predictions and results in `notes.md`.
- Run 1, baseline: **done**
- Run 2, silence one wire (weight 0): not run yet
- Run 3, swap crossed wires to straight wires: not run yet
- Run 4, `WEIGHT = 0.5`: not run yet

---

## Not yet completed

### P1: Foundations (remaining)
- **P1.11 DEFINE: minimum viable paper.** Write the smallest paper still worth publishing (toy closed-loop fly, small real-neuron subset, baselines, one ablation or sensitivity experiment, one shuffled-wiring control), list the bonuses, set a date for every phase, and decide what to cut first. Output: `MVP_PAPER.md`.

### P2: Learning
- **P2.1 LEARN: weighted sum, vectors, matrices (NumPy).** The maths behind the project: `W[post, pre]` and what `W @ spikes` computes.
- **P2.2 BUILD: rewrite the fly with a NumPy weight matrix.** One matrix holds every wire; behavior must match the old fly. Output: `fly_matrix.py`.
- **P2.3 LEARN: ML basics.** Loss, gradient, learning rate, gradient descent, with a hand calculation.
- **P2.4 BUILD: one ML neuron that learns a weight.** Learn `output = 3 * input` and compare learning rates. Output: `ml_neuron.py` plus a loss curve.
- **P2.5 LEARN: reinforcement learning basics.** Agent, environment, observation, action, reward, policy, mapped onto the fly.
- **P2.6 LEARN: plasticity and dopamine.** Why a frozen-weight connectome model shows reflexes but cannot show learning.
- **P2.7 BUILD: hit counter and punishment rule.** A toy rule that changes weights after a hit, with capped weights. Output: `fly_punish.py`.
- **P2.8 EXPERIMENT: do hits go down with punishment?** 20 seeds with and without the rule, mean and spread, one plot.

*P2.3 to P2.8 are time-boxed: the first paper uses frozen weights and does not depend on them.*

### P3: Doom-like world
- **P3.1 DESIGN: the game.** One-page `GAME_RULES.md`: world, enemies, actions, hits, score, episode end, randomness, observation.
- **P3.2 BUILD: game environment in plain Python.** A `Game` class with `reset(seed)` and `step(action)`, text frames, fully seeded. Output: `game.py`.
- **P3.3 BUILD: screen-to-eye mapping.** Split the world into zones and turn zone brightness into pushes for sensory neurons. Output: `vision.py`.
- **P3.4 BUILD: output neurons to game controls.** Motor spikes become left/right/(shoot) with a written conflict rule. Output: `controls.py`.
- **P3.5 BUILD: run the full closed loop and log results.** `run_episode(seed, steps)` with CSV logs and one settings block; same seed must give identical results. Output: `run_loop.py`.
- **P3.6 BUILD: baselines.** Random agent and do-nothing agent on 50 seeds, compared with the neural fly. Output: `baselines.py`.

### P4: Real wiring
- **P4.1 LEARN: what a connectome is.** MaleCNS vs FlyWire, and what a connectome cannot tell you.
- **P4.2 EXPLORE: neuPrint and Neuroglancer.** Browse real neurons (including DNp20 and DNpe017) and look at inputs, outputs and synapse counts.
- **P4.3 RUN: the Colab notebook for the real fly brain model.** Stimulate neurons in the whole-brain LIF model and compare with the toy fly.
- **P4.4 RUN: flypoke on a laptop.** Run an existing sugar-vs-bitter connectome simulation as reproducibility practice.
- **P4.5 READ: DOOMFLY README and validation report.** What it can claim, what it cannot, what to copy at small scale.
- **P4.6 READ: the 2024 Nature paper** (Shiu et al.) that started the whole-brain LIF approach, in three passes, with a parameter list.
- **P4.6b RESEARCH: novelty check.** Has someone already answered the research question? Output: `NOVELTY_CHECK.md`.
- **P4.7 LEARN: sparse matrices.** Why connectomes are mostly zeros and how sparse storage makes real-size models possible.
- **P4.7b BUILD: connectome loader, validated against the Colab notebook.** Check matrix orientation and excitatory/inhibitory signs, and hand-check three connections. Output: `loader.py`.
- **P4.8 BUILD: load real connectivity into WIRED.** A 10–30 neuron real circuit drives the closed loop and is compared with the hand-wired fly.

### P5: Experiments
- **P5.1 DEFINE: research question and hypothesis.** One question, a prediction, and a falsifier. Output: `RESEARCH_QUESTION.md`.
- **P5.1b ASK: researcher sanity check.** Get at least one knowledgeable person to look at the question.
- **P5.1c LEARN: statistics basics.** Mean, spread, confidence intervals, effect size, p-values, bootstrap.
- **P5.2 DEFINE: metrics, controls and repeats.** Primary metric, seeds, baselines, and a shuffled-wiring control, committed before the main runs. Output: `EXPERIMENT_PLAN.md`.
- **P5.3 RUN: main experiments with repeats.** Runner script over settings and seeds, with every result saved and replayable.
- **P5.4 RUN: ablation experiments.** Silence neurons, with random-neuron and shuffled-wiring controls.
- **P5.5 ANALYZE: plots, tables, statistics.** One script that rebuilds every figure from the result files.
- **P5.6 WRITE DOWN: limitations of the model.** Output: `LIMITATIONS.md`.

### P6: Paper
- **P6.1 LEARN: how a research paper is structured.** Output: `PAPER_OUTLINE.md`.
- **P6.2 READ: related work.** At least 5 papers with notes and a gap statement.
- **P6.3 DRAFT: Methods.**
- **P6.4 DRAFT: Results.**
- **P6.5 DRAFT: Introduction, Discussion and Abstract.**
- **P6.6 CLEAN UP: make the repo public and reproducible.** README, license, pinned dependencies, fresh-clone test.
- **P6.7 DECIDE: preprint and target venue.**
- **P6.8 REVIEW: get feedback, revise and submit.**

---

## Resources

- [Fruit fly brain simulation how-to (projedefteri)](https://projedefteri.com/en/blog/fruit-fly-brain-simulation/)
- [awesome-fly (cobanov)](https://github.com/cobanov/awesome-fly)
- [Google Research: mapping the complete male fruit fly brain](https://research.google/blog/a-connectomics-milestone-mapping-the-complete-male-fruit-fly-brain/)
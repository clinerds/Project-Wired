# RUN_NAME = "1_baseline"

## Questions

- 1. When the threat chases the fly into a wall, does the fly stay pinned, or does it escape?
- 2. Roughly what fraction of the 200 steps will the fly sit flat on a dashed wall line?

## Initial Prediction

- The fly will not dash because the condition is the upper variable known as DASH_ENABLED is false created for this experiment only - the fly stay pinned at the corner

- Roughfly 175 steps 

## Results 

Result: fly drifted left in jerks, reached -10 at about step 42 and stayed there for the rest of the run (about 158 of 200 steps, ~79%).
Why: with the dash off, the only way off the wall is the left eye firing, which needs the threat on the fly's left. The threat never goes below -10, so the right motor never fires. Predicted 175 steps; the slow start (far threat, weak push) took longer than I guessed.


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


# Run 2: silence right wire

Change: right_W = 0.0 (everything else as baseline)

## Questions
- From step 1 to about step 30 the threat is on the fly's right. What does the fly do?
- Once the threat crosses to the fly's left, what happens?
- Where does the fly end up by step 199, and what does that position tell you about what the silenced wire does?

## Initial Prediction: 

- the fly does nothing it does not move because the weight needs to be transfered between right eye neuron to lef eye motor neuron to move the fly is zero hence the fly will not move when the threat is on the right, becuase the eye neuron is work but the motor does nor getting the impulse in terms of weight

- once the threat crosses the fly's left the left eye neuron will activate hence prompting to activate the right moving motor by giving it the weight which is already defined as 1.0 unlike the right weight which is 0.0.

- fly will end up at right.

## Result:

Result: fly stayed at 0 until about step 31, then climbed right in a staircase and reached +10 at about step 72, staying pinned there until step 199.
Why: with right_W = 0 the right eye's spikes never reach the left motor, so the fly can't move left. Whenever the threat is on its left, the left eye drives the right motor and pushes it right. One-way ratchet, ending at the right wall (mirror of the baseline, which ended at the left wall).
Prediction check: 3/3 correct.


# Run 3: straight wire

Change: straight wiring instead of cross-wiring

## Questions

- The threat is on the fly's right. Which eye fires, which motor fires, and which way does the fly move?
- Does the gap between the fly and the threat grow or shrink over time? What does that tell you about the purpose of crossed wiring?
- What will the fly line look like next to the threat line in the plot?

## Initial Prediction: 
- when the threat is on the fly's right the right eyes fires, and the right motor firest becuase wiring is straight hence the fly will move right towards threat

- the gap between fly and threat will shrink over-time, in other worlds the straight wiring leading fly right towards its doom. I think i can see the purpose of cros-wiring its i think connected to eye neuron in this term because the eye neuron will gives the information of the threat and due to cross wiring we have to move away by activating the respective cross wired motor neuron it can be left to right or right to left so we dont move towards the threat and increase our chances of survivl

- it'll will give a sin wave pattern as its following the threat.

## Result:

Result: fly rose with the threat to +10 (steps 0-20) and sat on top of it, jittering between 7 and 10. When the threat dived toward -10 the fly followed only in a slow staircase and lagged far behind (gap over 10), then met the threat again as it swung back up (steps ~62, ~125, ~188). Fly range about -1 to 10; it never followed to the bottom.
Why: straight wiring turns the same eye signals into approach instead of avoidance. Close threat: strong push, motor fires every step, fly sits on the threat. Far threat: weak push, rare spikes, fly can't keep up with a retreating threat.
Prediction check: 1 right; 2 right in idea, but the gap isn't shrinking monotonically (only when the threat is near); 3 partly right (follows the threat up, not down).


# Run 4: Weight reduced to half

Change: weight reduced to half 

## Questions

- When the threat is far (eyes firing rarely), will the motor ever spike?
- Under what condition does a motor spike at all?
- What will the plot look like: (a) a slower version of the baseline, (b) something very different, or (c) no real change? Explain why.

## Initial Prediction: 
- no the motor will not spike, because motor neurons depend on the spiking of eye neurons, when eye neurons spike, the threat needs to be much closer for the fly to move as the weight is reduced to half.
- motor spike when the threat much closer comparibly 50% much closer than before
- (a) slowe version of baseline

## Result:

Result: fly stayed almost frozen between about -3 and 0 for the whole run, moving one unit only now and then; the threat kept passing straight through it. No escape to a wall like the baseline.
Why: with weight 0.5 one eye spike only fills half of the motor's bucket, and the motor leaks 5% per step, so it needs about 3 eye spikes close together to spike. A far threat makes the eye fire rarely, so the motor almost never gets there. Only a close, sustained threat moves the fly, and by then it is too late.
Prediction check: 1 right; 2 right idea, but the real condition is 3 eye spikes close together, not "50% closer"; 3 wrong: it's (b), the fly barely reacts at all, not a slower baseline.
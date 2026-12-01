import math
import os
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- Night Owl theme for all plots ---
BG = "#011627"
FG = "#d6deeb"
MUTED = "#5f7e97"
THREAT_COLOR = "#f78c6c"   # orange
FLY_COLOR = "#82aaff"      # blue

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,     # makes saved PNG/GIF use the dark background too
    "axes.edgecolor": MUTED,
    "axes.labelcolor": FG,
    "text.color": FG,
    "xtick.color": FG,
    "ytick.color": FG,
    "legend.facecolor": BG,
    "legend.edgecolor": MUTED,
})

# --- experiment switches (change these between runs) ---
RUN_NAME = "4_weight_half"     # used for the plot filename
WIRING = "crossed"          # "crossed" or "straight"
DASH_ENABLED = False        # False = only the neurons move the fly
left_W = 0.5                # strength of the wire leaving the left eye
right_W = 0.5               # strength of the wire leaving the right eye

# --- settings ---
WORLD_MIN = -10
WORLD_MAX = 10
THREAT_SPEED = 0.1
DASH_SPEED = 1.5        # must beat the threat's top speed (about 1.0) so the fly can overtake it
STEPS = 200
MOVE_PER_SPIKE = 1.0    # how far the fly moves each time a motor neuron spikes
SENSE_GAIN = 2.0        # multiplies the strengths before they push the eyes

fly_position = 0
dashing = False         # is a dash in progress?
dash_side = None        # side the threat was on when the dash started

TAU = 20
THRESH = 1.0

class Neuron:
    def __init__(self):
        self.voltage = 0
        self.count = 0
        self.spiked = False

    def spike(self, push):
        self.voltage = self.voltage - self.voltage / TAU + push
        self.spiked = False

        if self.voltage >= THRESH:
            self.voltage = 0
            self.spiked = True
            self.count += 1

left_Eye = Neuron()     # sees threat on the left, drives the right motor
right_Motor = Neuron()
right_Eye = Neuron()    # sees threat on the right, drives the left motor
left_Motor = Neuron()

# left_W = 1.0
# right_W = 1.0

# lists for matplotlib, for plotting the graph
steps_history = []
fly_history = []
threat_history = []


for step in range(STEPS):
    threat_position = 10 * math.sin(step * THREAT_SPEED)

    distance = abs(threat_position - fly_position)

    if threat_position > fly_position:
        side = "right"
    elif threat_position < fly_position:
        side = "left"
    else:
        side = "same spot"

    # turn the threat position into two sensor signals
    left_strength = 0
    right_strength = 0

    if side == "right":
        right_strength = 1 / (1 + distance)
    elif side == "left":
        left_strength = 1 / (1 + distance)

    # # strengths push the eyes, eyes drive the opposite motors
    # left_Eye.spike(left_strength * SENSE_GAIN)
    # right_Motor.spike(left_W if left_Eye.spiked else 0)
    # right_Eye.spike(right_strength * SENSE_GAIN)
    # left_Motor.spike(right_W if right_Eye.spiked else 0)


    left_Eye.spike(left_strength * SENSE_GAIN)
    right_Eye.spike(right_strength * SENSE_GAIN)

    if WIRING == "crossed":
        right_Motor.spike(left_W if left_Eye.spiked else 0)
        left_Motor.spike(right_W if right_Eye.spiked else 0)
    else:
        left_Motor.spike(left_W if left_Eye.spiked else 0)
        right_Motor.spike(right_W if right_Eye.spiked else 0)

    # cornered at a wall with the threat on the open side? start a dash
    if DASH_ENABLED and not dashing:
        if side == "right" and fly_position <= WORLD_MIN:
            dashing = True
            dash_side = "right"
        elif side == "left" and fly_position >= WORLD_MAX:
            dashing = True
            dash_side = "left"

    # the dash is over once the threat is no longer on the side it started from
    if dashing and side != dash_side:
        dashing = False

    # move the fly: ONE movement block only
    if dashing:
        # run TOWARD the threat until we are past it
        if side == "right":
            fly_position = fly_position + DASH_SPEED
        else:
            fly_position = fly_position - DASH_SPEED
    else:
        # neural flee: the motors decide, not the side check
        if right_Motor.spiked:
            fly_position = fly_position + MOVE_PER_SPIKE
        if left_Motor.spiked:
            fly_position = fly_position - MOVE_PER_SPIKE

    # clamp: never go past the walls
    fly_position = max(WORLD_MIN, min(WORLD_MAX, fly_position))

    # record for the plot
    steps_history.append(step)
    fly_history.append(fly_position)
    threat_history.append(threat_position)

    print(step, "threat", round(threat_position, 2),
          "| fly", round(fly_position, 2),
          "| dash", dashing,
          "| distance", round(distance, 2),
          "| L", round(left_strength, 2),
          "| R", round(right_strength, 2),
          "| threat is on the", side,
          "| LE", int(left_Eye.spiked), "RE", int(right_Eye.spiked),
          "| LM", int(left_Motor.spiked), "RM", int(right_Motor.spiked))
          
print("steps on the left wall:", sum(1 for p in fly_history if p == WORLD_MIN))
print("eyes:", left_Eye.count, right_Eye.count, "| motors:", left_Motor.count, right_Motor.count)

# --- plot ---
plt.plot(steps_history, threat_history, label="threat", color=THREAT_COLOR)
plt.plot(steps_history, fly_history, label="fly", color=FLY_COLOR)
plt.axhline(WORLD_MIN, linestyle="--", color=MUTED)
plt.axhline(WORLD_MAX, linestyle="--", color=MUTED)
plt.xlabel("step")
plt.ylabel("position")
plt.title(RUN_NAME + " | wiring=" + WIRING + " | L=" + str(left_W) + " R=" + str(right_W))
plt.legend()

os.makedirs("figures", exist_ok=True)
plt.savefig("figures/" + RUN_NAME + ".png")
# plt.show()

# --- animation: replay the recorded history ---
fig, ax = plt.subplots(figsize=(8, 2.5))
ax.set_xlim(WORLD_MIN - 1, WORLD_MAX + 1)
ax.set_ylim(-1, 1)
ax.set_yticks([])
ax.axvline(WORLD_MIN, color=MUTED, linestyle="--")
ax.axvline(WORLD_MAX, color=MUTED, linestyle="--")

threat_dot, = ax.plot([], [], "o", color=THREAT_COLOR, markersize=14, label="threat")
fly_dot, = ax.plot([], [], "o", color=FLY_COLOR, markersize=9, label="fly")
step_text = ax.text(0.02, 0.85, "", transform=ax.transAxes)
ax.legend(loc="upper right")

def update(frame):
    threat_dot.set_data([threat_history[frame]], [0])
    fly_dot.set_data([fly_history[frame]], [0])
    step_text.set_text("step " + str(frame))
    return threat_dot, fly_dot, step_text

ani = FuncAnimation(fig, update, frames=len(fly_history), interval=60, blit=True)

# ani.save("figures/fly_chase.gif", writer="pillow", fps=15)
plt.show()
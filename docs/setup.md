# How we shared one PS5 controller

**English** · [Dansk](setup.da.md) · [Guide](../README.md) · [King Gator](king-gator.md) · [Frontier](frontier.md)

## Connections

| Job | Our setup |
|---|---|
| See the game | PS5 HDMI → RØDE Streamer X → Windows. We read the shared 1080p60 feed at 1280 × 720, up to 60 frames per second. |
| Read my controller | DualSense → MacBook. A small Swift reader used GameController to send the two sticks, buttons and touchpad click over SSH roughly every 16 ms. |
| Take a shot | An AI agent chose the line from the live view. A local Python loop read the power arc and timed the swing. |
| Send input | One local process combined both inputs and sent them through [PsConnector](https://github.com/loykin/psconnector) to the PS5. We used [v0.0.1-dev.2](https://github.com/loykin/psconnector/releases/tag/v0.0.1-dev.2) for control only. |

Pair your console in `psconnector-view` on Windows. Reuse that session. Give the agent the capture card feed and route both the pad and the agent through one input process.

We used a custom controller bridge because our Remote Desktop session did not pass the DualSense through. The bridge and console pairing stay local. If your agent cannot yield to the pad, use it for advice only.

## Before the first shot

1. Check the console and live picture. In the pause menu, move the selection with the pad and test that a manual input cancels the agent’s action. Never resume the cancelled input.
2. Choose **Solo → Full Course**. I ran to each ball, tilted the camera down to find it, turned towards the cup and stopped when **Aim** appeared. No handoff button.
3. The agent waited for the ball to stop and the pad to stay neutral for 240 ms. It matched the hole and lie to the [shot data](../AI.json). **L3 + R3** shows the Focus grid. Toggle it off before aiming. Watch the [moving card](../images/frontier/14-motion.jpg) or propeller for a full cycle.
4. Hold **L2** and make short horizontal adjustments with the **right stick**. When the power arc appears, pull the **left stick back**, then push it **forward** to strike. Centre it and release L2. Releasing R2 alone did not work for us.
5. Follow the moving ball with **R3** when Ball Camera appears. I could start moving as soon as the game allowed it. Check where the ball stops and read the card before another stroke.

Our controller reader ran throughout the shot. Any manual input cancelled the agent’s input first. The agent dropped control on stale video (over 130 ms), missing pad updates, a reconnect or a stop request. Calibrate these limits on your system.

## Frontier 12

| Focus from the side | Shot from the tee |
|---|---|
| [![Grid around the rocks and cup](../images/frontier/12-focus.png)](../images/frontier/12-focus.png) | [![Line over the left bank, clear of the rocks](../images/frontier/12.png)](../images/frontier/12.png) |

We used a short right-stick adjustment, **+0.99 for 0.33 s**. The square pillar sat about 64% across the picture. Match that landmark from the tee. Camera sensitivity changes the timing.

| Time after pulling back | What happened |
|---:|---|
| 0.971 s | The meter reached 39%. Our target was 51%. |
| 1.008 s | The local loop had pushed the stick forward. |
| 1.204 s | The visible arc reached 51%. The shot went in for one. |

[Frame sequence](../images/frontier/12-roll.jpg) · [Raw readings](../examples/frontier-12.csv) in seconds and percent, separated by a semicolon.

The meter kept rising after the decision. We started the forward swing about **12 percentage points early** on this setup. Measure your own gap on a practice shot. A fixed hold missed badly when the meter started late.

For the local reader, we sampled the right semicircle around **(776, 489)** at radii **23, 25 and 27 px** in a 1280 × 720 frame. The [meter function](../meter.py) takes one BGR frame. Check the visible power prompt first. A zero can also mean the meter disappeared. Time the swing locally, outside the chat round trip.

To reuse the reader, install NumPy in your local Python environment with `python -m pip install numpy`. From the extracted folder, pass your own frame to the function.

```python
from meter import read_power

percent = read_power(frame)  # 720 × 1280 × 3, uint8, BGR
```

We checked this reader against the 36 recorded shots linked in the two tables. Taking the third-highest reading around impact filtered out isolated spikes and reproduced the listed power on all 36. Your HUD position and capture settings may differ.

## Between courses

Our successful order was King Gator in Buckskin Swamp, then Frontier in Waning Sands. Set the destination on the map and use RydeMe. Check the in-game clock after the ride. Save outside the activity. For Pro, avoid loading between courses.

We compared our shots with Luezoid_’s [King Gator](https://www.reddit.com/r/Trophies/comments/1yko8cl/gta_vi_mini_golf_cheat_sheet_king_gator_get_all/) and [Frontier](https://www.reddit.com/r/Trophies/comments/1ykoct7/gta_vi_mini_golf_cheat_sheet_frontier_get_all/) guides and [Gtamen’s run](https://www.youtube.com/watch?v=BkCSkWommhU&t=25s). The pictures and power readings here are from our own rounds.

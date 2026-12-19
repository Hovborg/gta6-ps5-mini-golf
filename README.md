# GTA VI mini golf on PS5

**English** · [Dansk](README.da.md) · [King Gator](docs/king-gator.md) · [Frontier](docs/frontier.md) · [Setup](docs/setup.md) · [AI.json](AI.json)

I ran to the ball and lined up the camera. The AI took the shot. As soon as I touched the controller, I had control again.

We played **Story Mode → Solo → Full Course**. King Gator took [40 strokes](images/results/king-gator-40.png) and Frontier took [35](images/results/frontier-35.png) on the same in-game day. Open either course above for the aim photo, power and score on every hole.

## One shot at Frontier

| Focus shows the slope | Aim at the bend in the left rail |
|---|---|
| [![Focus grid on the uphill ramp at Rotten Springs](images/frontier/07-focus.png)](images/frontier/07-focus.png) | [![The tee shot lined up with the bend at the foot of the ramp](images/frontier/07.png)](images/frontier/07.png) |

**Hole 7, Rotten Springs.** We copied a 99% shot that had worked from a corner. From the tee it went [out of bounds](images/frontier/07-out.png). After the reset, the AI aimed at the bend and used about **72%**. The ball went in. Two swings and a penalty made par.

## Give this to your AI

[Download the ZIP](https://github.com/Hovborg/gta6-ps5-mini-golf/archive/refs/heads/main.zip), extract it and open the folder in an agent that can see your game and use your local controller tools. Give it [AI.json](AI.json) with the images and paste this message.

> Read AI.json and docs/setup.md. I handle travel, movement and the camera. You take the shots. Wait for my go-ahead. When I stop by a stationary ball and Aim appears, check the course, hole and ball position against the photo. Use Focus if needed. Watch moving obstacles and the power meter live. Take one shot and release control. If I touch the controller, stop immediately. If the picture lags or the view is unclear, release input and check again. Confirm the result before the next shot. Keep both rounds on the same in-game day.

The files give the agent shot references. You supply the [live picture and controller connection](docs/setup.md). With a chat-only assistant, send the current view and ask for an aim point and power. You take the shot yourself.

## Three Sports challenges

| Challenge | Requirement | What worked |
|---|---|---|
| [Golf Rookie](images/results/golf-rookie.png) | 18 holes in **under 30 real minutes**, at least three under par | [Frontier 40](images/results/frontier-40.png) in about 28 minutes. King Gator needs 39 or fewer. |
| [Golf Pro](images/results/golf-pro.png) | 18 holes on **both** courses in one in-game day | King Gator ≤ 42, Frontier ≤ 43. A red number on one hole is fine. Each course total counts separately. |
| [Double Hole In One](images/results/double-hole-in-one.png) | Two consecutive aces in one game on either course | Try Frontier 11–13. We made all three in a row at about 74%, 51% and 99%. |

Start early and go straight to the second course. Our two scores on either side of a reload didn't unlock Pro. Playing both without reloading worked. Check **Progress → Challenges → Sports** for each tick.

[How the AI timed a putt](docs/setup.md#frontier-12) · [Our PS5 shooting range project](https://github.com/Hovborg/gta6-ps5-shooting-range-gold-macros)

*Gameplay captured on our PS5. GTA VI and game imagery © Rockstar Games. Unofficial guide.*

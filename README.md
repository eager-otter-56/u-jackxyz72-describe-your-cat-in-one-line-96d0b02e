[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/eager-otter-56/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/eager-otter-56/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

# Describe Your Cat in One Line

A one-line entry for the make.fun bounty: a grey tabby named Miso,
with one white sock, who yowls at the bathroom tap at 3 a.m. until it
is turned on — then never drinks. She dips a paw, shakes it off, and
sleeps to the drip, cold on her whiskers: the tap was never about
thirst. Five candidates were drafted, critiqued by Groq
gpt-oss-120b and qwen3.8-27b, and decided by a both-orders
head-to-head grid on the actual judge model, z-ai/glm-5.3-flash via
OpenRouter; the adopted line won all six of its grid matches
(A 6, C 3, D 2, E 0; one pair incomplete on a 402).

`main.py` writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`), asserting the gate (UTF-8, 1-200 characters,
single line) before it writes, and chmods the output to 0644.

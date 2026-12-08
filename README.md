# PicoScope graph generator

This program is capable of generating different graphs using a PicosScope 5000E.

You can adjust all kinds of different parameters to your taste e.g. wave-form, frequency, number of samples etc.

### Usage

#### Installation
```bash
git clone  https://github.com/SPuva/Eindfeest_PicoScope
```
```bash
cd Eindfeest_PicoScope
```

```bash
uv sync
```

```bash
source .venv/bin/activate
```


#### Examples of usage

```bash
picoscope scan-pico --wave "sine" --graph
```

```bash
picoscope scan-pico --wave "sine" --graph --frequency 2000
```


### Wave Functions available to choose from

functions = [
    "sine",
    "square",
    "triangle",
    "ramp_up",
    "ramp_down",
    "sinc",
    "gaussian",
    "half_sine",
    "dc_voltage",
    "pwm",
    "whitenoise",
    "arbitrary",
]


### Flags
| Flag | Usage | Example | Meaning | Default |
|-------|-------|---------|-------|-------|
|Frequency | "--frequency", "-f" |picoscope scan-pico  --frequency 2000 | Frequency of the signal | 1000|
| Peak to Peak | "--pk2pk", "-p" | picoscope scan-pic -p 0.8 | The voltage between two consecutive peaks. | 0.8 |
|Wave-form |  "--wave", "-w" | picoscope scan-pico --wave "sine" | The shape of the wave produced by the signal. | sine |
| Threshold | "--threshold", "-t" | picoscope scan-pico -t 0.03 |The minimum gate-to-source voltage needed to create a conducting path between the source and the drain terminals |0.02 |
| Sample Rate | "--sample_rate", "-r" | picoscope scan-pico  --r 1_000 | Number of samples per second. | 100 |
| Number of Samples | "--samples", "-s" |  picoscope scan-pico  -r 10_000 | Number of samples that will be measured | 100_000 |
| Autotrigger | "--autotrigger", "-a" | picoscope scan-pico  --frequency 2000 -a 0 |he system will turn off automatically if there is no response (trigger = 1) | 0 |
|Graph / No graph | "--graph" or "--no_graph" | picoscope scan-pico --wave "sine" --graph --frequency 2000 | Option to show or not a graph into the screen. | True |








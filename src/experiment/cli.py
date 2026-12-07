import click
import pypicosdk as psdk

from experiment.pico_device import PicoScope

functions =  ['sine', 'square', 'triangle', 'ramp_up', 'ramp_down', 
              'sinc', 'gaussian', 'half_sine', 'dc_voltage', 'pwm', 'whitenoise', 'prbs', 'arbitrary']

@click.group()
def pico_group():
    """A group of commands for the PicoScope."""
    pass


@pico_group.command()
@click.option(
    "--frequency", "-f", help="The frequency", default=1000, show_default=True
)
@click.option(
    "--pk2pk",
    "-p",
    help="The voltage between two consecutive peaks.",
    default=0.8,
    show_default=True,
)
@click.option(
    "--wave",
    "-w",
    help="The shape of the wave produced by the signal.",
    default="sine",
    show_default=True,
)
@click.option(
    "--threshold",
    "-t",
    help="The minimum gate-to-source voltage needed to create"
    "a conducting path between the source and the drain terminals ",
    default=0.02,
    show_default=True,
    type = int,
)
@click.option(
    "--sample_rate",
    "-r",
    help="Number of samples per second.",
    default=100,
    show_default=True,
    type = int,
)

@click.option(
    "--samples",
    "-s",
    help="Number of samples that will be measured",
    default=100_000,
    show_default=True,
    type = int,
)
@click.option(
    "--autotrigger",
    "-a",
    help="The system will turn off automatically if there is no response",
    default=0,
    show_default=True,
)
@click.option(
    "--graph/--no_graph",
    help="Option to show a graph into the screen.",
    default=True,
    show_default=True,
)
def scan_pico(
    frequency, pk2pk, wave, threshold, sample_rate,  samples, autotrigger, graph
):
    

    pico = PicoScope()
    pico.open_unit()
    channel_buffer, time_axis = pico.scan(
        frequency, pk2pk, wave, threshold, sample_rate, samples,
        autotrigger
    )
    pico.plot_graph(time_axis, channel_buffer)
    
    if graph:
        pass
        

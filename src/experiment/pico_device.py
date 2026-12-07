"""
Copyright (C) 2025-2025 Pico Technology Ltd. See LICENSE file for terms.

Simple block capture example for a PicoScope 6000E device

Description:
  Demonstrates how to perform a basic block capture using pyPicoSDK.

Requirements:
- PicoScope 6000E
- Python packages:
  (pip install) matplotlib pypicosdk

Setup:
  - Connect Channel A to the AWG output
"""

import pypicosdk as psdk
from matplotlib import pyplot as plt
from experiment.aux_function import name_file

# ------------------------- LOCAL VARIABLES TO TEST THE CLASS----------------------- #

# Create a local variable to hold number of samples for use in later functions
SAMPLES = 100_000
frequency = 1000
pk2pk = 0.8
wave_type = psdk.WAVEFORM.SQUARE
threshold = 0.02
sample_rate = 100
unit = psdk.SAMPLE_RATE.MSPS

# ---------------------------------------------------------------------------------- #


class PicoScope:
    def __init__(self):
        self.scope = psdk.ps5000a()

    # Create "scope" class and initialize PicoScope
    def open_unit(self):
        self.scope.open_unit()

    def print_serial_number(self):
        # Print the returned serial number of the initialized instrument
        return self.scope.get_unit_serial()

    def scan(
        self,
        frequency,
        pk2pk,
        wave,
        threshold,
        sample_rate,
        samples=SAMPLES,
        autotrigger=0
    ):
      
        
        unit = psdk.SAMPLE_RATE.MSPS
      
        # Set siggen to 1MHz & 0.8Vpkpk output sine wave
        self.scope.set_siggen(frequency=frequency, pk2pk=pk2pk, wave_type=wave)

        # Enable channel A with +/- 1V range (2V total dynamic range)
        self.scope.set_channel(channel=psdk.CHANNEL.A, range=psdk.RANGE.V1)

        # Configure a simple rising edge trigger for channel A, wait indefinitely (do not auto trigger)
        self.scope.set_simple_trigger(
            channel=psdk.CHANNEL.A, threshold=threshold, auto_trigger=autotrigger
        )

        # Helper function to set timebase of scope via requested sample rate
        TIMEBASE = self.scope.sample_rate_to_timebase(
            sample_rate=sample_rate, unit=unit
        )

        # Unused alternate methods to set sample rate / interval
        # TIMEBASE = 2                                      # direct driver timebase
        # TIMEBASE = scope.interval_to_timebase(2E-9)       # set timebase via requested sample interval

        # Print to console the actual sample rate selected by the device driver
        # print(self.scope.get_actual_sample_rate())

        # Perform simple block capture via help function (inc. buffer setup, time axis, mV conversion etc.)
        channel_buffer, time_axis = self.scope.run_simple_block_capture(
            TIMEBASE, SAMPLES
        )

        # time_base, unit = scope.get_time_axis(...)

        # Release the device from the driver
        # scope.close_unit()
        return channel_buffer, time_axis

    def close_unit(self):
        self.scope.close_unit()

    def plot_graph(self, time_axis, channel_buffer, graph, wave, channel=psdk.CHANNEL.A):
        # Use matplotlib to setup the graph and plot the data
        plt.plot(time_axis, channel_buffer[channel])
        plt.xlabel("Time (ns)")

        plt.ylabel("Amplitude (mV)")
        plt.grid(True)

        # Set the Y axis of the graph to the largest voltage range selected for enabled channels, in mV
        plt.ylim(self.scope.get_ylim())
        if graph:
          graph_name = name_file("graph", wave)
          plt.savefig(graph_name)

        # Display the completed plot
        plt.show()


if __name__ == "__main__":
    pico = PicoScope()
    pico.open_unit()
    channel_buffer, time_axis = pico.scan(
        frequency, pk2pk, wave_type, threshold, sample_rate
    )
    pico.plot_graph(time_axis, channel_buffer)

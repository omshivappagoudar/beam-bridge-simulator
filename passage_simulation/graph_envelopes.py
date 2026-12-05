import matplotlib.pyplot as plt

from constants import *

class GraphEnvelopes:
    def __init__(self, passage_simulation):
        self.passage_simulation = passage_simulation
        self.graph_envelopes()

    def graph_envelopes(self):

        # Using MatPlotLib

        beam_x_coordinates = list(range(SUPPORT_SPAN + 1))

        fig, axes = plt.subplots(1, 2, figsize=(12, 8))

        # Shear Force Envelope
        axes[0].plot(
            beam_x_coordinates,
            self.passage_simulation.shear_force_envelope,
            color = "blue",
            label = "Maximum Experienced Shear Force"
        )
        axes[0].plot(
            beam_x_coordinates,
            self.passage_simulation.beam_bridge.calculate_shear_force_capacity_diagram(),
            color = "red",
            label = "Maximum Shear Force Before Failure"
        )
        axes[0].set_xlabel("Location along the beam [mm]")
        axes[0].set_ylabel("Shear Force [N]")
        axes[0].set_xlim(0, SUPPORT_SPAN)
        axes[0].grid(True)
        axes[0].legend()

        # Bending Moment Envelope
        axes[1].plot(
            beam_x_coordinates,
            self.passage_simulation.bending_moment_envelope,
            color = "blue",
            label = "Maximum Experienced Bending Moment"
        )
        axes[1].plot(
            beam_x_coordinates,
            self.passage_simulation.beam_bridge.calculate_bending_moment_capacity_diagram(),
            color = "red",
            label = "Maximum Bending Moment Before Failure"
        )
        axes[1].set_xlabel("Location along the beam [mm]")
        axes[1].set_ylabel("Bending Moment [N]")
        axes[1].set_xlim(0, SUPPORT_SPAN)
        axes[1].grid(True)
        axes[1].legend()

        A = [1059, 1199]
        B = [893, 1057]
        C = [310, 891]

        print("A")
        print(max(self.passage_simulation.shear_force_envelope[A[0]:A[1]]))
        print(max(self.passage_simulation.bending_moment_envelope[A[0]:A[1]]))

        print("B")
        print(max(self.passage_simulation.shear_force_envelope[B[0]:B[1]]))
        print(max(self.passage_simulation.bending_moment_envelope[B[0]:B[1]]))

        print("C")
        print(max(self.passage_simulation.shear_force_envelope[C[0]:C[1]]))
        print(max(self.passage_simulation.bending_moment_envelope[C[0]:C[1]]))

        plt.tight_layout()
        plt.show()
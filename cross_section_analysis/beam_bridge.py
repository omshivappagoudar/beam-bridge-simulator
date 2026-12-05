from cross_section_analysis.constraint import *
from constants import *

class BeamBridge:
    def __init__(self, cross_sections):
        self.cross_sections = cross_sections
        self.calculate_volume()
        self.calculate_weight()

    def get_relevant_constraints(self, beam_x):
        # We find the cross-section that contains beam_x and return its constraints on V and M
        for cross_section in self.cross_sections:
            if cross_section.start_beam_x <= beam_x and beam_x <= cross_section.end_beam_x:
                return cross_section.constraints

    def calculate_shear_force_capacity_diagram(self):
        shear_force_capacity_diagram = [0] * (SUPPORT_SPAN + 1)
        for beam_x in range(0, SUPPORT_SPAN + 1):
            relevant_constraints = self.get_relevant_constraints(beam_x)
            shear_force_capacity_diagram[beam_x] = min(
                relevant_constraints[CONSTRAINT_AGAINST_MATBOARD_SHEAR_FAILURE].maximum_value,
                relevant_constraints[CONSTRAINT_AGAINST_GLUE_SHEAR_FAILURE].maximum_value,
                relevant_constraints[CONSTRAINT_AGAINST_CASE_4_LOCAL_BUCKLING].maximum_value,
            )
        return shear_force_capacity_diagram

    def calculate_bending_moment_capacity_diagram(self):
        bending_moment_capacity_diagram = [0] * (SUPPORT_SPAN + 1)
        for beam_x in range(0, SUPPORT_SPAN + 1):
            relevant_constraints = self.get_relevant_constraints(beam_x)
            bending_moment_capacity_diagram[beam_x] = min(
                relevant_constraints[CONSTRAINT_AGAINST_TENSILE_RUPTURE].maximum_value,
                relevant_constraints[CONSTRAINT_AGAINST_COMPRESSIVE_CRUSHING].maximum_value,
                relevant_constraints[CONSTRAINT_AGAINST_CASE_1_LOCAL_BUCKLING].maximum_value,
                relevant_constraints[CONSTRAINT_AGAINST_CASE_2_LOCAL_BUCKLING].maximum_value,
                relevant_constraints[CONSTRAINT_AGAINST_CASE_3_LOCAL_BUCKLING].maximum_value,
            )
        return bending_moment_capacity_diagram
    
    def calculate_volume(self):
        self.volume = 0
        for cross_section in self.cross_sections:
            self.volume += cross_section.volume

    def calculate_weight(self):
        self.weight = self.volume * MATBOARD_DENSITY
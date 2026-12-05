from cross_section_analysis.cross_section import *
from cross_section_analysis.beam_bridge import *
from cross_section_analysis.utilities import *


T = 1.27
A_DECK_WIDTH = 100
B_DECK_WIDTH = 90
INNER_WIDTH = 65
OUTER_WIDTH = INNER_WIDTH + 2 * T
TAB_WIDTH = 14.58 + 1.27
STRIP_WIDTH = INNER_WIDTH - 2 * TAB_WIDTH
TOTAL_HEIGHT = 100
BOX_HEIGHT = TOTAL_HEIGHT - 2 * T
SUPPORT_SPAN = 1200
SPLICE_GLUE_Y = TOTAL_HEIGHT / 2
SPLICE_GLUE_B = 2 * T


def make_cross_section(has_D, num_E, x_start, x_end, cross_section_id, a):
    web_height = BOX_HEIGHT - 2 * T
    flange_t = T * (3 + num_E)

    pieces = []

    # Top-flange Layers
    pieces.append({"b": A_DECK_WIDTH, "h": T, "y": TOTAL_HEIGHT - T * 0.5})
    pieces.append({"b": B_DECK_WIDTH, "h": T, "y": TOTAL_HEIGHT - T * 1.5})

    # Glue Tabs: one tab per web, folded inward, in the plane under the deck
    for i in range(2):
        pieces.append({"b": TAB_WIDTH, "h": T, "y": TOTAL_HEIGHT - T * 2.5})

    # strip between the tabs, same plane
    if has_D:
        pieces.append({"b": STRIP_WIDTH, "h": T, "y": TOTAL_HEIGHT - T * 2.5})

    # 65 wide layers hung below the strip, inside the box
    for i in range(num_E):
        pieces.append({"b": INNER_WIDTH, "h": T,
                       "y": TOTAL_HEIGHT - T * (3.5 + i)})

    # webs (between the bottom flange and the tab plane)
    for i in range(2):
        pieces.append({"b": T, "h": web_height, "y": T + web_height / 2})

    # bottom flange (part of the same U strip, spans under the webs)
    pieces.append({"b": OUTER_WIDTH, "h": T, "y": T / 2})

    height = calculate_total_height(pieces)
    centroid = calculate_centroid(pieces)

    # glue locations (the box is one folded strip, so no glue at the bottom)
    glue_list = []
    # layer A to layer B
    glue_list.append({"y": TOTAL_HEIGHT - T, "b": B_DECK_WIDTH})
    # tab plane (tabs, plus the strip if present) to underside of layer 2
    glue_list.append({
        "y": TOTAL_HEIGHT - T * 2,
        "b": 2 * TAB_WIDTH + (STRIP_WIDTH if has_D else 0),
    })
    # hung layers: each glued to the one above it
    for i in range(num_E):
        glue_list.append({"y": TOTAL_HEIGHT - T * (3 + i), "b": INNER_WIDTH})

    buckling_regions = [
        {"buckling_case": 1, "t": flange_t, "b": INNER_WIDTH},
        {"buckling_case": 2, "t": T * 2, "b": (A_DECK_WIDTH - OUTER_WIDTH) / 2},
        {"buckling_case": 3, "t": T, "b": height - centroid - T * 2},
        {"buckling_case": 4, "t": T, "h": web_height, "a": a},
    ]

    return CrossSection(
        pieces=pieces,
        glue_list=glue_list,
        buckling_regions=buckling_regions,
        start_beam_x=x_start,
        end_beam_x=x_end,
        cross_section_id=cross_section_id,
    )


# (start_x, end_x, has D?, num E, splice?, a)
segments = [
    (0, 142, False, 0, 183),    # A
    (143, 183, True, 0, 183),    # B
    (184, 308, True, 0, 209),    # B
    (309, 392, True, 2, 209),    # C
    (393, 600, True, 2, 208),    # C
    (601, 808, True, 2, 208),    # C
    (809, 890, True, 2, 209),    # C
    (891, 892, True, 2, 209),    # C, splice at x = 891 (1 mm)
    (893, 1017, True, 0, 209),    # B
    (1018, 1058, True, 0, 183),    # B
    (1059, 1200, False, 0, 183),    # A
]

cross_sections = [make_cross_section(has_D, num_E, start_x, end_x, i + 1, a) for i, (start_x, end_x, has_D, num_E, a) in enumerate(segments)]

print("\nA")
print(f'I = {cross_sections[0].moment_of_inertia} mm^4')
print(f'y_bar = {cross_sections[0].centroid} mm')

print("\nB")
print(f'I = {cross_sections[1].moment_of_inertia} mm^4')
print(f'y_bar = {cross_sections[1].centroid} mm')

print("\nC")
print(f'I = {cross_sections[3].moment_of_inertia} mm^4')
print(f'y_bar = {cross_sections[3].centroid} mm')

beam_bridge = BeamBridge(cross_sections)
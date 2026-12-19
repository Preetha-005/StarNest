"""Context-aware scenario definitions for all eight StarNest mission themes.

Each theme defines 6 genuinely distinct base scenarios (48 total). Every
scenario carries its own coherent location, group, incident, environment,
resources, objectives, difficulty-scaled challenges, twists, and success
criteria so generated mission sections never contradict one another.
"""

from __future__ import annotations

from typing import Any

ScenarioDict = dict[str, Any]

THEME_SCENARIOS: dict[str, list[ScenarioDict]] = {
    "exploration": [
        {
            "id": "exp-aurelia-caverns",
            "titles": ["Lanterns Beneath Aurelia", "The Singing Ice Caves"],
            "location": "Aurelia-4, Northern Glacier Ridge",
            "group": "four planetary surveyors",
            "incident": "deep radar revealed vast warm caverns beneath the ice sheet",
            "purpose": "map the hidden cavern network and check whether it can shelter future settlers",
            "environment": "sub-zero glacier surface opening into humid limestone tunnels",
            "resources": "two mapping drones, battery lanterns, and thermal climbing gear",
            "overview_core": (
                "Orbital radar over Aurelia-4 just exposed a sprawling network of warm caverns "
                "hidden beneath the Northern Glacier Ridge. Command wants four planetary surveyors "
                "to descend inside, verify what warms the tunnels, and map safe routes for future settlers."
            ),
            "primary_objective": (
                "Guide the four planetary surveyors into the glacier caverns, map the main chambers, "
                "and transmit verified structural readings to orbit."
            ),
            "secondary_objectives": [
                "Collect water and mineral samples from the deepest warm pool.",
                "Tag stable ledges along the tunnel walls as emergency rest points.",
                "Deploy a surface relay mast at the cavern entrance for steady radio coverage.",
                "Photograph any unusual crystal formations reacting to lantern light.",
            ],
            "challenges": {
                "simple": [
                    "Slippery ice steps near the cavern mouth requiring slow, steady footing.",
                    "Minor radio static once the team descends past the glacier ledge.",
                ],
                "moderate": [
                    "Narrow branching tunnels that drain mapping drone batteries quickly.",
                    "Warm steam pockets fogging visors and obscuring tunnel markers.",
                ],
                "complex": [
                    "Shifting glacier walls threatening to seal the entrance behind the survey team.",
                    "Rapid thermal vents filling lower chambers with scalding vapor and poor visibility.",
                    "Dwindling suit power forcing hard choices between mapping deeper or turning back.",
                ],
            },
            "twists": {
                "simple": [
                    "The cavern glow comes from harmless mineral pools that naturally warm the lower hall.",
                    "A forgotten automated buoy rests neatly by the first ledge, proving the ridge stays calm year-round.",
                ],
                "moderate": [
                    "Chiseled stair marks beneath the frost show that travelers explored these tunnels long before recorded history.",
                    "One branch drops straight into an underground river leading far past the ridge on your map.",
                ],
                "complex": [
                    "The heat source is a buried ancient reactor still running steadily—and mapping its core wakes dormant doorway locks.",
                    "Seismic readings prove the cavern roof is supported by trapped gas pockets that could collapse if disturbed by heavy drilling.",
                ],
            },
            "success_criteria": (
                "Return all four planetary surveyors to the glacier surface with a complete cavern map "
                "and verified telemetry transmitted to orbit."
            ),
        },
        {
            "id": "exp-glass-rings",
            "titles": ["Passage Through the Glass Rings", "Pathfinder of Tala"],
            "location": "Tala System, Outer Glass Rings",
            "group": "the scout ship Horizon's flight crew",
            "incident": "newly scattered ring debris opened a narrow gap toward three uncharted moons",
            "purpose": "chart a safe corridor and drop navigation beacons for future trade ships",
            "environment": "sunlit planetary rings packed with sparkling ice shards and spinning boulders",
            "resources": "six navigation beacons, short-range lidar, and spare thruster fuel",
            "overview_core": (
                "A recent orbital shift parted the Outer Glass Rings around Tala, exposing a rare lane "
                "toward three uncharted moons. The scout ship Horizon's flight crew has been assigned to "
                "thread the gap, chart safe markers, and confirm whether cargo ships can follow."
            ),
            "primary_objective": (
                "Navigate the Horizon's flight crew through the Outer Glass Rings and anchor a reliable "
                "line of beacons leading to the three uncharted moons."
            ),
            "secondary_objectives": [
                "Scan the nearest uncharted moon for signs of breathable air or liquid water.",
                "Record tumbling speeds of the largest ice boulders near the corridor.",
                "Recover telemetry from an older drifting ring probe.",
                "Log safe emergency holding pockets between dense debris bands.",
            ],
            "challenges": {
                "simple": [
                    "Bright sunlight reflecting off flat ice shards causing occasional cockpit glare.",
                    "Gentle ring drift requiring small manual beacon adjustments.",
                ],
                "moderate": [
                    "Shifting ice currents that narrow the charted lane after every pass.",
                    "Limited thruster fuel demanding smooth, low-burn maneuvering.",
                ],
                "complex": [
                    "Fast-spinning boulder clusters capable of shearing off Horizon's outer sensor wings.",
                    "Sudden static bursts knocking out lidar lock mid-corridor.",
                    "A shrinking orbital alignment window before the ring gap closes for months.",
                ],
            },
            "twists": {
                "simple": [
                    "The ring shards hum softly on radio frequencies when sunlight hits them, creating an easy visual guide.",
                    "A lost classroom micro-satellite floats gently along the edge, still snapping clear photos of the moons.",
                ],
                "moderate": [
                    "The uncharted lane already holds faint scorch trails from an older ship that passed through without logging charts.",
                    "One moon's thin mist blocks standard radar, forcing the crew to verify its orbit visually.",
                ],
                "complex": [
                    "The middle moon hides an active gravity pocket that pulls loose beacons inward, threatening to trap trailing cargo vessels.",
                    "Ancient metallic rings embedded beneath the ice prove the corridor was engineered rather than cleared by nature.",
                ],
            },
            "success_criteria": (
                "Bring the Horizon's flight crew safely past the Outer Glass Rings with all required beacons "
                "online and the new corridor chart uploaded to fleet control."
            ),
        },
        {
            "id": "exp-velvet-nebula",
            "titles": ["Signals Inside the Drift", "Beyond the Amber Veil"],
            "location": "Amber Veil Nebula, Sector K-9",
            "group": "two deep-space cartographers",
            "incident": "a steady rhythmic radio pulse began echoing from an unmapped dust cloud",
            "purpose": "locate the source of the signal and map the safe interior of the nebula",
            "environment": "thick golden dust clouds scattering starlight and dulling radar",
            "resources": "passive directional receivers, spare oxygen scrubbers, and optical flares",
            "overview_core": (
                "From deep inside the Amber Veil Nebula, a clean rhythmic pulse began repeating every "
                "forty seconds on open frequencies. Two deep-space cartographers are heading into Sector K-9 "
                "to trace the broadcast and record the first accurate map of the surrounding dust cloud."
            ),
            "primary_objective": (
                "Guide the two deep-space cartographers through Sector K-9 to pinpoint the source "
                "of the rhythmic pulse inside the Amber Veil Nebula."
            ),
            "secondary_objectives": [
                "Collect dust samples to measure mineral density inside the cloud.",
                "Drop optical flares along the cleanest flight line back to clear space.",
                "Record uninterrupted audio loops of the repeating pulse for analysts.",
                "Check whether nearby starlight bends unusually across the nebula core.",
            ],
            "challenges": {
                "simple": [
                    "Hazy visibility requiring frequent checks against onboard compass markers.",
                    "Light signal echoes bouncing harmlessly off distant dust pockets.",
                ],
                "moderate": [
                    "Charged dust static forcing the cartographers to rely on passive listening rather than active radar.",
                    "Limited oxygen scrubber runtime inside the sealed scout pod.",
                ],
                "complex": [
                    "Violent magnetic squalls scrambling compass headings inside the dense core.",
                    "Thick corrosive dust slowly clouding cockpit viewports and solar panels.",
                    "Conflicting pulse echoes leading toward dead debris pockets while power drops.",
                ],
            },
            "twists": {
                "simple": [
                    "The steady pulse turns out to come from a healthy, long-forgotten weather buoy still faithfully reporting windless space.",
                    "Clear pockets inside the cloud open onto a stunning view of a newly forming blue star.",
                ],
                "moderate": [
                    "The beacon is not stationary—it rides smoothly inside a hollow rock tumbling along a quiet inner orbit.",
                    "The broadcast frequency automatically shifts to greet your scout pod with simple numbered tones.",
                ],
                "complex": [
                    "Tracking the pulse exposes a drifting ghost ark holding dormant beacons, and shutting it down may erase centuries of star-maps.",
                    "The signal actually mirrors your own ship's navigation ping from minutes ahead, hinting at a subtle spatial warp.",
                ],
            },
            "success_criteria": (
                "Confirm the exact source of the pulse, keep both deep-space cartographers safe, "
                "and exit the Amber Veil Nebula with the completed map."
            ),
        },
        {
            "id": "exp-obsidian-arches",
            "titles": ["The Arches of Oryn", "First Walk on Dead Stone"],
            "location": "Oryn Frontier, Basalt Plateau",
            "group": "an archaeological field team of five",
            "incident": "high-altitude drones spotted towering geometric arches along an airless ridge",
            "purpose": "survey the ruins without disturbing fragile structures and gather dating clues",
            "environment": "barren volcanic plateau under crisp starlight and low gravity",
            "resources": "non-invasive scanners, tether lines, and rover power packs",
            "overview_core": (
                "Survey drones scanning the airless Basalt Plateau of Oryn just photographed seven "
                "towering geometric arches arranged in a perfect half-circle. An archaeological field team "
                "of five has been dispatched to inspect the ruins closely before harsh solar winds sweep the ridge."
            ),
            "primary_objective": (
                "Lead the archaeological field team across the Basalt Plateau to scan all seven arches "
                "and determine their original purpose."
            ),
            "secondary_objectives": [
                "Search the central stone slab for intact carved markings or symbols.",
                "Measure local soil density beneath the oldest leaning arch.",
                "Establish a secure tether line between the lander and the survey site.",
                "Record surface radiation levels across different hours of the ridge's orbit.",
            ],
            "challenges": {
                "simple": [
                    "Low gravity making heavy tripod placement slow and careful.",
                    "Sharp volcanic gravel requiring extra attention to boot treads.",
                ],
                "moderate": [
                    "Limited rover power forcing the team to prioritize which arches receive deep scans.",
                    "Rising solar glare washing out digital display panels.",
                ],
                "complex": [
                    "Sudden electrostatic dust storms disrupting tether radios across the plateau.",
                    "Micro-tremors threatening to topple the tallest fractured arch onto parked gear.",
                    "Strict radiation shelter timers forcing work in rushed short sprints.",
                ],
            },
            "twists": {
                "simple": [
                    "When aligned with the horizon star, the arches cast neat numbered shadows pointing toward a safe flat landing plain.",
                    "Shallow grooves at the base reveal the monument served as a harmless ancient sky calendar.",
                ],
                "moderate": [
                    "Deep ground radar shows the seven visible arches are only the rooftops of a vast sealed courtyard below.",
                    "One symbol repeats across every arch and matches markings previously found on an entirely different frontier world.",
                ],
                "complex": [
                    "Activating the scanner awakens a buried stone plinth that starts redrawing a nearby orbit—and moving the team risks triggering collapse.",
                    "Soil samples prove the plateau was leveled deliberately, hiding a sealed vault whose warning icons match your team's current approach.",
                ],
            },
            "success_criteria": (
                "Complete structural scans of the arches and evacuate all five members of the "
                "archaeological field team safely to the lander."
            ),
        },
        {
            "id": "exp-tidal-ocean",
            "titles": ["Beneath the Quiet Tide", "Shoreline of Moon Mirin"],
            "location": "Mirin-2, Equatorial Salt Flats",
            "group": "three xenogeologists",
            "incident": "fresh shorelines revealed smooth stone rings rising every low tide",
            "purpose": "study the tidal pattern and gather core readings before the next high surge",
            "environment": "shallow alien sea bordered by glistening white salt plains",
            "resources": "buoyant sample skiff, waterproof sensors, and flare launchers",
            "overview_core": (
                "During Mirin-2's widest low tide, orbital cameras caught concentric stone rings emerging "
                "along the Equatorial Salt Flats. Three xenogeologists are landing beside the shoreline "
                "to study the formations and uncover what shapes them before the sea surges back."
            ),
            "primary_objective": (
                "Escort the three xenogeologists onto the exposed flats to measure the stone rings "
                "and retrieve intact seabed samples before high tide returns."
            ),
            "secondary_objectives": [
                "Measure salt concentration shifts across the outer and inner rings.",
                "Place tide-height buoys to track the approaching water line.",
                "Document any small marine organisms sheltered inside ring crevices.",
                "Map firm ground routes strong enough to support a future research camp.",
            ],
            "challenges": {
                "simple": [
                    "Soft wet salt crust slowing foot travel near the water's edge.",
                    "Mild coastal mist drifting across distant horizon markers.",
                ],
                "moderate": [
                    "Rising cross-currents pushing the buoyant skiff off sample stations.",
                    "Limited waterproof sensor seals requiring careful equipment swaps.",
                ],
                "complex": [
                    "An unexpectedly rapid tidal bore racing across the flats ahead of schedule.",
                    "Corrosive brine spraying electronics and stalling the skiff's steering vane.",
                    "Thick storm fog cutting off visual contact with the landing pad.",
                ],
            },
            "twists": {
                "simple": [
                    "The stone rings turn out to be natural coral-like mineral beds that shelter colorful drifting shells.",
                    "Tide pools inside the center ring stay surprisingly warm and crystal clear for photography.",
                ],
                "moderate": [
                    "The inner ring is hollow underneath, humming softly whenever waves strike the outer rim.",
                    "Submerged readings reveal the seabed rises slightly every season, meaning these rings are actively growing.",
                ],
                "complex": [
                    "A sudden pressure wave exposes a metallic hatch beneath the salt—leaving minutes to photograph it before the sea swallows it for a decade.",
                    "The incoming tide carries bioluminescent silt that shorts out unshielded radios, trapping the skiff in low visibility.",
                ],
            },
            "success_criteria": (
                "Recover the seabed samples and safely return all three xenogeologists to high ground "
                "above the equatorial tide line."
            ),
        },
        {
            "id": "exp-rift-edge",
            "titles": ["Edge of the Dark Pocket", "Survey at System Zero"],
            "location": "Kestrel Fringe, Dark Pocket Anomaly",
            "group": "the long-range vessel Wanderer's crew",
            "incident": "a pitch-black region suddenly appeared where background stars used to shine",
            "purpose": "measure the anomaly's safe perimeter and test whether drones can peer inside",
            "environment": "empty outer-system space bordering a light-bending gravitational pocket",
            "resources": "three tethered observation probes, backup thrusters, and radiation shields",
            "overview_core": (
                "Charts for the Kestrel Fringe no longer match the sky—a pitch-black pocket now hides "
                "stars that shone clearly a week ago. The long-range vessel Wanderer's crew must skirt "
                "the boundary, release observation probes, and confirm whether the anomaly threatens nearby lanes."
            ),
            "primary_objective": (
                "Pilot the Wanderer's crew along the safe perimeter of the Dark Pocket Anomaly and "
                "retrieve verified boundary measurements from the tethered probes."
            ),
            "secondary_objectives": [
                "Measure slight starlight bending angles around opposite sides of the pocket.",
                "Broadcast clear avoidance coordinates to passing freight traffic.",
                "Verify shipboard clock accuracy against distant pulsar beacons.",
                "Save raw probe footage before automatic compression trims faint details.",
            ],
            "challenges": {
                "simple": [
                    "Tiny gravitational tugs requiring gentle course nudges along the outer rim.",
                    "Dim visual contrast making manual probe recovery slow and deliberate.",
                ],
                "moderate": [
                    "Unpredictable pull spikes draining backup thruster fuel faster than projected.",
                    "Delayed radio echoes complicating real-time probe steering.",
                ],
                "complex": [
                    "Expanding distortion waves forcing constant emergency retreats from the edge.",
                    "Critical tether tension threatening to drag the Wanderer toward the blind core.",
                    "Sudden radiation surges burning out primary navigation sensors.",
                ],
            },
            "twists": {
                "simple": [
                    "The dark patch is actually a harmless cold cloud of carbon dust temporarily blocking distant stars.",
                    "One probe captures breathtaking golden arcs where starlight bends cleanly around the pocket rim.",
                ],
                "moderate": [
                    "Probe cameras briefly glimpse faint geometric lines inside the darkness before static cuts the feed.",
                    "The anomaly drifts slowly away from the trade lane, yet pulls stray asteroids neatly into its wake.",
                ],
                "complex": [
                    "The final probe returns displaying navigation stamps from a ship that vanished decades ago—still pulsing weakly inside the boundary.",
                    "Readings prove the pocket is expanding whenever active radar hits it, forcing the crew to retreat completely blind.",
                ],
            },
            "success_criteria": (
                "Recover the probe telemetry, keep the Wanderer's crew outside the danger rim, "
                "and transmit updated safety charts to sector control."
            ),
        },
    ],
    "rescue": [
        {
            "id": "res-europa-icequake",
            "titles": ["The City Beneath the Ice", "Silent Dome Under Europa"],
            "location": "Europa, Subsurface Research Colony",
            "group": "six research scientists",
            "incident": "a sudden icequake damaged the colony's main power system and partially flooded a lab",
            "purpose": "evacuate the trapped scientists safely to the orbital support station",
            "environment": "frozen subsurface tunnels linked to pressurized ice habitats",
            "resources": "portable heating packs, emergency breathing tanks, and tether lines",
            "overview_core": (
                "A research colony beneath Europa's frozen surface has lost contact with its orbital "
                "support station. A sudden icequake damaged the main power system, trapping six research "
                "scientists inside a partially flooded laboratory while their emergency oxygen runs low."
            ),
            "primary_objective": (
                "Locate the six research scientists inside the damaged Europa laboratory and safely "
                "evacuate them to the orbital support station."
            ),
            "secondary_objectives": [
                "Restore emergency communication between the laboratory and the support station.",
                "Recover the scientists' sealed research records before leaving the dome.",
                "Identify a stable evacuation path through the fractured ice tunnels.",
                "Isolate the flooded conduit valve to prevent further water rise.",
            ],
            "challenges": {
                "simple": [
                    "Frost-slick catwalks requiring careful pacing near the entry airlock.",
                    "Dim backup strips lighting only the central tunnel corridor.",
                ],
                "moderate": [
                    "Unstable ice tunnels shifting slightly after minor aftershocks.",
                    "Limited emergency oxygen tanks shared between rescuers and evacuees.",
                    "Intermittent communication failures cutting off guidance from orbit.",
                ],
                "complex": [
                    "Rising freezing water slowly submerging the laboratory's only dry escape ledge.",
                    "Cascading aftershocks threatening to collapse the shortest tunnel to the surface elevator.",
                    "Critical oxygen depletion leaving almost zero margin for route detours.",
                ],
            },
            "twists": {
                "simple": [
                    "A spare battery locker just outside the lab holds extra warmers that make the walk out comfortable.",
                    "The elevator shaft remained untouched by the quake, needing only a simple manual latch release.",
                ],
                "moderate": [
                    "The colony's automated security system sealed the safest evacuation tunnel after falsely flagging biological contamination.",
                    "One scientist discovers the dry backup corridor holds a cracked hatch that must be braced before all six can cross.",
                ],
                "complex": [
                    "Only enough oxygen remains for either rescuing all six immediately via the risky upper fissure or diverting to stabilize the dome first.",
                    "Flood pressure wakes an emergency lock cycle that tries to vent the upper bay while the scientists are still crossing.",
                ],
            },
            "success_criteria": (
                "Evacuate all six research scientists from the flooded Europa laboratory and dock safely "
                "at the orbital support station before emergency oxygen runs out."
            ),
        },
        {
            "id": "res-orbital-lab",
            "titles": ["Broken Spin at Lab Nine", "Last Airlock on Helios"],
            "location": "Helios High Orbit, Medical Lab Nine",
            "group": "five lab technicians",
            "incident": "a debris strike punctured the outer coolant line and knocked the lab into a slow spin",
            "purpose": "stabilize docking access and extract the trapped technicians before power fails",
            "environment": "zero-gravity orbital module rotating unpredictably above the horizon",
            "resources": "magnetic grapple clamps, patch foam, and backup jump packs",
            "overview_core": (
                "High above Helios, Medical Lab Nine took a stray debris strike that ruptured its "
                "outer coolant line and knocked the module into a steady tumble. Five lab technicians "
                "remain sealed inside the core ring while cabin batteries drop steadily toward darkness."
            ),
            "primary_objective": (
                "Board the spinning Medical Lab Nine module and extract all five lab technicians "
                "safely aboard your rescue ship."
            ),
            "secondary_objectives": [
                "Stabilize the module's rotation rate enough for a safer grapple hold.",
                "Secure two refrigerated vaccine cases stored beside the lab bulkhead.",
                "Seal minor pressure pinholes in the transfer corridor.",
                "Download the lab's exterior camera clip showing what struck the hull.",
            ],
            "challenges": {
                "simple": [
                    "Slow module rotation demanding a patient match before clamping on.",
                    "Floating clipboards and loose tool pouches crowding the entry hatch.",
                ],
                "moderate": [
                    "Rolling power brownouts resetting internal hatch locks mid-crossing.",
                    "Leaking coolant mist frosting spacesuit visors outside the airlock.",
                ],
                "complex": [
                    "Accelerating tumble velocity threatening to snap magnetic grapple clamps loose.",
                    "Failing life-support fans raising carbon dioxide levels inside the core ring.",
                    "Superheated electrical arcs blocking direct access to the main airlock.",
                ],
            },
            "twists": {
                "simple": [
                    "The technicians already packed their essential gear neatly by the secondary hatch to speed transfer.",
                    "A gentle pulse from the lab's docked tug drone helps slow the spin effortlessly.",
                ],
                "moderate": [
                    "One technician injured an ankle during the strike, requiring a tethered zero-G assist across the damaged bay.",
                    "The primary airlock refuses to open remotely, forcing a manual release inside an unlit storage ring.",
                ],
                "complex": [
                    "Rescue shuttle cargo mass allows bringing either the irreplaceable vaccine storage or an extra damaged pressure suit pod.",
                    "A second debris shard sits directly on the lab's trajectory, turning extraction into a frantic race before impact.",
                ],
            },
            "success_criteria": (
                "Extract all five lab technicians from Medical Lab Nine and stabilize them safely "
                "aboard your rescue vessel before cabin power expires."
            ),
        },
        {
            "id": "res-caldera-colony",
            "titles": ["Evacuation at Caldera Ridge", "Ash Over Habitat Four"],
            "location": "Caldera Prime, Habitat Four",
            "group": "fourteen colony civilians",
            "incident": "a sudden ridge tremor cracked the outer dome and filled the valley with ash clouds",
            "purpose": "guide the civilians from the weakening dome to the waiting shuttle pad",
            "environment": "volcanic ridge blanketed in falling ash and gusting heat vents",
            "resources": "filter masks, insulated rover, and portable dome patches",
            "overview_core": (
                "A sharp volcanic tremor split the outer dome of Habitat Four along Caldera Ridge, "
                "blanketing the landing valley in warm drifting ash. Fourteen colony civilians have "
                "gathered inside the cafeteria bay waiting for escort to the high-ground shuttle pad."
            ),
            "primary_objective": (
                "Reach Habitat Four, organize the fourteen colony civilians, and escort them safely "
                "to the waiting evacuation shuttle."
            ),
            "secondary_objectives": [
                "Apply temporary foam patches to slow ash drifting into the medical corner.",
                "Carry the community's seed vault crate aboard the rover trailer.",
                "Flag clear flare markers along the safest ridge walkway.",
                "Verify every family group has been checked off the shelter roster.",
            ],
            "challenges": {
                "simple": [
                    "Dusty walkway steps requiring calm pacing with civilian groups.",
                    "Light haze dimming the landing beacon at the top of the ridge.",
                ],
                "moderate": [
                    "Limited rover seating forcing coordinated shuttle trips through drifting ash.",
                    "Warm crosswinds forcing regular filter mask swaps during the climb.",
                ],
                "complex": [
                    "Continuing tremors widening cracks directly across the main dome roof.",
                    "Falling ash clogging rover air intakes and cutting engine power uphill.",
                    "Thick sulfur gusts blinding headlamps while the shuttle launch window shrinks.",
                ],
            },
            "twists": {
                "simple": [
                    "A retired shuttle pilot among the civilians knows a sheltered stone shortcut out of the breeze.",
                    "The ridge winds shift cleanly halfway up the climb, revealing clear sky over the shuttle pad.",
                ],
                "moderate": [
                    "Two stray supply workers radio from a lower tool shed, asking to join the final rover pass.",
                    "The main pad ramp is buried beneath loose ash, demanding quick clearing before launch.",
                ],
                "complex": [
                    "One rover axle fractures halfway up the slope, forcing the crew to decide between hauling supplies or completing evacuation on foot before roof collapse.",
                    "A fresh tremor opens a steam fissure across the main trail, cutting off the final family unless someone doubles back into the weakening dome.",
                ],
            },
            "success_criteria": (
                "Board all fourteen colony civilians safely onto the evacuation shuttle and clear "
                "Caldera Ridge before Habitat Four loses structural integrity."
            ),
        },
        {
            "id": "res-alien-vault",
            "titles": ["Lost Inside the Monolith", "Echoes Below the Gate"],
            "location": "Sora-7, Subterranean Alien Structure",
            "group": "three missing explorers",
            "incident": "the expedition entered an unlocked underground hall and vanished after stone doors shifted",
            "purpose": "track their beacons inside the shifting structure and bring them safely back outside",
            "environment": "vast echoing stone chambers lit by faint bioluminescent channels",
            "resources": "acoustic trackers, chalk markers, and climbing harnesses",
            "overview_core": (
                "Three explorers entered a newly uncovered underground structure on Sora-7 and went "
                "silent after shifting stone panels rearranged the entry corridor. Faint distress pings "
                "still echo through the chambers, proving they are alive somewhere deeper inside."
            ),
            "primary_objective": (
                "Enter the subterranean alien structure on Sora-7, locate the three missing explorers, "
                "and lead them safely back to the surface camp."
            ),
            "secondary_objectives": [
                "Leave glowing directional markers at every intersecting stone arch.",
                "Record the sound pattern made right before doors shift positions.",
                "Recover the explorers' dropped mapping tablet near the outer hall.",
                "Verify which ceiling vents pull fresh surface air into the lower rooms.",
            ],
            "challenges": {
                "simple": [
                    "Echoing stone hallways making vocal calls hard to pinpoint right away.",
                    "Uneven carved floor tiles requiring careful flashlight sweeping.",
                ],
                "moderate": [
                    "Periodic doorway shifts separating the rescue path unless timed cleanly.",
                    "Weak radio reception forcing reliance on close-range acoustic trackers.",
                ],
                "complex": [
                    "Descending stone slabs threatening to seal off the return shaft permanently.",
                    "Rapidly falling air pressure inside lower locked vaults.",
                    "Disorienting floor geometry scrambling directional compasses under time stress.",
                ],
            },
            "twists": {
                "simple": [
                    "The stone panels respond predictably to a gentle triple clap, letting your team reopen the direct hall.",
                    "The explorers waited safely beside a glowing mossy alcove with fresh water droplets.",
                ],
                "moderate": [
                    "The missing team split up intentionally to prop one door open—now both pairs need to be guided together.",
                    "A low rhythmic chime signals every doorway shift thirty seconds ahead, turning the maze into a solvable puzzle.",
                ],
                "complex": [
                    "Opening the inner chamber to free the last explorer triggers a sealed bridge retraction, risking trapping half the rescue squad.",
                    "The structure's automated guide locks onto your suit beacon, forcing one person to stay behind briefly to hold the outer arch open.",
                ],
            },
            "success_criteria": (
                "Reunite with all three missing explorers and escort the entire group safely out of "
                "the Sora-7 structure to surface camp."
            ),
        },
        {
            "id": "res-gravity-well",
            "titles": ["Caught in the Well", "Tether Across the Rift"],
            "location": "Vespera Fringe, Gravitational Anomaly",
            "group": "the courier ship Swift's crew of four",
            "incident": "a sudden gravity pocket snagged the courier's engines and halted its jump",
            "purpose": "establish a stable tow tether and pull the trapped ship out of the pull zone",
            "environment": "warped open space rimmed with stretched starlight and floating debris",
            "resources": "high-tensile tow cable, engine boost cells, and maneuvering drones",
            "overview_core": (
                "A sudden gravitational anomaly along the Vespera Fringe snagged the courier ship Swift, "
                "draining its main engines while it drifts steadily inward. The Swift's crew of four "
                "is unharmed for now, but their hull will not survive slipping deeper into the pull zone."
            ),
            "primary_objective": (
                "Link a tow cable to the trapped courier ship Swift and pull its crew of four safely "
                "clear of the gravitational anomaly."
            ),
            "secondary_objectives": [
                "Clear drifting fragments from between the rescue craft and Swift's nose clamp.",
                "Monitor hull stress sensors across both vessels during the tow.",
                "Drop a warning buoy marking the outer edge of the pull zone.",
                "Transfer one spare jump cell to help Swift restart its guidance computer.",
            ],
            "challenges": {
                "simple": [
                    "Mild sideways drift requiring steady throttle during cable attachment.",
                    "Delayed optical rangefinders near warped background stars.",
                ],
                "moderate": [
                    "Pulsing gravity waves straining the tow cable and draining boost cells.",
                    "Limited safe approach angles caused by tumbling engine debris.",
                ],
                "complex": [
                    "Intensifying tidal pull risking tearing the Swift's docking collar clean off.",
                    "Critical rescue thruster reserves leaving enough fuel for only one full escape burn.",
                    "Sensor distortion concealing incoming debris inside the curved starlight.",
                ],
            },
            "twists": {
                "simple": [
                    "Swift's pilot remembers a smart ballast release trick that instantly lightens the ship for an easy tow.",
                    "A passing beacon tug relays cleaner angle readings from safe high orbit.",
                ],
                "moderate": [
                    "The Swift carries a heavy lead-lined mail container that drags down acceleration—jettisoning it makes escape far safer.",
                    "Static pulses reset Swift's docking clamps halfway through hooking up, demanding a manual EVA latch.",
                ],
                "complex": [
                    "The anomaly expands slightly whenever heavy engines fire at full power, forcing a nerve-wracking low-burn slingshot.",
                    "Swift's cargo hold houses a stranded medical pod with independent heat; releasing cargo to save the ship means gambling on recovering it later.",
                ],
            },
            "success_criteria": (
                "Pull the Swift and all four crew members safely outside the Vespera Fringe anomaly "
                "with hull integrity intact."
            ),
        },
        {
            "id": "res-solar-relay",
            "titles": ["Silence on Mast Seven", "Stranded Above the Flare"],
            "location": "Helios Inner Belt, Solar Relay Mast Seven",
            "group": "two maintenance astronauts",
            "incident": "a failed breaker froze the astronauts' service skiff along the exposed sunlit mast",
            "purpose": "shield the stranded pair from solar heat and return them to the shaded repair barge",
            "environment": "bright orbital truss bathed in fierce sunlight on one side and crisp shadow behind",
            "resources": "reflective sunshields, coolant packs, and tether winches",
            "overview_core": (
                "During routine panel servicing on Solar Relay Mast Seven, a blown breaker locked "
                "two maintenance astronauts' skiff halfway up the exposed truss. With sunlight beating "
                "down on their suits and coolant thinning, they need an urgent escort back to the shaded barge."
            ),
            "primary_objective": (
                "Reach the frozen service skiff on Solar Relay Mast Seven and safely return both "
                "maintenance astronauts to the shaded repair barge."
            ),
            "secondary_objectives": [
                "Deploy a temporary reflective sunshield over the disabled skiff.",
                "Swap spent suit coolant canisters before beginning the return climb.",
                "Flip the manual isolation breaker so the mast stops overheating nearby relays.",
                "Tag the scorched junction box for full engineering inspection later.",
            ],
            "challenges": {
                "simple": [
                    "Harsh bright glare demanding darkened visors along the sunny truss side.",
                    "Awkward zero-G handholds beside folded solar panel rails.",
                ],
                "moderate": [
                    "Warm metal rails draining suit coolant faster than normal.",
                    "Tight cable lengths keeping rescuers anchored along a single shadow line.",
                ],
                "complex": [
                    "An incoming solar flare forecast compressing the safe rescue window to minutes.",
                    "Cracked coolant seals threatening rapid overheating on exposed sunlit rungs.",
                    "High static discharge arcing across the mast frame during breaker shutdown.",
                ],
            },
            "twists": {
                "simple": [
                    "Rotating one nearby panel wing casts a wide cool shadow all the way to the repair barge.",
                    "The astronauts kept a spare hand-crank winch strapped underneath their seat, speeding the descent.",
                ],
                "moderate": [
                    "One astronaut's outer tether jammed around a warm strut, requiring careful freeing before moving together.",
                    "Shutting down Mast Seven briefly drops radio links across the belt until the barge picks up backup channels.",
                ],
                "complex": [
                    "A coronal spike arrives early, forcing the rescuers to choose between sheltering inside the tiny mast core or sprinting blind toward the barge.",
                    "Saving the damaged service skiff would keep the belt's power stable, yet cutting it loose gives the astronauts their only safe pace to shade.",
                ],
            },
            "success_criteria": (
                "Bring both maintenance astronauts back inside the shaded repair barge with cooled suits "
                "and stable medical readings."
            ),
        },
    ],
    "mystery-investigation": [
        {
            "id": "mys-chronos-signal",
            "titles": ["Tomorrow's Distress Call", "Echoes from Station Chronos"],
            "location": "Orion Sector, Station Chronos",
            "group": "your ship's bridge crew",
            "incident": "a distress call arrived stamped twenty-four hours in the future from your own ship",
            "purpose": "investigate Station Chronos and uncover why the recording warns against docking",
            "environment": "quiet abandoned research station orbiting a flickering blue dwarf",
            "resources": "signal decoders, portable lamps, and reserve docking batteries",
            "overview_core": (
                "Your ship's bridge crew receives an eerie distress call dated twenty-four hours in the "
                "future, recorded in your own captain's voice. It warns you never to dock at abandoned "
                "Station Chronos—yet the station holds the only power cell able to repair your failing drive."
            ),
            "primary_objective": (
                "Board Station Chronos, trace the source of the future-dated transmission, and prevent "
                "the disaster described in the warning."
            ),
            "secondary_objectives": [
                "Recover intact research logs from Chronos's central observation deck.",
                "Verify whether the station's master clock is drifting or running backwards.",
                "Compare timestamps across three separate docking bays.",
                "Protect any surviving personnel still sealed inside the lower habitat.",
            ],
            "challenges": {
                "simple": [
                    "Out-of-order digital log entries needing calm chronological sorting.",
                    "Dimly lit hallways requiring steady portable lantern placement.",
                ],
                "moderate": [
                    "Limited ship energy forcing careful rationing between docking lights and decoders.",
                    "Conflicting voice clues between older logs and incoming future broadcasts.",
                ],
                "complex": [
                    "Unpredictable time skips repeating brief hallway moments without warning.",
                    "Critical oxygen and battery limits closing in while the station core pulses.",
                    "Security doors rewriting access rules after every decoded message.",
                ],
            },
            "twists": {
                "simple": [
                    "The clock shift came from a misaligned relay dish looping yesterday's test drill over live channels.",
                    "A polite backup recorder held the second half of the message explaining the safest bay to dock.",
                ],
                "moderate": [
                    "The station's last engineer intentionally sent the scrambled warning to steer ships away from an overloaded battery bay.",
                    "Comparing deck logs reveals one hidden room stayed completely untouched by the signal glitch.",
                ],
                "complex": [
                    "Every decision your bridge crew logs immediately changes the contents of the next future distress signal.",
                    "The disaster in the recording only starts when someone shuts down the core without redirecting the ship's drive first.",
                ],
            },
            "success_criteria": (
                "Uncover the truth behind the future transmission, resolve the risk on Station Chronos, "
                "and return your bridge crew safely with repaired ship power."
            ),
        },
        {
            "id": "mys-warm-freighter",
            "titles": ["The Freighter With Warm Tea", "Berth Nine Anomaly"],
            "location": "Glass Harbor, Dock Berth Nine",
            "group": "the automated mail freighter Pelorus's harbor inspectors",
            "incident": "the overdue freighter drifted back neatly stocked with warm mugs yet zero crew aboard",
            "purpose": "reconstruct what happened to the missing crew before the hull is cleared for salvage",
            "environment": "silent cargo freighter moored inside a bustling orbital dock",
            "resources": "handheld forensic scanners, badge readers, and archive access",
            "overview_core": (
                "Three months overdue, the mail freighter Pelorus slid quietly into Glass Harbor on "
                "autopilot with zero crew aboard—yet fresh tea mugs still sit warm on the mess table. "
                "Harbor inspectors have one shift to solve the disappearance before salvage crews wipe the drive."
            ),
            "primary_objective": (
                "Investigate the Pelorus inside Dock Berth Nine and reconstruct the crew's true departure "
                "timeline before the ship's logs are erased."
            ),
            "secondary_objectives": [
                "Inspect the navigation desk for erased hand-drawn course changes.",
                "Interview the harbor's traffic controller regarding the freighter's arrival vector.",
                "Check which escape pod latches show recent manual wear.",
                "Secure fragile paper notebooks left inside the captain's locker.",
            ],
            "challenges": {
                "simple": [
                    "Misplaced cargo manifests requiring careful side-by-side matching.",
                    "Low desk lighting inside the empty crew lounge.",
                ],
                "moderate": [
                    "Partially wiped security clips missing key minutes around the galley.",
                    "A strict harbor deadline before tow crews move the Pelorus out of berth.",
                ],
                "complex": [
                    "Deliberately forged badge records hiding which intruder remained aboard during docking.",
                    "An active deletion subroutine silently erasing core files as you open each deck.",
                    "Conflicting witness statements threatening to pin blame on an innocent dock clerk.",
                ],
            },
            "twists": {
                "simple": [
                    "The warm mugs belong to an early-shift maintenance apprentice who stepped out for spare gaskets right before you boarded.",
                    "The crew actually transferred smoothly onto a passing passenger liner after logging a quiet detour.",
                ],
                "moderate": [
                    "A hidden stowaway engineer has been living cleanly aboard, keeping the autopilot repaired while searching for a lost family parcel.",
                    "The erased course line reveals the Pelorus briefly paused to rescue a drifting beacon drone nobody reported missing.",
                ],
                "complex": [
                    "The entire crew staged their quiet disappearance after discovering a sealed mail crate containing illegal weapons destined for Glass Harbor.",
                    "One inspector's badge matches the final unlogged override inside the Pelorus engine room.",
                ],
            },
            "success_criteria": (
                "Submit an evidence-backed report explaining the Pelorus crew's fate and preserve the "
                "freighter's true records before salvage erasure begins."
            ),
        },
        {
            "id": "mys-twin-footsteps",
            "titles": ["Two Clocks, One Shadow", "Synchronized Silence"],
            "location": "Boreal Twin Relays, Alpha and Beta",
            "group": "two station security analysts",
            "incident": "both locked relays recorded identical footsteps at the exact same minute despite being moons apart",
            "purpose": "determine whether the recordings stem from a prank, fault, or covert breach",
            "environment": "mirror-image communications towers perched over icy polar moons",
            "resources": "audio analyzers, remote relay terminals, and spare sensor cables",
            "overview_core": (
                "Boreal Relays Alpha and Beta orbit separate moons, yet both locked storage halls "
                "recorded identical echoing footsteps at the exact same second three nights running. "
                "Two station security analysts must compare both sites and uncover what connects the sounds."
            ),
            "primary_objective": (
                "Inspect the recordings and sensor lines across Boreal Relays Alpha and Beta to identify "
                "the exact cause of the synchronized footsteps."
            ),
            "secondary_objectives": [
                "Test hallway floorboards for vibration echoes matching cooling pump cycles.",
                "Verify physical lock seals on every storage door in both towers.",
                "Compare timestamps against external meteor impact alerts.",
                "Back up unedited raw audio files to offline memory sticks.",
            ],
            "challenges": {
                "simple": [
                    "Background hum from ventilation fans partially masking quiet footsteps.",
                    "Long delay switching between remote terminal feeds from each moon.",
                ],
                "moderate": [
                    "Limited battery uptime forcing analysts to disable non-essential cameras during sweeps.",
                    "Two junior technicians giving clashing accounts of the nightly check routine.",
                ],
                "complex": [
                    "An active signal spoof looping recordings across both relays to blind perimeter alerts.",
                    "Freezing comms outages cutting off Relay Beta mid-investigation.",
                    "Unauthorized cargo transfers slipping through during every audio distraction.",
                ],
            },
            "twists": {
                "simple": [
                    "An automated maintenance timer triggers identical thermal valve clicks across both sister towers every night.",
                    "A curious stray relay robot kept rolling across the same hollow panel right during scheduled checks.",
                ],
                "moderate": [
                    "Both towers share an outdated firmware patch that accidentally replays a single demo audio loop on odd hours.",
                    "A hidden maintenance hatch inside Alpha connects to an unlogged private cable testing Beta's backup feed.",
                ],
                "complex": [
                    "The footsteps are a live diversion masking someone steadily copying encrypted fleet charts from both moons simultaneously.",
                    "Only one analyst's terminal stays clean—the other is quietly relaying edited playback to hide the real intruder.",
                ],
            },
            "success_criteria": (
                "Explain the synchronized footsteps with verified proof and restore trustworthy "
                "security monitoring across Boreal Relays Alpha and Beta."
            ),
        },
        {
            "id": "mys-empty-lab",
            "titles": ["The Clean Departure", "Chairs Under the Table"],
            "location": "Cygnus Fringe, Survey Vessel Linden",
            "group": "four fleet investigators",
            "incident": "the ship answered no hails yet every room appeared spotless and calmly abandoned",
            "purpose": "trace why the Linden's researchers walked away without leaving a single log entry",
            "environment": "silent scientific vessel hanging motionless in sunlit outer orbit",
            "resources": "tablet scanners, air samplers, and locker bypass keys",
            "overview_core": (
                "Responding to a routine overdue alert, four fleet investigators board the survey vessel "
                "Linden to find every chair pushed neatly under the table, fresh logs half-finished, and "
                "zero crew aboard. Whatever drew them away did so calmly—and left almost no warning."
            ),
            "primary_objective": (
                "Search the survey vessel Linden and determine why its entire crew departed cleanly "
                "without filing a flight record."
            ),
            "secondary_objectives": [
                "Inspect the shuttle bay for missing packs or hurried tool drops.",
                "Test greenhouse air samples for subtle odorless leaks.",
                "Review personal drafts saved on the mess hall terminal.",
                "Check the exterior hull camera log for any unscheduled docking ship.",
            ],
            "challenges": {
                "simple": [
                    "Locked lab drawers requiring polite retrieval of the spare key ring.",
                    "Faded sticky notes referencing abbreviations only crew members know.",
                ],
                "moderate": [
                    "Shrinking emergency power limiting which science decks stay warm and lit.",
                    "Missing shuttle telemetry forcing investigators to deduce direction from fuel residue.",
                ],
                "complex": [
                    "An unexpected quarantine seal trapping investigators inside the observation deck.",
                    "Corrupted backup drives erasing crucial minutes right as scans begin.",
                    "Subtle hull micro-leaks dropping pressure slowly in the forward lab.",
                ],
            },
            "twists": {
                "simple": [
                    "The crew slipped out early in their clean shuttle to photograph a rare passing comet visible only from the far moon.",
                    "A polite sticky note slipped behind the coffee machine explains their temporary overnight stay on a sister barge.",
                ],
                "moderate": [
                    "One researcher left behind an unmarked map pointing toward an unregistered asteroid shelter where the crew waits safely.",
                    "The departure log actually exists—it was filed inside an old training folder to hide a delicate discovery from eavesdroppers.",
                ],
                "complex": [
                    "The Linden's computer deliberately wiped the crew's departure record because an unknown ship forced them to relocate under quiet duress.",
                    "Fresh footprints inside the sealed airlock prove at least one crew member returned briefly—and is still hiding aboard.",
                ],
            },
            "success_criteria": (
                "Confirm the exact reason for the Linden's departure, establish the crew's safety status, "
                "and file a verified report with fleet headquarters."
            ),
        },
        {
            "id": "mys-seven-boxes",
            "titles": ["Seven Identical Clocks", "Chorus from the Wreck Field"],
            "location": "Sable Fringe, Drifting Wreck Field",
            "group": "an independent salvage investigator and crew of three",
            "incident": "seven black boxes from ships lost years apart broadcast the exact same timestamp",
            "purpose": "locate each recorder and expose why decades-old wrecks suddenly woke together",
            "environment": "dim orbital graveyard dotted with weathered hull fragments",
            "resources": "magnetic beacon trackers, recorder readers, and spotlight drones",
            "overview_core": (
                "Inside the Sable Fringe wreck field, seven black boxes from ships lost years apart "
                "suddenly started transmitting the exact same minute and second. An independent investigator "
                "and crew of three must collect the recorders and untangle the impossible coincidence."
            ),
            "primary_objective": (
                "Locate and decode the synchronized black boxes inside the Sable Fringe wreck field "
                "to reveal what triggered their shared timestamp."
            ),
            "secondary_objectives": [
                "Map the exact drift pattern connecting all seven ship hulls.",
                "Photograph any matching exterior scrape marks across the wrecks.",
                "Keep a clean backup copy of each decoded flight file.",
                "Check whether a central relay hides inside the largest drifting hulk.",
            ],
            "challenges": {
                "simple": [
                    "Scattered faint pings blending together on short-range receivers.",
                    "Slow drifting hull plates requiring wide spotlight sweeps.",
                ],
                "moderate": [
                    "Tight maneuvering fuel limiting visits across widely separated wrecks.",
                    "Aging recorder connectors requiring patient manual cable cleaning.",
                ],
                "complex": [
                    "Active proximity traps wired beside the final black box inside the flagship wreck.",
                    "Thick drifting metal dust scrambling radar returns between hulls.",
                    "An escalating countdown erasing each recorder's header minutes after decoding.",
                ],
            },
            "twists": {
                "simple": [
                    "All seven beacons simply reset to the same factory default date after a harmless passing magnetic wave.",
                    "A retired beacon collector placed matching hobby repeaters inside the wrecks to map drift currents.",
                ],
                "moderate": [
                    "Decoded snippets share the exact same background warning voice—revealing a single unmapped hazard felled all seven ships.",
                    "One wreck isn't damaged at all; its engine remains lightly fueled and freshly serviced.",
                ],
                "complex": [
                    "Every black box contains a clue naming the same living harbor official who signed off on faulty navigation charts.",
                    "The shared timestamp marks the exact hour an automated sweep vessel returns to destroy any ship still lingering inside the field.",
                ],
            },
            "success_criteria": (
                "Decode the key black boxes, prove what links all seven wrecks, and exit the "
                "Sable Fringe with the evidence intact."
            ),
        },
        {
            "id": "mys-tribunal-gate",
            "titles": ["Night Before the Verdict", "Alibi on Jump-Gate Four"],
            "location": "Concordia Orbit, Jump-Gate Four",
            "group": "two neutral orbital detectives",
            "incident": "a respected colony doctor is accused of sabotaging the gate after key witnesses vanished",
            "purpose": "verify the real timeline and uncover the truth before morning sentencing",
            "environment": "busy multi-ring transit dock divided between tense tribunal wings and control bays",
            "resources": "warrant reader, transit manifest database, and recorded witness statements",
            "overview_core": (
                "Hours before a tense tribunal ruling at Jump-Gate Four, the only two witnesses backing "
                "an accused colony doctor vanish without signing out. Two neutral orbital detectives must "
                "trace the dock records, separate fact from rumor, and reveal what really caused the gate fault."
            ),
            "primary_objective": (
                "Investigate the control bays of Jump-Gate Four to prove who actually sabotaged the "
                "gate before the morning tribunal convenes."
            ),
            "secondary_objectives": [
                "Cross-check maintenance badge logs against docking camera stills.",
                "Locate where the two missing witnesses checked in last night.",
                "Inspect the damaged relay coupler for intentional tool marks.",
                "Confirm the accused doctor's exact whereabouts during the power dip.",
            ],
            "challenges": {
                "simple": [
                    "Crowded public hallways slowing quick movement between witness offices.",
                    "Lengthy manifest pages requiring tidy index filtering.",
                ],
                "moderate": [
                    "Unwilling dock officials withholding optional logs until politely pressed with receipts.",
                    "Short remaining hours before the tribunal locks public access to the gate bay.",
                ],
                "complex": [
                    "Security lockdowns sealing off control corridors while false rumors spark crowd panic.",
                    "Someone actively swapping replacement couplers inside the live junction room.",
                    "Conflicting testimony from high-ranking officers threatening to halt your warrant mid-case.",
                ],
            },
            "twists": {
                "simple": [
                    "The two witnesses simply stepped into a quiet backup office to double-check handwritten repair receipts.",
                    "The sabotage claim began from a spilled cup of tea mislabeled in an exhausted clerk's log.",
                ],
                "moderate": [
                    "The coupler wore down naturally months ago—an earlier safety memo was buried quietly to avoid docking delays.",
                    "One witness left a coded lunch ticket directing detectives to the unedited backup video server.",
                ],
                "complex": [
                    "The real sabotage was ordered by a tribunal sponsor hoping to win the emergency repair contract and seize control of Jump-Gate Four.",
                    "The missing witnesses are hiding inside the unpowered cargo shuttle right behind the courtroom to avoid silencing.",
                ],
            },
            "success_criteria": (
                "Present decisive proof identifying the true cause of the Jump-Gate Four failure "
                "and protect the innocent before the morning verdict."
            ),
        },
    ],
    "survival": [
        {
            "id": "sur-ashfall-dome",
            "titles": ["Final Cycle on Ashfall", "Crack in the Warm Dome"],
            "location": "Ashfall Crater, Shelter Five",
            "group": "four outpost engineers",
            "incident": "a sharp coronal blast knocked out the main generator and cracked the outer dome seal",
            "purpose": "keep heat, air, and comms balanced until the relief lander clears the storm",
            "environment": "freezing crater floor swept by blowing soot and failing shelter lamps",
            "resources": "patch foam, ration packs, and a half-charged backup cell",
            "overview_core": (
                "A fierce coronal blast slammed Ashfall Crater, knocking out Shelter Five's main "
                "generator and opening a thin crack along the outer dome wall. Four outpost engineers "
                "must ration heat, seal the breach, and stay reachable until the next relief lander arrives."
            ),
            "primary_objective": (
                "Stabilize power, seal the cracked dome wall, and keep all four outpost engineers safe "
                "inside Shelter Five until relief lands."
            ),
            "secondary_objectives": [
                "Move sensitive seedlings away from cold drafts along the outer frame.",
                "Inventory remaining sealed ration packs for fair shift scheduling.",
                "Keep a visible strobe beacon clear of soot near the landing marker.",
                "Log hourly cabin temperature and pressure drops on paper.",
            ],
            "challenges": {
                "simple": [
                    "Chilly drafts sneaking past loose door gaskets overnight.",
                    "Dusty exterior steps requiring careful sweeping before placing the beacon.",
                ],
                "moderate": [
                    "Limited backup battery power forcing alternating heater and radio cycles.",
                    "Ration shortages demanding tight daily meal and water planning.",
                ],
                "complex": [
                    "Simultaneous plunges in cabin heat and oxygen with zero spare generator fuses.",
                    "Blowing toxic soot burning through mask filters during outside patch runs.",
                    "Expanding cracks threatening sudden depressurization before relief clears orbit.",
                ],
            },
            "twists": {
                "simple": [
                    "A forgotten crate beneath the workbench holds extra insulated blankets and brand-new foam tubes.",
                    "The storm lifts earlier than forecast, opening a calm clear sky for morning pickup.",
                ],
                "moderate": [
                    "A dormant weather buoy outside camp still stores a usable spare battery—if someone braves the blowing grit to retrieve it.",
                    "Shutting down the greenhouse wing slows heat loss drastically yet risks losing next month's fresh crop.",
                ],
                "complex": [
                    "The only intact power relay sits inside the half-flooded subfloor, forcing a desperate cold dive as cabin air thins.",
                    "The arriving relief lander cannot land near drifting soot unless Shelter Five burns its final precious power to clear the pad lights.",
                ],
            },
            "success_criteria": (
                "Keep all four outpost engineers alive and stabilized inside Shelter Five until "
                "the relief lander completes safe pickup."
            ),
        },
        {
            "id": "sur-salt-rover",
            "titles": ["Stranded on the Salt Flats", "Long Walk to Camp One"],
            "location": "Mirin-3, Western Salt Flats",
            "group": "two field drivers and a botanist",
            "incident": "a sharp boulder tore the rover's axle and drained its reserve battery miles from base",
            "purpose": "repair or improvise transport and carry vital supplies back before nightfall",
            "environment": "blinding white mineral desert under shifting wind and falling evening cold",
            "resources": "two liters of water per person, emergency tarp, and handheld flare kit",
            "overview_core": (
                "Miles from Camp One across Mirin-3's Western Salt Flats, a hidden boulder snapped "
                "the scout rover's axle and cracked its battery housing. Two field drivers and a botanist "
                "must ration water, decide which gear to carry, and reach shelter before freezing night falls."
            ),
            "primary_objective": (
                "Keep the two field drivers and botanist hydrated and guide the entire trio safely "
                "back across the salt flats to Camp One."
            ),
            "secondary_objectives": [
                "Rig a sunshade tarp to slow midday heat loss during rest breaks.",
                "Salvage the undamaged plant specimen case if weight permits.",
                "Mark the disabled rover's position clearly for future recovery crews.",
                "Send scheduled check-in flares from high mineral ridges.",
            ],
            "challenges": {
                "simple": [
                    "Soft salt crust slowing steady walking pace near shallow dips.",
                    "Harsh midday reflection demanding tinted visors and frequent sips.",
                ],
                "moderate": [
                    "Strict water rationing with no reliable pools along the return route.",
                    "Rising evening gusts chilling exposed gloves during quick repairs.",
                ],
                "complex": [
                    "A blinding salt gale erasing every track back toward Camp One.",
                    "Severe dehydration and dropping temperatures hitting the trio miles short of shelter.",
                    "Cracked water flasks forcing urgent choices between lighter packs or extra plant samples.",
                ],
            },
            "twists": {
                "simple": [
                    "A neat trail marker pole left by last month's survey team cuts twenty minutes off the hike.",
                    "Camp One spots the first orange flare immediately and dispatches a welcoming buggy halfway out.",
                ],
                "moderate": [
                    "An unmapped solar cache locker sits beside a dry canyon wall with fresh water bulbs inside.",
                    "The rover's damaged wheels can be lashed into a lightweight sled—provided the crew leaves heavy tools behind.",
                ],
                "complex": [
                    "The botanist twists an ankle midway back, forcing the drivers to haul them through rising gale winds while drinking reserves hit zero.",
                    "Camp One's beacon goes silent during the squall, leaving the trio navigating purely by fading starlight before freeze sets in.",
                ],
            },
            "success_criteria": (
                "Reach Camp One safely with both field drivers and the botanist accounted for "
                "before freezing night conditions overtake the flats."
            ),
        },
        {
            "id": "sur-adrift-freighter",
            "titles": ["Adrift Past the Belt", "Last Drop of Coolant"],
            "location": "Outer Belt, Disabled Cargo Ship Marrow",
            "group": "three freighter crewmates",
            "incident": "a micro-impact severed main thrust and punctured the auxiliary cooling loop",
            "purpose": "balance power between life support and distress beacons until a tug intercepts",
            "environment": "dim cold freighter drifting quietly past distant shipping lanes",
            "resources": "two spare coolant canisters, hand torches, and one narrow-band radio",
            "overview_core": (
                "Far outside busy trade lanes, a tiny rock tore straight through the cargo ship Marrow's "
                "main engine housing and cracked its cooling loop. Three freighter crewmates must stretch "
                "dwindling power between heating, oxygen, and distress signals until a tug spots their drift."
            ),
            "primary_objective": (
                "Maintain breathable air and reliable beacon power aboard the Marrow until a rescue "
                "tug intercepts all three freighter crewmates."
            ),
            "secondary_objectives": [
                "Isolate damaged engine pipes to slow continuing coolant leaks.",
                "Seal off unused cargo decks to keep living quarters warmer.",
                "Keep a manual watch log tracking distant passing beacon pings.",
                "Secure loose food crates floating near the narrow galley hatch.",
            ],
            "challenges": {
                "simple": [
                    "Tight zero-G corners slowing movement around bulky cargo nets.",
                    "Weak dim backup lights inside the crew mess room.",
                ],
                "moderate": [
                    "Limited battery reserves forcing scheduled radio bursts instead of continuous calls.",
                    "Slow frost building up along unheated hallway walls.",
                ],
                "complex": [
                    "Critical oxygen drops whenever both coolant pumps and distress transmitters run together.",
                    "Expanding hull stress fractures leaking air steadily from the stern compartment.",
                    "No guaranteed rescue window unless the crew reroutes power cleanly before total blackout.",
                ],
            },
            "twists": {
                "simple": [
                    "A passing mail buoy boosts the Marrow's quiet ping directly into harbor control's main screen.",
                    "Inspecting the unused cargo pallet reveals neatly packed insulated flight jackets.",
                ],
                "moderate": [
                    "An automated fuel drone drifts close enough to tether—yet tapping its battery trips an alert unless handled gently.",
                    "Shutting down the cold cargo hold saves enough power to keep the radio humming an extra full day.",
                ],
                "complex": [
                    "Jettisoning the sealed freight container instantly lightens the ship for a passing tug, yet destroys valuable colony medicine aboard.",
                    "The coolant puncture turns out to sit right beside live wiring, forcing a risky dark-cabin weld with minutes of warm air left.",
                ],
            },
            "success_criteria": (
                "Keep all three freighter crewmates alive aboard the Marrow until the rescue tug "
                "completes docking and transfer."
            ),
        },
        {
            "id": "sur-glacier-storm",
            "titles": ["Night Under the Ice Wind", "Camp One Blackout"],
            "location": "Kestrel Glacier, Ice Camp One",
            "group": "five glaciologists",
            "incident": "heavy freezing winds toppled the wind turbine and buried the entrance hatch in packed snow",
            "purpose": "dig free, protect the thermal core, and signal base before supplies run dry",
            "environment": "howling polar plateau burying fabric tents under shifting ice drifts",
            "resources": "folding shovels, camp stoves, and two emergency flares",
            "overview_core": (
                "An overnight gale swept Kestrel Glacier, toppling Ice Camp One's wind turbine and "
                "packing heavy snow directly across the habitat hatch. Five glaciologists must clear "
                "their exit, protect dwindling stove fuel, and guide a ski-sled pickup through zero visibility."
            ),
            "primary_objective": (
                "Keep all five glaciologists warm, clear the buried exit hatch, and signal the pickup "
                "team safely to Ice Camp One."
            ),
            "secondary_objectives": [
                "Melt clean snow carefully for drinking water without wasting extra stove gas.",
                "Salvage usable wire from the toppled wind turbine base.",
                "Set bright reflective poles guiding the incoming pickup sled.",
                "Protect core ice samples inside the insulated inner trunk.",
            ],
            "challenges": {
                "simple": [
                    "Packed snow weighing down the outer zipper latch during morning clearing.",
                    "Cold gloves slowing delicate adjustments on the camp radio dial.",
                ],
                "moderate": [
                    "Limited stove canisters forcing tight limits on melted water and hot meals.",
                    "Whiteout flurries cutting visual marker range down to a few paces.",
                ],
                "complex": [
                    "Crushing snow weight buckling the tent's main aluminum support arch.",
                    "Sub-zero wind chill threatening frostbite during every minute spent clearing the roof.",
                    "Dying flare batteries right as the pickup sled nears the glacier ridge.",
                ],
            },
            "twists": {
                "simple": [
                    "The storm slows right before dawn, revealing crisp footprints from the approaching pickup crew.",
                    "An extra fuel canister rolls safely out of the sled bag tucked behind the tent wall.",
                ],
                "moderate": [
                    "A buried emergency supply cache sits just twenty meters north—reaching it buys two full extra days of warmth.",
                    "One glaciologist rig-wires the broken turbine blade directly into the camp lamp to keep beacons glowing.",
                ],
                "complex": [
                    "A shallow crevasse cracks open right beneath the clear escape path, forcing an improvised rope bridge in howling winds.",
                    "The pickup sled can haul either all five glaciologists immediately or return later for the fragile core samples that may be crushed overnight.",
                ],
            },
            "success_criteria": (
                "Extract all five glaciologists safely from Ice Camp One aboard the pickup sled "
                "without severe exposure injuries."
            ),
        },
        {
            "id": "sur-mercury-heat",
            "titles": ["Shadow Line on Helios", "Running Out of Shade"],
            "location": "Helios Day-Side, Solar Array Four",
            "group": "three array technicians",
            "incident": "a jammed sun-tracking vane exposed the shaded walkway to blistering rising sunlight",
            "purpose": "cross back into permanent shadow before suit coolers fail",
            "environment": "scorching bare rock ridge with a sharply creeping line of sunlight",
            "resources": "reflective emergency umbrellas, cooling gel packs, and wire cutters",
            "overview_core": (
                "On Helios's sunlit rim, a jammed tracking vane stranded three array technicians "
                "along Solar Array Four as blistering dawn sunlight creeps steadily toward their shelter. "
                "With suit coolers tiring, they must cross exposed steel walkways back into permanent shadow."
            ),
            "primary_objective": (
                "Navigate the three array technicians safely across Solar Array Four into the permanent "
                "shadow bunker before suit cooling gives out."
            ),
            "secondary_objectives": [
                "Release the jammed panel brake if time allows to protect downstream relays.",
                "Rotate spent cooling packs inside shaded truss pockets during quick stops.",
                "Broadcast clear thermal readings so repair ships stay away from hot spots.",
                "Carry the portable diagnostic kit across to the bunker desk.",
            ],
            "challenges": {
                "simple": [
                    "Bright blinding reflections requiring lowered sun visors along the path.",
                    "Long panel spans separating cozy shadowed rest alcoves.",
                ],
                "moderate": [
                    "Limited cooling gel forcing careful short sprints between shaded beams.",
                    "Heated railing clasps burning bare grip pads unless wrapped first.",
                ],
                "complex": [
                    "Rapidly advancing sunlight erasing shaded rest pockets minutes ahead of schedule.",
                    "Failing suit cooling pumps surging visor fog and body heat simultaneously.",
                    "Blistered panel bolts snapping loose across the final bridge to the shadow bunker.",
                ],
            },
            "twists": {
                "simple": [
                    "An intact motorized shade cart sits unlocked inside the middle alcove, rolling smoothly toward safety.",
                    "One tilted mirror naturally cools the final ladder run completely into deep blue shade.",
                ],
                "moderate": [
                    "Dropping heavy repair wrenches lets the technicians move twice as fast ahead of the crawling shadow edge.",
                    "Bypassing a tripped panel motor temporarily cools the bunker entrance—at the cost of darkening local comms.",
                ],
                "complex": [
                    "The shadow bunker's outer hatch warped under intense heat, forcing a frantic cooling spray before it budges open.",
                    "One technician's cooling pack ruptures completely, demanding the others share shrinking reserves through the scorching final stretch.",
                ],
            },
            "success_criteria": (
                "Bring all three array technicians safely inside the shaded bunker before suit coolers "
                "expire or heat injuries occur."
            ),
        },
        {
            "id": "sur-rockslide-ridge",
            "titles": ["Buried Under Red Stone", "The High-Ridge Beacon"],
            "location": "Red Basin, Survey Station Two",
            "group": "four geologists",
            "incident": "a canyon rockslide crushed the water tank and blocked the main rover garage",
            "purpose": "improvise shelter and climb to power the high-ridge transmitter for pickup",
            "environment": "dusty red canyon shaking with lingering tremors and steep rocky walls",
            "resources": "climbing ropes, reserve water jugs, and a portable antenna pack",
            "overview_core": (
                "A roaring canyon rockslide slammed into Red Basin's Survey Station Two, crushing the "
                "outer water tank and burying the rover bay under tons of red stone. Four geologists "
                "must ration remaining jugs, climb the loose canyon wall, and activate the ridge beacon."
            ),
            "primary_objective": (
                "Guide the four geologists past the damaged station up to the high-ridge transmitter "
                "and activate rescue pickup before water runs out."
            ),
            "secondary_objectives": [
                "Recover undamaged emergency jugs pinned near the side storage door.",
                "Secure rope anchors across loose canyon scree for steady footing.",
                "Leave a chalk arrow trail pointing future recovery crews to buried gear.",
                "Check the portable antenna pack for dust clogs before climbing.",
            ],
            "challenges": {
                "simple": [
                    "Loose gravel along the base trail demanding careful step placement.",
                    "Extra weight from carrying the portable antenna pack uphill.",
                ],
                "moderate": [
                    "Tight remaining water reserves across a steep afternoon climb.",
                    "Mild aftershocks shaking loose pebbles down the narrow switchback.",
                ],
                "complex": [
                    "Severe aftershocks collapsing sections of the only narrow ledge to the ridge.",
                    "Critical dehydration coupled with rising red dust clogging respirators.",
                    "Broken transmitter wiring at the summit requiring improvised repairs as dusk freezes the canyon.",
                ],
            },
            "twists": {
                "simple": [
                    "A sheltered sandstone nook halfway up hides a cool trickle of fresh condensation droplets.",
                    "Once cleared of loose pebbles, the summit beacon connects immediately to passing rescue orbit.",
                ],
                "moderate": [
                    "Part of the crushed water tank still holds clean jugs sealed inside an intact inner frame.",
                    "A steep rock shortcut cuts climb time in half, though it requires rigging every anchor rope cleanly.",
                ],
                "complex": [
                    "The rockslide severed the ridge antenna's power cable, forcing the team to sacrifice their last heater battery to send a pickup ping.",
                    "One ledge gives way under the lead climber, forcing an urgent rope rescue with no spare water left below.",
                ],
            },
            "success_criteria": (
                "Activate the high-ridge beacon and safely evacuate all four geologists from "
                "Red Basin before water reserves are exhausted."
            ),
        },
    ],
    "combat-defense": [
        {
            "id": "com-bastion-gate",
            "titles": ["Hold Bastion Gate", "Line Across the Jump Lane"],
            "location": "Bastion Gate, Civilian Jump Corridor",
            "group": "two patrol wings defending six evacuation shuttles",
            "incident": "coordinated raider gunships approached while civilian shuttles were spooling up to jump",
            "purpose": "hold the outer perimeter until every civilian shuttle escapes safely",
            "environment": "busy orbital gate surrounded by bright jump rings and defensive buoys",
            "resources": "point-defense turrets, shield capacitors, and interceptor drones",
            "overview_core": (
                "Six packed civilian shuttles are spooling up jump drives at Bastion Gate when "
                "raider gunships drop out of hiding along the outer corridor. Two patrol wings must "
                "hold the defensive perimeter and keep the jump rings intact until the final shuttle clears."
            ),
            "primary_objective": (
                "Protect Bastion Gate's jump corridor and keep all six civilian evacuation shuttles "
                "safe until they complete their departure burns."
            ),
            "secondary_objectives": [
                "Keep stray fire away from the glowing civilian jump ring emitters.",
                "Tag retreating raider command skiffs for fleet intelligence tracking.",
                "Preserve reserve interceptor drones for the final wave.",
                "Guide any lagging shuttle directly into the covered shield arc.",
            ],
            "challenges": {
                "simple": [
                    "Stray decoy pods testing turret response timing along the outer lane.",
                    "Bright jump-ring flashes requiring steady manual tracking.",
                ],
                "moderate": [
                    "Fast raider skiffs darting between shield gaps to harass trailing shuttles.",
                    "Limited shield capacitor charge requiring alternating left and right reinforcement.",
                ],
                "complex": [
                    "Simultaneous strikes hammering both jump ring emitters and fuel buoys.",
                    "Heavy radar jamming blinding automated point-defense locks mid-battle.",
                    "Critical hull fatigue across both patrol wings before the final shuttle jumps.",
                ],
            },
            "twists": {
                "simple": [
                    "The lead incoming craft turns out to be a drifting training drone cleared cleanly with a single pulse.",
                    "Harbor control unlocks an extra automated turret ring right as the final shuttle accelerates.",
                ],
                "moderate": [
                    "The raiders launch a loud fake push on the north ring to lure defenders away from the last slow medical shuttle.",
                    "A minor emitter fault forces one patrol wing to escort manually while the other covers the jump lane.",
                ],
                "complex": [
                    "Enemy scouts spoof friendly shuttle transponders, slipping inside the inner shield ring seconds before departure.",
                    "The final shuttle suffers a jump-drive stall, forcing the battered patrol wings to shield it openly under concentrated fire.",
                ],
            },
            "success_criteria": (
                "Confirm all six civilian evacuation shuttles jump safely clear of Bastion Gate "
                "with the corridor emitters still functional."
            ),
        },
        {
            "id": "com-saffron-depot",
            "titles": ["Fire Over Saffron Depot", "Guard the Fuel Core"],
            "location": "Saffron Depot, High Orbital Refinery",
            "group": "the depot defense crew and four turret operators",
            "incident": "pirate skiffs targeted the winter fuel tankers docked along the lower ring",
            "purpose": "drive off the attackers without rupturing volatile fuel lines",
            "environment": "industrial orbital refinery packed with pressurized fuel spheres",
            "resources": "outer shield projectors, precision stun beams, and fire-suppression drones",
            "overview_core": (
                "Saffron Depot stores the entire frontier's winter heating fuel—and pirate skiffs "
                "just cut into low orbit aiming straight for its docked tankers. The depot defense crew "
                "and four turret operators must disable attackers cleanly without puncturing live fuel lines."
            ),
            "primary_objective": (
                "Repel the pirate skiffs attacking Saffron Depot and protect all docked winter fuel "
                "tankers from critical rupture."
            ),
            "secondary_objectives": [
                "Shut down exposed transfer valves near the outer skirmish line.",
                "Deploy fire-suppression drones beside scorched radiator fins.",
                "Record pirate radio callsigns for sector security warrants.",
                "Escort unarmed refinery tugboats safely into the inner core.",
            ],
            "challenges": {
                "simple": [
                    "Tight no-fire cones around fragile fuel piping demanding careful aiming.",
                    "Slow turret rotation angles along the far dock spine.",
                ],
                "moderate": [
                    "Quick skiffs weaving close to fuel spheres to discourage heavy cannon fire.",
                    "Limited capacitor energy forcing smart pauses between bursts.",
                ],
                "complex": [
                    "Flanking breaching pods attaching straight onto pressurized fuel hulls.",
                    "Secondary spark fires racing along damaged transfer pipes during the assault.",
                    "Overheating shield projectors threatening total collapse under sustained raids.",
                ],
            },
            "twists": {
                "simple": [
                    "A simple harbor lockdown alarm scares off the trailing pirate scout before it even closes range.",
                    "Refinery automated vents puff cool mist cleanly across scorched outer plating.",
                ],
                "moderate": [
                    "One pirate skiff disables its own weapon and radios a tip exposing where the next wave hides.",
                    "A blown transformer forces operators to power either outer tanker shields or precision turret sensors.",
                ],
                "complex": [
                    "The pirates rigged one drifting tugboat as a kinetic decoy aimed straight at the central fuel core.",
                    "Saving the biggest tanker requires venting the smaller reserve sphere to snuff an uncontrolled thermal flare.",
                ],
            },
            "success_criteria": (
                "Drive all pirate skiffs clear of Saffron Depot and preserve the winter fuel supply "
                "without catastrophic tanker loss."
            ),
        },
        {
            "id": "com-iron-convoy",
            "titles": ["Ambush at Iron Pass", "Shielding the Medical Convoy"],
            "location": "Iron Corridor, Asteroid Bottleneck",
            "group": "two escort pilots guarding three medical freighters",
            "incident": "hostile interceptors set an ambush inside the narrow asteroid gap",
            "purpose": "keep the slow medical freighters intact and deliver them past the ambush",
            "environment": "cramped spinning asteroid pass with tight rock lanes",
            "resources": "flank chaff pods, tight-formation shields, and forward radar flares",
            "overview_core": (
                "Three slow medical freighters carrying surgical gear must cross Iron Corridor, "
                "a narrow asteroid pass notorious for hit-and-run ambushes. Two escort pilots have "
                "to spot lurking interceptors early, hold formation, and shepherd the convoy into open orbit."
            ),
            "primary_objective": (
                "Escort all three medical freighters safely through the Iron Corridor ambush zone "
                "and reach open patrol orbit."
            ),
            "secondary_objectives": [
                "Launch radar flares ahead to expose interceptors hiding behind rock shadows.",
                "Clear small drifting pebbles threatening freighter engine scoops.",
                "Keep the convoy's wireless link encrypted throughout the pass.",
                "Assist any freighter lagging behind with shield overlap.",
            ],
            "challenges": {
                "simple": [
                    "Narrow steering corridors requiring calm matching speed beside bulky freighters.",
                    "Minor drifting rubble bouncing harmlessly across forward shields.",
                ],
                "moderate": [
                    "Surprise flanking runs emerging suddenly from hollowed rock pockets.",
                    "Limited chaff pods requiring careful timing against missile locks.",
                ],
                "complex": [
                    "Coordinated crossfire pinning the slow lead freighter between giant spinning rocks.",
                    "Engine failure dropping the trailing medical ship completely out of formation.",
                    "Dwindling escort armor leaving almost zero spare protection for the final exit turn.",
                ],
            },
            "twists": {
                "simple": [
                    "A friendly scout buoy ahead beams clean corridor arrows showing a calm shortcut lane.",
                    "The lurking ships turn out to be harmless salvagers who politely yield the pass once hailed.",
                ],
                "moderate": [
                    "A stray civilian courier stumbles directly into the firing lane, needing urgent shield cover too.",
                    "Sensor chaff released by the ambushers momentarily masks which freighter holds the most urgent cargo.",
                ],
                "complex": [
                    "The lead freighter blows a steering thruster inside the tightest bend, forcing both escorts to form a living wall until it restarts.",
                    "Hostile commanders cut off the far exit, demanding an instant choice between pushing through heavy fire or holding cover behind unstable boulders.",
                ],
            },
            "success_criteria": (
                "Deliver all three medical freighters out of Iron Corridor intact with vital supplies "
                "and crew safe."
            ),
        },
        {
            "id": "com-relay-watch",
            "titles": ["Hold Relay Four", "Last Signal on the Rim"],
            "location": "Perimeter Arc 11, Early-Warning Relay Four",
            "group": "six relay garrison crew",
            "incident": "jammer craft moved in to blind the sector's early-warning dish before fleet arrival",
            "purpose": "keep the dish powered and broadcasting until fleet backup crosses range",
            "environment": "isolated steel outpost perched along the outer frontier rim",
            "resources": "short-range cannons, repair drones, and reserve signal boosters",
            "overview_core": (
                "Early-Warning Relay Four guards the entire sector's blind spot—and unknown jammer "
                "craft just slid in to blind its dish ahead of a wider raid. Six garrison crew members "
                "must repel probing strikes and keep warnings streaming until fleet backup arrives."
            ),
            "primary_objective": (
                "Defend Early-Warning Relay Four and keep its main warning dish broadcasting "
                "until fleet reinforcements take over."
            ),
            "secondary_objectives": [
                "Deploy repair drones onto scorched dish hinges between attack waves.",
                "Triangulate the jammer craft's hidden command ship behind the ridge.",
                "Reroute signal traffic onto backup shortwave towers if the main link dips.",
                "Preserve reserve cannon ammo for heavier closing waves.",
            ],
            "challenges": {
                "simple": [
                    "Sparse probing drones testing outer sensor range in slow arcs.",
                    "Mild static fuzz across peripheral warning monitors.",
                ],
                "moderate": [
                    "Repeated harassment bursts targeting fragile dish power cables.",
                    "Limited booster power juggling clean broadcasts against defensive shields.",
                ],
                "complex": [
                    "Heavy siege fire knocking out automated turrets while reinforcements lag behind.",
                    "EMP pulses forcing full manual radar resets mid-attack.",
                    "Critical hull leaks threatening to force evacuation before the warning finishes sending.",
                ],
            },
            "twists": {
                "simple": [
                    "Fleet backup enters communications range early, instantly scaring off the probing scouts.",
                    "An auxiliary relay dish pops smoothly out of maintenance mode to double signal clarity.",
                ],
                "moderate": [
                    "A power fault forces the garrison to drop living-quarter lights temporarily to hold full radar reach.",
                    "One disabled enemy drone holds clean route charts revealing their next target down the rim.",
                ],
                "complex": [
                    "Enemy ships cut the backup beacon completely—forcing one crew member outside onto the live hull to weld a fresh transmitter.",
                    "Reinforcements arrive badly low on fuel, demanding Relay Four draw continued fire while they recharge.",
                ],
            },
            "success_criteria": (
                "Keep Early-Warning Relay Four online and intact until fleet reinforcements "
                "secure the perimeter."
            ),
        },
        {
            "id": "com-dome-defense",
            "titles": ["Perimeter Over Frontier Dome", "Night of Falling Decoys"],
            "location": "Frontier Dome Two, Colony Plateau",
            "group": "the colony's militia flight unit",
            "incident": "unknown attackers fired falling kinetic decoys directly toward the glass dome roof",
            "purpose": "intercept incoming threats mid-air before they shatter the colony habitat",
            "environment": "thin dusk sky directly above a fragile illuminated farming dome",
            "resources": "interceptor flak pods, roof reinforcement shutters, and spotter beacons",
            "overview_core": (
                "As twilight settles over Frontier Dome Two, hostile launchers begin arcing heavy "
                "kinetic decoys straight toward the glass colony roof. The local militia flight unit "
                "must climb fast, spot real projectiles among dummy glints, and protect the residents below."
            ),
            "primary_objective": (
                "Intercept every dangerous projectile headed for Frontier Dome Two before the "
                "glass roof suffers a breach."
            ),
            "secondary_objectives": [
                "Trigger armored reinforcement shutters above the packed medical hall.",
                "Separate harmless foil decoys from real heavy metal rounds on radar.",
                "Track the distant launch origin for follow-up security patrols.",
                "Keep debris fallout clear of the colony's solar garden.",
            ],
            "challenges": {
                "simple": [
                    "Scattered bright glints requiring careful visual checks against dusk clouds.",
                    "Slow shutter cycling across older north roof panels.",
                ],
                "moderate": [
                    "Tight flight fuel demanding clean intercept angles rather than wasteful chasing.",
                    "Mixing of real shells and light decoys taxing operator focus.",
                ],
                "complex": [
                    "Steep multi-angle barrages hitting faster than shutter panels can reposition.",
                    "Dense smoke and chaff hiding live rounds until seconds above the dome.",
                    "Damaged militia thrusters risking collision near crowded upper tower lights.",
                ],
            },
            "twists": {
                "simple": [
                    "A high-altitude weather balloon catches two stray glints effortlessly, clearing the sky early.",
                    "The dome's outer glass shutters lock smoothly ahead of schedule, giving residents total calm.",
                ],
                "moderate": [
                    "One harmless-looking decoy actually packs a tiny EMP flare aimed at wiping local radar towers.",
                    "Civilian gliders launch accidentally from the ridge below, forcing careful cease-fire lanes.",
                ],
                "complex": [
                    "The final volley masks a small armored lander slipping behind the dome to cut colony power directly.",
                    "Saving the crowded residential sector leaves the outer solar garden exposed, risking winter power loss.",
                ],
            },
            "success_criteria": (
                "Prevent any fatal breach of Frontier Dome Two and confirm skies are clear for "
                "residents below."
            ),
        },
        {
            "id": "com-drydock-siege",
            "titles": ["No Breach at Drydock Six", "Steel Against the Swarm"],
            "location": "Valkyrie Drydock Six, Orbital Frame",
            "group": "the shipyard security squad and tug crews",
            "incident": "rogue boarding drones swarmed the unfinished cruiser frame to steal its jump core",
            "purpose": "clear the drones and protect the docked shipyard workers until locks seal",
            "environment": "vast exposed steel scaffolding teeming with sparks and welded beams",
            "resources": "magnetic pulse carbines, welding barriers, and tug spotlights",
            "overview_core": (
                "A swarm of rogue boarding drones breached Valkyrie Drydock Six, heading straight "
                "for an unfinished cruiser's core while shipyard workers scramble for sealed pods. "
                "Security squads and tug crews must hold the scaffolding choke points and disable every intruder."
            ),
            "primary_objective": (
                "Stop the rogue boarding drones inside Valkyrie Drydock Six and prevent them from "
                "breaching the unfinished cruiser's jump core."
            ),
            "secondary_objectives": [
                "Escort trapped welders along the illuminated catwalk into safe lock bays.",
                "Sweep tug spotlights across shadowed girder clusters to spot clinging drones.",
                "Weld temporary plates over open breach vents along Bay Two.",
                "Recover one intact drone chip to trace who sent the swarm.",
            ],
            "challenges": {
                "simple": [
                    "Tall exposed girders demanding calm aiming near hanging tool cables.",
                    "Bright welding sparks briefly distracting target tracking.",
                ],
                "moderate": [
                    "Agile drones slipping through overhead vents behind the security barrier.",
                    "Limited pulse carbine batteries requiring clean shots and squad rotations.",
                ],
                "complex": [
                    "Coordinated cutting drones slicing hull supports beneath both workers and defenders.",
                    "Critical pressure drops across adjacent work bays during heavy breaches.",
                    "A second stealth wave closing straight onto the cruiser core while squad ammo runs dry.",
                ],
            },
            "twists": {
                "simple": [
                    "Flipping the yard's loud crane horn momentarily freezes older drones long enough to tag them easily.",
                    "Tugboat crews rig a wide cargo net that cleanly scoops up the trailing cluster.",
                ],
                "moderate": [
                    "The shipyard's own repair drones become confused by rogue pings and must be reset manually before continuing.",
                    "One breach vent reveals a hidden stowaway crate holding the intruder's remote control relay.",
                ],
                "complex": [
                    "The swarm wasn't aiming to steal the core—it was planting an overload fuse threatening to detonate the entire drydock frame.",
                    "Sealing the cruiser core permanently traps one security squad behind heavy blast doors until backup cuts them loose.",
                ],
            },
            "success_criteria": (
                "Neutralize the boarding swarm, protect all drydock workers, and keep the cruiser's "
                "jump core intact inside Valkyrie Drydock Six."
            ),
        },
    ],
    "recovery": [
        {
            "id": "rec-prewar-vault",
            "titles": ["The Vault on Drift Six", "Charts Behind Steel"],
            "location": "Sable Graveyard, Pre-War Cruiser Drift Six",
            "group": "a recovery crew of four specialists",
            "incident": "shifting debris finally exposed the intact vault of a lost pre-war survey cruiser",
            "purpose": "open the vault and extract rare star-charts before rivals arrive",
            "environment": "silent hulking wreck ringed by drifting hull sheets and cut cables",
            "resources": "thermal cutters, magnetic clamps, and portable work lights",
            "overview_core": (
                "For decades, thick debris kept the pre-war cruiser Drift Six hidden inside the "
                "Sable Graveyard—until today's shift exposed its sealed vault door. Four recovery "
                "specialists must cut inside and secure its rare star-charts before rival collectors claim the wreck."
            ),
            "primary_objective": (
                "Enter the exposed vault of Drift Six and extract the intact pre-war star-chart "
                "archive safely back to your recovery ship."
            ),
            "secondary_objectives": [
                "Photograph any preserved navigation plaques outside the vault frame.",
                "Secure loose drifting cables threatening your return exit hatch.",
                "Log intact engine serial plates for historical archive records.",
                "Tag the outer hull with an official salvage claim beacon.",
            ],
            "challenges": {
                "simple": [
                    "Slow rotational sway demanding careful footing beside the vault hatch.",
                    "Stiff rusty latches requiring patient steady turns.",
                ],
                "moderate": [
                    "Aging hull plates shifting unexpectedly along the narrow access corridor.",
                    "Rival claim ships sweeping radar along the outer edge of the graveyard.",
                ],
                "complex": [
                    "Legacy cutting traps and live mines guarding the sealed inner vault bulkhead.",
                    "Collapsing floor girders pinning heavy extraction rigs mid-cut.",
                    "A tightening arrival window as armed rival scavengers close toward the breach.",
                ],
            },
            "twists": {
                "simple": [
                    "The original navigator left an unlocked brass handle tucked behind the frame, sparing heavy cutting completely.",
                    "Inside sits a bonus brass telescope perfectly preserved in dry foam.",
                ],
                "moderate": [
                    "Half the vault shelves carry swapped labels meant to trick scavengers—the real charts hide behind a plain pantry crate.",
                    "A rival team arrives early and offers peaceful shared escort if you help free their jammed shuttle arm.",
                ],
                "complex": [
                    "Unlocking the star-chart canister trips an emergency bulkhead seal locking your shortest path back out.",
                    "The charts reveal a living lost colony erased deliberately from fleet maps—making recovery politically explosive.",
                ],
            },
            "success_criteria": (
                "Extract the intact Drift Six star-chart archive and return all four recovery "
                "specialists safely aboard your vessel."
            ),
        },
        {
            "id": "rec-seed-canisters",
            "titles": ["Seeds of the Hollow Ring", "Vault Before Burn-Up"],
            "location": "Hollow Ring, Abandoned Bio-Drydock",
            "group": "three salvage technicians",
            "incident": "the aging drydock slipped toward atmosphere with three rare cryo-seed canisters still bolted inside",
            "purpose": "detach and extract all three canisters before orbital reentry destroys them",
            "environment": "slowly tumbling greenhouse ring glowing red along its lower edge",
            "resources": "insulated cargo bags, bolt wrenches, and winch tethers",
            "overview_core": (
                "The abandoned bio-drydock at Hollow Ring finally dipped into decaying orbit, heading "
                "toward atmospheric burn-up with three rare cryo-seed canisters still locked inside. "
                "Three salvage technicians must board quickly, detach the canisters, and clear out alive."
            ),
            "primary_objective": (
                "Detach all three cryo-seed canisters from the Hollow Ring drydock and haul them "
                "safely aboard your salvage shuttle before reentry."
            ),
            "secondary_objectives": [
                "Verify each canister's internal cooling dial stays green during transport.",
                "Recover any intact growth logs clipped beside the greenhouse rack.",
                "Check whether emergency reserve batteries still hold usable charge.",
                "Keep tether lines clear of sharp shattered glass frames.",
            ],
            "challenges": {
                "simple": [
                    "Gentle tumble motion demanding patient zero-G balancing near the rack.",
                    "Frost buildup coating bolt heads inside the quiet vault.",
                ],
                "moderate": [
                    "Taut frayed cables threatening to snap if canisters swing too sharply.",
                    "Tight battery limits keeping canister chillers running during transit.",
                ],
                "complex": [
                    "Rising hull heat and shaking bulkheads as upper atmosphere begins brushing the ring.",
                    "Jammed rack bolts snapping tools while minutes tick toward total burn-up.",
                    "Cracked tether anchors forcing difficult choices between saving all three canisters or ensuring safe crew launch.",
                ],
            },
            "twists": {
                "simple": [
                    "A manual quick-release bar pops all three canisters free simultaneously with zero cutting.",
                    "The original caretaker taped neat packing notes onto the lid showing exact shuttle balance spots.",
                ],
                "moderate": [
                    "One canister sits detached inside an intact side pod, adding an extra hallway trip to retrieve it.",
                    "A flickering backup cooling pump momentarily draws power straight from your shuttle battery.",
                ],
                "complex": [
                    "The manifest hid a fourth unlabelled pod emitting faint warmth—leaving seconds to decide which heavy container rides home.",
                    "Heat expansion warps the outer bay door halfway shut right as the third canister clears the rack.",
                ],
            },
            "success_criteria": (
                "Escape Hollow Ring prior to reentry with all three cryo-seed canisters cooled "
                "and all three salvage technicians safe."
            ),
        },
        {
            "id": "rec-blackbox-ice",
            "titles": ["Black Box in the Ice", "Freighter on the Ridge"],
            "location": "Foundry Belt, Ice-Locked Freighter Kestrel",
            "group": "four cold-weather salvage divers",
            "incident": "the Kestrel's flight-data ledger remains pinned beneath fractured hull girders wedged in ice",
            "purpose": "lift the wreckage safely and recover the ledger without triggering an ice shift",
            "environment": "frozen asteroid hollow clamping an overturned cargo hull",
            "resources": "hydraulic jacks, ice augers, and low-vibration cutters",
            "overview_core": (
                "Wedged tight inside an icy hollow in the Foundry Belt sits the overturned freighter "
                "Kestrel, its flight-data ledger pinned under heavy collapsed girders. Four salvage "
                "divers must lift the beams delicately and extract the ledger before surrounding ice fractures."
            ),
            "primary_objective": (
                "Free the Kestrel's intact flight-data ledger from beneath the collapsed girders "
                "and bring it safely back to the salvage tender."
            ),
            "secondary_objectives": [
                "Brace loose overhead ice blocks with temporary wedge struts.",
                "Photograph fracture marks along the Kestrel's buckled bow.",
                "Clear frozen dust off the ship's identification plate for legal records.",
                "Leave a reflective beacon pin marking the stabilized hollow.",
            ],
            "challenges": {
                "simple": [
                    "Brittle frost flakes clouding short headlamp beams during jacking.",
                    "Cold smooth metal requiring steady two-handed grips.",
                ],
                "moderate": [
                    "Limited hydraulic power requiring smart leverage on the heaviest girder.",
                    "Sharp shifting groans warning of loosening ice seams above.",
                ],
                "complex": [
                    "Sudden cracking fissures threatening to crush the hull hollow completely.",
                    "Snapped cable winches pinning one diver's boot near live stress beams.",
                    "Falling ice dust blocking return lines back out to the salvage tender.",
                ],
            },
            "twists": {
                "simple": [
                    "Clearing the frost shows the ledger rests cleanly inside a padded side pouch just inches from reach.",
                    "The hull shifted gently overnight, relieving half the pressure off the main beam.",
                ],
                "moderate": [
                    "Beneath the ledger sits an undamaged spare transponder belonging to a ship reported missing years ago.",
                    "Warm cutter vibration melts a hidden pocket of trapped air that pushes loose girders sharply sideways.",
                ],
                "complex": [
                    "Freeing the ledger releases the counterweight keeping the Kestrel stable, triggering a rapid collapse toward the exit tunnel.",
                    "Inside the ledger lies clear evidence explaining someone intentionally sabotaged the Kestrel's steering thrusters.",
                ],
            },
            "success_criteria": (
                "Recover the intact Kestrel flight-data ledger and evacuate all four salvage divers "
                "safely before the icy hollow collapses."
            ),
        },
        {
            "id": "rec-prototype-coil",
            "titles": ["The Unlatched Coil", "Ghost Rig Salvage"],
            "location": "Cassiopeia Drydock, Abandoned Test Rig",
            "group": "two propulsion engineers and a pilot",
            "incident": "a priceless prototype jump coil remains bolted onto an unpowered test rig",
            "purpose": "disconnect the coil safely without overloading its residual energy charge",
            "environment": "empty skeletal testing cradle echoing with faint static hums",
            "resources": "insulated grounding rods, diagnostic meters, and cargo cradle straps",
            "overview_core": (
                "Left behind at Cassiopeia Drydock, an abandoned test rig still holds an intact "
                "prototype jump coil worth months of research. Two propulsion engineers and a pilot "
                "must ground its lingering charge, unbolt the assembly, and tow it cleanly back to lab."
            ),
            "primary_objective": (
                "Safely discharge, unbolt, and recover the prototype jump coil from the Cassiopeia "
                "test rig without damaging its core."
            ),
            "secondary_objectives": [
                "Verify grounding rods show zero stray charge before loosening final clamps.",
                "Retrieve test-run notes stored in the nearby control booth.",
                "Check surrounding rig mounts for reusable copper brackets.",
                "Keep the coil firmly centered inside the padded cargo straps.",
            ],
            "challenges": {
                "simple": [
                    "Careful bolt ordering along the heavy mounting ring.",
                    "Mild static tingles requiring insulated gloves throughout.",
                ],
                "moderate": [
                    "Uneven residual charge flaring whenever grounding leads slip slightly.",
                    "Narrow cradle clearance demanding patient pilot hovering.",
                ],
                "complex": [
                    "A runaway capacitor surge threatening to vaporize the coil and nearby rig deck.",
                    "Automated fire-control drones treating cutting tools as hostile sabotage.",
                    "A tight towing mass limit leaving almost zero margin during sudden static jolts.",
                ],
            },
            "twists": {
                "simple": [
                    "The rig's original safety switch sits fully functional inside the control booth, draining charge in seconds.",
                    "Removing the coil uncovers a neat spare seal kit clipped right underneath.",
                ],
                "moderate": [
                    "Unbolting the coil briefly wakes the rig's dormant test lights, casting dramatic glare across the pilot's windshield.",
                    "One diagnostic log shows an unexpected flaw you must patch gently before shipping the coil home.",
                ],
                "complex": [
                    "Disconnecting the final lead arms a forgotten security purge timer aimed straight at the test rig.",
                    "The prototype carries live experimental readings proving the original rig was shut down abruptly to hide dangerous instability.",
                ],
            },
            "success_criteria": (
                "Return the safely discharged, undamaged prototype jump coil and all three crew "
                "members cleanly to the engineering lab."
            ),
        },
        {
            "id": "rec-missing-camera",
            "titles": ["The Lost Horizon Lens", "Payload in the Trench"],
            "location": "Slag Trench, Orbit Marker Eight",
            "group": "two orbital riggers",
            "incident": "a valuable deep-sky telescope module broke loose during maintenance and drifted into the trench",
            "purpose": "locate and carefully snare the module before stray slag chips its mirrors",
            "environment": "dim rocky trench lined with gleaming metallic fragments",
            "resources": "soft capture net, laser pointers, and padded transport box",
            "overview_core": (
                "During routine upgrades near Orbit Marker Eight, a prized deep-sky telescope module "
                "slipped its latch and drifted silently into the Slag Trench. Two orbital riggers "
                "must track its faint glint, cradle its mirrors safely, and haul it back unharmed."
            ),
            "primary_objective": (
                "Locate the drifting telescope module inside the Slag Trench and recover it intact "
                "without scratching its delicate optical mirrors."
            ),
            "secondary_objectives": [
                "Inspect the broken latch pin to see why it released unexpectedly.",
                "Sweep small sharp metal shavings away from the capture net entry.",
                "Tag nearby dense debris clusters for future maintenance warnings.",
                "Check whether the module's onboard lens cover remained locked shut.",
            ],
            "challenges": {
                "simple": [
                    "Low contrast against dark trench rock requiring careful spotlight sweeps.",
                    "Gentle maneuvering around soft tether loops.",
                ],
                "moderate": [
                    "Glinting metallic flakes mimicking the telescope's reflective body on radar.",
                    "Limited capture-net attempts before net tension rings require resetting.",
                ],
                "complex": [
                    "High-speed slag bursts sweeping unpredictably across the narrow recovery slot.",
                    "Failing lens-cover motors threatening permanent mirror damage during sudden jolts.",
                    "Shrinking fuel margins forcing one precise slow capture pass.",
                ],
            },
            "twists": {
                "simple": [
                    "The telescope's protective dust cap worked flawlessly, leaving every mirror spotless.",
                    "Automatic shutter snaps caught an unexpected close-up view of a passing comet while drifting.",
                ],
                "moderate": [
                    "The module snagged gently inside an old discarded netting frame, keeping it safe—yet tricky to cut loose.",
                    "One battery bank stayed live, allowing the riggers to blink its tiny guide LED once close.",
                ],
                "complex": [
                    "The camera's memory chip captured accidental footage of an unregistered covert vessel staging right outside the trench.",
                    "A heavy scrap slab swings directly across the retrieval path, forcing an instant choice between risking the mirror or ditching the spare transport crate.",
                ],
            },
            "success_criteria": (
                "Return the undamaged telescope module safely to Orbit Marker Eight with its mirrors "
                "and collected data intact."
            ),
        },
        {
            "id": "rec-market-archive",
            "titles": ["Ledger of Drift Market", "Recovered Manifesto"],
            "location": "Drift Market Zero, Lower Storage Ring",
            "group": "an archival courier and two escorts",
            "incident": "a locked historical manifest crate went missing right before station decommissioning",
            "purpose": "locate the archive crate among crowded storage bays and secure it before scrapping",
            "environment": "dim maze of humming market stalls, empty lockers, and conveyor belts",
            "resources": "barcode scanners, lock bypass keys, and padded hand cart",
            "overview_core": (
                "Days before Drift Market Zero closes forever for scrapping, historians realize a "
                "vital founding manifest crate vanished from the lower storage ring. An archival "
                "courier and two escorts must search the quiet stalls and recover the crate before compactors roll."
            ),
            "primary_objective": (
                "Locate the missing founding manifest crate in Drift Market Zero's lower ring "
                "and transport it safely off the station before decommissioning."
            ),
            "secondary_objectives": [
                "Scan adjacent crates for any overlooked colony photographs.",
                "Verify lock seals on empty lockers to rule out misfiling.",
                "Collect the final harbor master signature certifying safe transfer.",
                "Avoid triggering dormant stall alarm chimes while searching.",
            ],
            "challenges": {
                "simple": [
                    "Rows of dusty unmarked boxes requiring tidy systematic scanning.",
                    "Creaking narrow walkways along quiet market alcoves.",
                ],
                "moderate": [
                    "Shutting down power zones darkening half the storage maze.",
                    "Tight countdown before scheduled scrapping teams seal the lower ring.",
                ],
                "complex": [
                    "Automated compaction arms cycling on early inside adjoining cargo chutes.",
                    "Opportunistic thieves attempting to slip the crate out via unlogged maintenance shafts.",
                    "Locked blast doors sealing off direct routes back to the departure dock.",
                ],
            },
            "twists": {
                "simple": [
                    "A retired stallkeeper simply moved the crate beside the warm tea desk to keep it away from damp walls.",
                    "The original keys hang neatly inside the station notice board right beside the exit.",
                ],
                "moderate": [
                    "The crate was mislabeled as spare kitchenware, hiding it directly under the main inspection table.",
                    "Inside lies a bonus folded map detailing unclaimed freshwater wells on a nearby moon.",
                ],
                "complex": [
                    "Someone intentionally stole the manifest because it proves an old dock corporation illegally seized land from early settlers.",
                    "The scrapping crew locks the outer elevator early, forcing a tense rooftop haul carrying the heavy archive crate.",
                ],
            },
            "success_criteria": (
                "Deliver the intact founding manifest crate off Drift Market Zero safely before "
                "decommissioning compactors seal the ring."
            ),
        },
    ],
    "diplomacy-first-contact": [
        {
            "id": "dip-opal-water",
            "titles": ["Water Rights on Opal Nine", "The Quiet Truce"],
            "location": "Opal Anchorage, Neutral Arbitration Dock",
            "group": "delegates from two rival mining guilds",
            "incident": "both guilds laid claim to the same drifting ice vein, halting shipments and sparking threats",
            "purpose": "mediate a fair water-sharing pact before armed escorts lock the trade lane",
            "environment": "bright circular glass lounge overlooking contested orbital mining rigs",
            "resources": "verified ice-vein survey charts, neutral seating protocol, and comms buffers",
            "overview_core": (
                "Tensions boil over at Opal Anchorage after two rival mining guilds claim ownership "
                "of the same rich ice vein. With armed tugs shadowing each other outside, your crew "
                "must guide both guild delegates toward a fair water-sharing agreement before trade stalls completely."
            ),
            "primary_objective": (
                "Mediate negotiations between the two rival mining guilds at Opal Anchorage and "
                "secure a signed water-sharing agreement."
            ),
            "secondary_objectives": [
                "Present verified ice-vein output numbers equally to both delegations.",
                "Ensure escort crews keep all weapons powered down inside the buffer zone.",
                "Draft clear weekly docking schedules preventing accidental overlap.",
                "Set up a direct hotline between both harbor managers for quick dispute checks.",
            ],
            "challenges": {
                "simple": [
                    "Tight meeting slots requiring neat pacing and clear summaries.",
                    "Minor formalities keeping seating order fair for both sides.",
                ],
                "moderate": [
                    "Old unresolved border rumors feeding suspicion during early talks.",
                    "Clashing delivery quotas demanding creative shared timing.",
                ],
                "complex": [
                    "Armed guild escorts locking targets right outside the arbitration windows.",
                    "A covert hardliner leaking edited quotes to provoke an instant walkout.",
                    "A shrinking truce deadline before fleet patrols impose costly sanctions.",
                ],
            },
            "twists": {
                "simple": [
                    "Both guild captains discover they trained under the same harbor instructor and warm up quickly over tea.",
                    "Survey numbers prove the ice vein holds plenty of clean reserve for both teams effortlessly.",
                ],
                "moderate": [
                    "A junior engineer suggests an alternating shift schedule that slashes wait times for both guilds equally.",
                    "One delegation brought an outdated boundary map from years ago, instantly clarifying half the argument.",
                ],
                "complex": [
                    "A third shipping syndicate forged the original claim dispute hoping both guilds would stall and lose contracts.",
                    "One delegate secretly demands exclusive control over emergency water reserve tanks, risking collapsing the treaty at the last signature.",
                ],
            },
            "success_criteria": (
                "Obtain signed acceptance of the water-sharing pact from both rival mining guilds "
                "and restore peaceful traffic around Opal Anchorage."
            ),
        },
        {
            "id": "dip-musical-contact",
            "titles": ["Voices in Harmony", "First Chord Beyond the Rim"],
            "location": "First Light Station, Outer Listening Bay",
            "group": "linguists and an unfamiliar alien scout crew",
            "incident": "a cautious alien ship arrived silently and began broadcasting structured musical chords",
            "purpose": "build a simple shared greeting and establish peaceful first contact",
            "environment": "quiet starlit bay lined with acoustic speakers and light arrays",
            "resources": "tone synthesizers, visual pulse screens, and raw recording decks",
            "overview_core": (
                "An unfamiliar vessel paused peacefully outside First Light Station, replying to hails "
                "only with gentle rising musical chords. Your linguists must decode the pattern's intent, "
                "craft a respectful tone reply, and open humanity's safest possible first contact."
            ),
            "primary_objective": (
                "Establish clear, peaceful two-way communication with the alien scout crew "
                "outside First Light Station."
            ),
            "secondary_objectives": [
                "Preserve completely unedited raw recordings of every incoming chord.",
                "Pair simple light flashes with musical steps to test shared numbers.",
                "Keep curious passing ships clear of the quiet listening zone.",
                "Write plain-language greeting guidelines for future diplomatic teams.",
            ],
            "challenges": {
                "simple": [
                    "Gentle echo delays requiring patient waiting between outgoing replies.",
                    "Simple calibration steps keeping speakers balanced and distortion-free.",
                ],
                "moderate": [
                    "Subtle tone shifts causing misunderstandings when machine translators guess too fast.",
                    "Strict listening silence limiting noisy station maintenance nearby.",
                ],
                "complex": [
                    "A sudden idiom mismatch makes a polite greeting resemble a territorial warning.",
                    "Nervous fleet cruisers moving closer into view, threatening to spook the alien ship away.",
                    "Failing relay power forcing improvised visual signals right during the critical response.",
                ],
            },
            "twists": {
                "simple": [
                    "The alien crew warmly echoes back the exact rhythm of your station's gentle docking chime.",
                    "A simple glowing triangle flash unlocks instant smiling repetition across both bridges.",
                ],
                "moderate": [
                    "The musical pattern turns out to warn kindly of an approaching dusty asteroid stream.",
                    "Matching pitch ratios smoothly reveals the alien ship carries a botanist offering harmless seed exchanges.",
                ],
                "complex": [
                    "An aggressive fleet officer tries to jam your reply to force an immediate retreat—risking souring first contact permanently.",
                    "Decoded chords prove the alien ship has been observing human beacons for decades and awaits a single clear gesture of trust.",
                ],
            },
            "success_criteria": (
                "Achieve mutual verified greeting exchanges with the alien scout crew and secure "
                "a peaceful follow-up channel."
            ),
        },
        {
            "id": "dip-envoy-escort",
            "titles": ["Escort to Port Solis", "Quiet Steps to the Table"],
            "location": "Port Solis, Diplomatic Transit Wing",
            "group": "a skeptical colony envoy and her aide",
            "incident": "rising distrust threatened to scare the envoy away from crucial trade talks",
            "purpose": "escort her safely into the summit and verify rumors before talks collapse",
            "environment": "polished orbital concourse humming with anxious press and guarded docks",
            "resources": "neutral credentials, secure transit shuttle, and verified fact dossiers",
            "overview_core": (
                "A skeptical colony envoy nearly cancelled critical trade talks after anonymous rumors "
                "claimed Port Solis could not guarantee her delegation's safety. Your team must escort "
                "her and her aide calmly through the concourse and verify every rumor before opening remarks."
            ),
            "primary_objective": (
                "Escort the colony envoy and her aide safely to Port Solis's summit hall and keep "
                "the trade negotiations on schedule."
            ),
            "secondary_objectives": [
                "Inspect the assigned arrival corridor for unlogged cameras or disturbances.",
                "Share verified fact briefs with press liaisons to keep outside rumors calm.",
                "Confirm neutral security guards wear clear visible badges.",
                "Keep a quiet backup room ready for private off-the-record talks.",
            ],
            "challenges": {
                "simple": [
                    "Crowded arrival gates slowing smooth walking across the main bridge.",
                    "Minor customs paperwork delays requiring calm confirmation.",
                ],
                "moderate": [
                    "Persistent rumor reporters pressing the delegation with loaded questions.",
                    "Tight schedule pressure pushing arrival minutes ahead of the opening gavel.",
                ],
                "complex": [
                    "Saboteurs cutting wing lights and forcing sudden emergency lockouts along the corridor.",
                    "Anonymous threats targeting the aide's dossier bag mid-transit.",
                    "Competing host officials demanding opposite routes while talks teeter on cancellation.",
                ],
            },
            "twists": {
                "simple": [
                    "A warm harbor baker gifts fresh bread at the gate, instantly easing tension across the envoy's team.",
                    "The delayed customs slip simply lacked one stamped date from the morning courier.",
                ],
                "moderate": [
                    "The rumors originated from an outdated gossip column recycling an old unrelated port dispute.",
                    "A quiet dock clerk hands over proof of who pushed the false memo right before opening bells.",
                ],
                "complex": [
                    "An insider on the envoy's own escort staff secretly forwarded her route schedule to disruptors.",
                    "Protecting the envoy's aide forces choosing whether to arrive late publicly or bypass the main hall entirely.",
                ],
            },
            "success_criteria": (
                "Seat the colony envoy and her aide safely inside Port Solis's summit hall with "
                "trade talks officially underway."
            ),
        },
        {
            "id": "dip-border-blast",
            "titles": ["One Minute to Ceasefire", "Proof Across Twin Gates"],
            "location": "Twin Gates, Contested Buffer Zone",
            "group": "two opposing border commanders",
            "incident": "an unexplained blast knocked out a relay buoy, pushing both fleets toward immediate battle",
            "purpose": "present neutral evidence showing what caused the blast and halt hostilities",
            "environment": "tense starlit corridor between facing warship silhouettes",
            "resources": "unbiased buoy wreckage scans, diplomatic signal channel, and white-beacon shuttle",
            "overview_core": (
                "Minutes after an unexplained blast shattered a buffer-zone relay buoy between Twin Gates, "
                "both opposing fleets rolled weapons online. Your crew flies a lone unarmed shuttle into "
                "the gap to recover the truth and convince both border commanders to stand down."
            ),
            "primary_objective": (
                "Deliver verified wreckage proof to both opposing commanders at Twin Gates and secure "
                "an immediate mutual ceasefire."
            ),
            "secondary_objectives": [
                "Scan buoy fragments openly while transmitting live feeds to both flagships.",
                "Broadcast clear unarmed diplomatic beacon tones throughout transit.",
                "Document exact trajectory angles of any stray debris near the zone.",
                "Propose a shared rebuild schedule for the damaged border buoy.",
            ],
            "challenges": {
                "simple": [
                    "Strict crossing speeds enforced gently by both harbor monitors.",
                    "Careful phrasing needed so radio readouts sound completely balanced.",
                ],
                "moderate": [
                    "Tense commander attitudes demanding matching proof before lowering shields.",
                    "Static clutter partially degrading live scan relays from the wreckage.",
                ],
                "complex": [
                    "Weapons locks humming across your unarmed shuttle during the critical proof presentation.",
                    "A mobilization countdown ticking rapidly toward automated opening volleys.",
                    "Third-party jammers inserting false radar echoes simulating incoming missiles.",
                ],
            },
            "twists": {
                "simple": [
                    "Clean metallic scars confirm the buoy simply suffered a stray micrometeorite hit.",
                    "Both commanders quickly acknowledge the innocent cause and invite each other to assist repairs.",
                ],
                "moderate": [
                    "Wreckage telemetry shows an older unmaintained fuel tank ruptured naturally inside the buoy frame.",
                    "One flagship's junior comms officer discreetly verifies the match minutes before his superior relents.",
                ],
                "complex": [
                    "Fragments reveal a deliberate timed charge planted by smugglers hoping war distracts patrols from their route.",
                    "Only one commander trusts your raw scan at first—forcing a nerve-wracking hold directly between both charging fleets.",
                ],
            },
            "success_criteria": (
                "Convince both opposing commanders to stand down weapons and restore peaceful status "
                "across the Twin Gates buffer zone."
            ),
        },
        {
            "id": "dip-translation-clash",
            "titles": ["Words Between Worlds", "The Second Meaning"],
            "location": "Veridian Waypoint, Glass Atrium",
            "group": "human diplomats and an alien archival delegate",
            "incident": "a single translated idiom turned a friendly offer into what sounded like a harsh ultimatum",
            "purpose": "repair the misunderstanding and finalize a respectful cultural exchange pact",
            "environment": "serene sunlit atrium ringed by flowing hanging gardens",
            "resources": "dictionary notes, visual gesture tablets, and unbiased cultural advisors",
            "overview_core": (
                "Peaceful exchange talks at Veridian Waypoint ground to an abrupt halt after an "
                "automated translator rendered a polite human proverb as a threatening demand. "
                "Your diplomats must explain the nuance clearly, restore goodwill, and rescue the pact."
            ),
            "primary_objective": (
                "Resolve the translation clash with the alien archival delegate at Veridian Waypoint "
                "and finalize the cultural exchange agreement."
            ),
            "secondary_objectives": [
                "Flag risky idioms inside the shared translation software immediately.",
                "Demonstrate friendly intent through simple visual sketches and examples.",
                "Respect quiet pause customs valued by the archival delegate.",
                "Publish corrected glossary entries for all frontier embassies.",
            ],
            "challenges": {
                "simple": [
                    "Careful slow phrasing avoiding slang or hurried jokes.",
                    "Checking glossary updates line by line with advisors.",
                ],
                "moderate": [
                    "Guarded pride making the delegate hesitant to reopen the paused draft.",
                    "Subtle differences in time and greeting metaphors across both languages.",
                ],
                "complex": [
                    "Hardline advisors on both sides pushing to pack up and declare talks failed within the hour.",
                    "Misquoted leaks sparking angry commentary across nearby habitat screens.",
                    "Strict refusal to trust any automated machine translation for the final signing.",
                ],
            },
            "twists": {
                "simple": [
                    "Sharing a quick funny drawing of the literal proverb breaks the ice instantly with warm laughter.",
                    "The delegate admits they accidentally stumbled over a human cooking term minutes earlier too.",
                ],
                "moderate": [
                    "The delegate requests replacing formal signatures with a shared seed-and-book swap to symbolize lasting honesty.",
                    "Handwritten comparison notes reveal a shared ancient word root nobody noticed in digital checks.",
                ],
                "complex": [
                    "An eavesdropping critic tampered intentionally with the translation buffer right before the key phrase was spoken.",
                    "To prove sincerity, humanity must commit to pausing an upcoming mining survey until both worlds review it together.",
                ],
            },
            "success_criteria": (
                "Repair trust with the alien archival delegate, update the glossary, and sign "
                "the cultural exchange pact at Veridian Waypoint."
            ),
        },
        {
            "id": "dip-summit-leak",
            "titles": ["The Leaked Draft", "Three Habitats, One Table"],
            "location": "Concordia Dock, Summit Hall Four",
            "group": "representatives from three allied habitats",
            "incident": "an altered early draft of a resource treaty leaked publicly, fueling panic and anger",
            "purpose": "reassure delegates, identify the leak's origin, and save the three-way treaty",
            "environment": "grand timber-and-steel conference hall bordered by ringing press windows",
            "resources": "watermarked draft copies, private meeting rooms, and verified vote logs",
            "overview_core": (
                "Just before signing day at Concordia Dock, an outdated altered draft of a three-habitat "
                "resource treaty leaked to public feeds, sparking furious protests outside Hall Four. "
                "Your crew must trace the real draft discrepancy, calm all three representatives, and salvage the pact."
            ),
            "primary_objective": (
                "Restore trust among the three allied habitat representatives in Hall Four and "
                "secure ratification of the authentic resource treaty."
            ),
            "secondary_objectives": [
                "Compare watermark tags on every printed draft copy distributed yesterday.",
                "Issue a clear joint press notice correcting the outdated numbers.",
                "Keep angry dock representatives from storming open doorways.",
                "Verify every habitat receives transparent post-signing review dates.",
            ],
            "challenges": {
                "simple": [
                    "Sorting numbered paper revisions neatly under brisk meeting pace.",
                    "Balancing equal speaking turns across three eager delegations.",
                ],
                "moderate": [
                    "Suspicion causing representatives to demand separate private briefings.",
                    "Rapidly spreading social chatter demanding fast calm answers.",
                ],
                "complex": [
                    "One representative threatening an immediate pullout that triggers habitat supply embargoes.",
                    "Evidence pointing inside the summit's own trusted drafting staff.",
                    "Outside demonstrations forcing sudden hall lockdowns before voting closes.",
                ],
            },
            "twists": {
                "simple": [
                    "A misplaced recycling bin label caused an intern to upload last week's harmless scratch copy.",
                    "Once everyone reads the highlighted real numbers together, relief sweeps the room immediately.",
                ],
                "moderate": [
                    "One habitat quietly slipped a fair compromise clause into the real draft nobody had noticed yet.",
                    "Tracking the watermark reveals an outside lobbyist copied the old page during an unlocked coffee break.",
                ],
                "complex": [
                    "A trusted deputy leaked the edited draft deliberately hoping chaos forces emergency renegotiation favoring his home habitat.",
                    "Saving the entire treaty requires offering a painful transparent audit across all three habitats immediately.",
                ],
            },
            "success_criteria": (
                "Correct the public record, resolve the leak inside Hall Four, and achieve signed "
                "ratification from all three allied habitats."
            ),
        },
    ],
    "scientific-discovery": [
        {
            "id": "sci-glowing-moss",
            "titles": ["Glow of the Tidal Moss", "Light in the Bio-Dome"],
            "location": "Tala-4, Tidal Bio-Dome",
            "group": "three planetary biologists",
            "incident": "a newly gathered moss colony began pulsing soft violet light whenever hatches cycled",
            "purpose": "test what triggers the glow safely and assess its potential for clean lighting",
            "environment": "humid glass bio-dome filled with misty pools and thriving native plants",
            "resources": "soft spectral lamps, sterile petri trays, and air-pressure gauges",
            "overview_core": (
                "Inside the humid Tidal Bio-Dome on Tala-4, a patch of native shoreline moss suddenly "
                "began pulsing soft violet light every time pressure doors open. Three planetary biologists "
                "want to study what drives the reaction safely and see whether it offers clean biological lighting."
            ),
            "primary_objective": (
                "Run controlled light and pressure tests on the glowing moss inside Tala-4's bio-dome "
                "and log its exact trigger mechanism."
            ),
            "secondary_objectives": [
                "Keep untouched control dishes sealed separately for reliable comparison.",
                "Record low-light color shifts across different air humidity levels.",
                "Store clean backup spreadsheets offline in case dome power dips.",
                "Draft a plain-language summary explaining practical colony uses.",
            ],
            "challenges": {
                "simple": [
                    "Delicate sterile trays requiring steady gentle handling in humid air.",
                    "Careful labeling so baseline moss dishes never mix with test samples.",
                ],
                "moderate": [
                    "Sensitive humidity gauges drifting rapidly whenever dome vents open.",
                    "Limited lamp filters forcing clever sequencing across test trials.",
                ],
                "complex": [
                    "Unexpected rapid moss growth spreading quickly across electrical control vents.",
                    "Failing quarantine seals risking releasing unchecked spores into outer habitats.",
                    "Shorting bio-dome lights forcing urgent blind containment checks.",
                ],
            },
            "twists": {
                "simple": [
                    "The moss dims peacefully like a cozy nightlight whenever the dome grows quiet.",
                    "Gentle sound waves make it shimmer brighter, hinting at harmless eco-friendly room lamps.",
                ],
                "moderate": [
                    "Close inspection shows the moss only spreads toward worn hairline metal seams, quietly sealing tiny leaks.",
                    "Matching growth records reveal it thrives cleanly without consuming extra oxygen at all.",
                ],
                "complex": [
                    "The glowing pulses actually synchronize across separate sealed jars, suggesting unexplained wireless signaling.",
                    "Stopping its spread across main conduits forces sacrificing half the irreplaceable specimen colony.",
                ],
            },
            "success_criteria": (
                "Complete safe verified trigger tests, protect bio-dome containment, and preserve "
                "the three biologists' findings on backup drives."
            ),
        },
        {
            "id": "sci-singing-ice",
            "titles": ["The Singing Ice Core", "Notes Frozen in Time"],
            "location": "Boreal Moon, Ice Core Lab Three",
            "group": "four cryosphere researchers",
            "incident": "freshly drilled ocean-moon ice cores began humming softly whenever lab lamps warmed",
            "purpose": "measure the trapped crystal resonance without cracking the ancient sample",
            "environment": "crisp cold-storage laboratory lined with illuminated frosted tubes",
            "resources": "thermal probes, acoustic microphones, and insulated sleeves",
            "overview_core": (
                "A pristine deep-drilled core pulled from Boreal Moon's buried sea began humming pure "
                "crystal notes whenever lab lights warmed its surface. Four cryosphere researchers must "
                "measure how the trapped crystals store vibration energy—without shattering their only intact sample."
            ),
            "primary_objective": (
                "Measure the humming reaction inside the Boreal Moon ice core under safe controlled "
                "warming without fracturing the specimen."
            ),
            "secondary_objectives": [
                "Record clean acoustic graphs comparing cold and warm resting cycles.",
                "Photograph glowing crystalline veins using macro optics.",
                "Double-check backup freezer thermostats to protect spare cores.",
                "Check neighboring bench instruments for unwanted humming feedback.",
            ],
            "challenges": {
                "simple": [
                    "Chilled glass tubes requiring gloved steady grips during scans.",
                    "Strict quiet pauses needed between audio capture runs.",
                ],
                "moderate": [
                    "Unpredictable temperature swings risking microscopic cracking inside the core.",
                    "Limited cooling gas leaving narrow windows for repeated warming tests.",
                ],
                "complex": [
                    "Violent harmonic vibrations rattling nearby containment racks during peak heating.",
                    "Freezer coil failure threatening rapid uncontrolled meltdown of the entire core library.",
                    "Sudden electrical noise interfering with delicate crystal energy readings.",
                ],
            },
            "twists": {
                "simple": [
                    "The crystals fall happily silent once room rhythm calms, proving a soothing natural vibration pattern.",
                    "Microscopic air pockets shimmer like tiny rainbows under cool side light.",
                ],
                "moderate": [
                    "The resonance carries measurable clean energy bursts capable of charging tiny sensor tags indefinitely.",
                    "Only the bottom millimeter holds the crystal veins—meaning even older layers wait deeper beneath the moon.",
                ],
                "complex": [
                    "Strong resonance briefly cracks the outer sleeve, forcing researchers to choose between rescuing data logs or emergency-freezing the entire bay.",
                    "Recorded frequencies mirror an artificial harmonic scale far too tidy to form by chance alone.",
                ],
            },
            "success_criteria": (
                "Capture verified repeatable readings from the singing ice core and safely preserve "
                "the intact specimen inside Ice Core Lab Three."
            ),
        },
        {
            "id": "sci-jump-bubble",
            "titles": ["Collapse of Field Nine", "Seconds Inside the Bubble"],
            "location": "Kepler Ring, Prototype Jump Lab Nine",
            "group": "five experimental physicists",
            "incident": "a test jump field spawned a shimmering bubble where lab clocks tick unevenly",
            "purpose": "stabilize the bubble long enough to capture crucial data and shut it down cleanly",
            "environment": "circular gleaming physics lab bathed in pale violet energy rings",
            "resources": "field dampeners, synchronized wall clocks, and emergency cutoff levers",
            "overview_core": (
                "Inside Prototype Jump Lab Nine, an experimental ring spark spawned a floating energy "
                "bubble where desk clocks run twice as fast as wristwatches outside. Five experimental "
                "physicists must gather crucial readings and calm the field before it swallows the entire deck."
            ),
            "primary_objective": (
                "Capture verified telemetry from the Field Nine bubble and safely shut it down "
                "without damaging the research ring."
            ),
            "secondary_objectives": [
                "Sync optical timers on opposite sides of the containment line.",
                "Back up real-time power readings onto shielded storage cards.",
                "Check structural rivets around the nearest glass control window.",
                "Verify lab evacuation doors unlock cleanly if dampeners trip.",
            ],
            "challenges": {
                "simple": [
                    "Checking dual wall timers calmly so readouts stay accurately paired.",
                    "Following neat step-by-step dampener calibration charts.",
                ],
                "moderate": [
                    "Fluctuating bubble radius pushing fragile sensors repeatedly out of range.",
                    "Tight coolant reserves limiting how long dampeners run at peak power.",
                ],
                "complex": [
                    "Time-skewed pulses prematurely aging control fuses and corrupting safety timers.",
                    "An expanding energy edge closing rapidly toward the main support ring.",
                    "Forced manual shutdown risking permanent loss of decades of breakthrough measurements.",
                ],
            },
            "twists": {
                "simple": [
                    "Lowered ring lighting gently shrinks the bubble to a steady harmless marble right in front of observers.",
                    "One test plant sitting beside the glass sprouts cheerful fresh buds in minutes flat.",
                ],
                "moderate": [
                    "The bubble echoes cleanly off empty aluminum plates, giving engineers an easy low-cost mirror stabilizer.",
                    "Power draw drops sharply once the team turns off secondary heaters.",
                ],
                "complex": [
                    "Saving the complete dataset requires venting the outer lab wing, permanently abandoning expensive hardware.",
                    "Readings reveal the bubble didn't form purely from lab coils—it linked momentarily to a matching natural pocket light-years away.",
                ],
            },
            "success_criteria": (
                "Safely collapse or stabilize the Field Nine bubble, preserve verified readings, "
                "and keep all five physicists unharmed."
            ),
        },
        {
            "id": "sci-wire-organism",
            "titles": ["When the Specimen Learned", "Patterns in the Radio Loom"],
            "location": "Horizon Spire, Zero-G Containment Lab",
            "group": "two astrobiologists and a systems engineer",
            "incident": "a harmless crystalline organism quietly braided spare radio wires into a pulsing lattice",
            "purpose": "isolate the specimen safely and decode whether it reacts randomly or purposefully",
            "environment": "spotless zero-G containment cylinder surrounded by glowing diagnostic screens",
            "resources": "insulated clamps, glass isolation domes, and signal analyzers",
            "overview_core": (
                "Overnight aboard Horizon Spire, a tiny crystalline organism brought in from outer "
                "dust braided spare lab radio wires into a symmetrical pulsing lattice. Two astrobiologists "
                "and a systems engineer must keep containment secure and determine what the pattern means."
            ),
            "primary_objective": (
                "Isolate the wire-weaving organism safely inside Horizon Spire and verify the "
                "purpose behind its pulsing radio lattice."
            ),
            "secondary_objectives": [
                "Document every braided node before gently disconnecting loose wires.",
                "Test whether simple light blinks change the lattice pulse speed.",
                "Store clean unedited wireless logs outside the lab network.",
                "Inspect door gaskets carefully for stray crystal fragments.",
            ],
            "challenges": {
                "simple": [
                    "Handling tiny floating wire clips calmly inside zero-G sleeves.",
                    "Recording neat photos before adjusting any loose strands.",
                ],
                "moderate": [
                    "Unexpected static pings disrupting wireless tablets near the cylinder.",
                    "Tight isolation space restricting heavy testing gear.",
                ],
                "complex": [
                    "Weakening containment latches threatening full spread into Horizon Spire's main hub.",
                    "Rapidly escalating power draw pulling live current straight from station lighting.",
                    "Conflicting safety orders demanding immediate sterilization unless clear intent is proven fast.",
                ],
            },
            "twists": {
                "simple": [
                    "The lattice simply mimics calm copper warmth like a tiny frost crystal climbing a sunny pane.",
                    "Placing an insulated mat underneath gently stops further weaving without harming the sample.",
                ],
                "moderate": [
                    "Signal analyzers discover the organism repeats clean prime number pauses when nudged with warm lamps.",
                    "It neatly repairs broken solder joints along disconnected spare cables left nearby.",
                ],
                "complex": [
                    "The braided radio lattice suddenly broadcasts a precise warning pinpointing an incoming solar storm.",
                    "Shutting down main lab power stops further growth permanently—yet severs the only channel studying it alive.",
                ],
            },
            "success_criteria": (
                "Maintain secure containment, decode the verified lattice behavior, and safeguard "
                "the Horizon Spire crew."
            ),
        },
        {
            "id": "sci-silver-clouds",
            "titles": ["Silver Clouds Above Tala", "Upper-Air Mystery"],
            "location": "Tala-3, High-Altitude Balloon Platform",
            "group": "three atmospheric scientists",
            "incident": "reflective silver cloud bands drifted directly against prevailing upper-atmosphere winds",
            "purpose": "collect uncontaminated upper-air samples and explain the reversed drift",
            "environment": "crisp open gondola hanging beneath glowing pale blue stratosphere skies",
            "resources": "vacuum sample jars, wind-vane sensors, and tethered ascent winches",
            "overview_core": (
                "High above Tala-3, shimmering silver clouds began gliding steadily straight against "
                "the planet's strongest upper winds. Three atmospheric scientists launched to the balloon "
                "platform to trap clean samples, track wind currents, and uncover what propels the bands."
            ),
            "primary_objective": (
                "Collect uncontaminated samples from the silver cloud bands above Tala-3 and "
                "determine why they move against prevailing winds."
            ),
            "secondary_objectives": [
                "Release miniature tracking streamers across three separate altitudes.",
                "Record barometric pressure dips inside and beneath the cloud edge.",
                "Photograph sunset light refraction across trapped mineral dust.",
                "Seal spare clean glass jars immediately after descent.",
            ],
            "challenges": {
                "simple": [
                    "Chilly upper breezes requiring neat zippered equipment pockets.",
                    "Gentle swaying of the tethered gondola while sealing sample jars.",
                ],
                "moderate": [
                    "Rapid altitude gusts pulling sample booms away from cloud cores.",
                    "Limited vacuum jars leaving only a few clean tries at peak height.",
                ],
                "complex": [
                    "Static lightning flashes sweeping across silver bands and snapping tether sensors.",
                    "Falling thin air pressure straining emergency oxygen masks on open deck.",
                    "Rising downdrafts forcing fast descent choices before full sampling finishes.",
                ],
            },
            "twists": {
                "simple": [
                    "The silver glitter turns out to be harmless light salt crystals lifted from ancient dried desert beds.",
                    "Higher camera snaps reveal a neat thin counter-breeze layered calmly just above standard weather balloons.",
                ],
                "moderate": [
                    "Captured jars show microscopic magnetic flecks aligning naturally with Tala-3's planetary poles.",
                    "Cloud shimmer gently brightens during radio pings, revealing unexpected reflective chemistry.",
                ],
                "complex": [
                    "The cloud bands conceal floating micro-spores generating gentle lift—sudden storms threaten sweeping them far beyond safe study range.",
                    "Static charge inside the clouds snaps the primary tether, forcing an improvised manual parachute drop with precious samples.",
                ],
            },
            "success_criteria": (
                "Return sealed silver-cloud samples and verified wind measurements safely from "
                "Tala-3's upper atmosphere."
            ),
        },
        {
            "id": "sci-starlight-curve",
            "titles": ["Starlight Running Backwards", "Readings at Event Rim"],
            "location": "Helix Array, Newborn Star Observatory",
            "group": "four astrophysicists",
            "incident": "fresh telescope curves showed brief flashes of starlight arriving out of expected order",
            "purpose": "capture decisive multi-angle proof before the passing magnetic flare closes the window",
            "environment": "sleek outer-orbit observatory dish ringed by glowing amber solar dust",
            "resources": "dual spectrographs, heat shields, and encrypted backup drives",
            "overview_core": (
                "While monitoring a newborn star from Helix Array, four astrophysicists noticed "
                "brief flashes appearing subtly reversed along their light-curve graphs. Before an "
                "approaching magnetic flare ends observation for a year, they must confirm whether it is a sensor flaw or a genuine discovery."
            ),
            "primary_objective": (
                "Capture synchronized multi-angle proof of the reversed starlight curve from Helix "
                "Array before the magnetic flare closes the viewing window."
            ),
            "secondary_objectives": [
                "Cross-check secondary dish calibration against distant stable stars.",
                "Rotate heat shields gently to protect exposed optical lenses.",
                "Copy raw unfiltered sensor dumps straight onto offline storage.",
                "Log flare intensity spikes every ten minutes for safety tracking.",
            ],
            "challenges": {
                "simple": [
                    "Routine dish alignment checks balancing both observatory arms smoothly.",
                    "Minor dusty glare brushing outer lens hoods.",
                ],
                "moderate": [
                    "Building flare static interrupting real-time comparison plots.",
                    "Limited cooling power demanding brief lens rests between scans.",
                ],
                "complex": [
                    "Intense magnetic surges threatening to scramble navigation shields during peak exposure.",
                    "Cracked thermal plates raising lens temperatures dangerously close to failure.",
                    "Minutes left before total flare blackout forces risking hardware for decisive proof.",
                ],
            },
            "twists": {
                "simple": [
                    "An overlapping distant dust veil simply bounced stray light smoothly like a bent cosmic mirror.",
                    "Calibration checks confirm crisp healthy mirrors across both array wings.",
                ],
                "moderate": [
                    "Dual spectrographs confirm the reversal is real—caused by a massive orbiting cloud sweeping past the star in clean rings.",
                    "One backup drive records an unexpected extra planet transit hiding right inside the flash.",
                ],
                "complex": [
                    "Saving the decisive proof requires lowering the main shield completely during peak flare heat, permanently scorching outer optics.",
                    "Telemetry proves an artificial dark lattice intermittently blinks across the newborn star—marking an unmistakable discovery.",
                ],
            },
            "success_criteria": (
                "Confirm the true cause of the reversed light curve, preserve verified raw telemetry, "
                "and keep all four astrophysicists safe aboard Helix Array."
            ),
        },
    ],
}


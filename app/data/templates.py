"""Curated, difficulty-scaled narrative pools for all eight StarNest themes.

Each theme splits storylines, objectives, challenges, twists, and success
criteria across three complexity tiers:
- "simple"   (Levels 1–2: Beginner, Easy)
- "moderate" (Level 3: Moderate)
- "complex"  (Levels 4–5: Hard, Extreme)

Separating these pools ensures that raising the difficulty changes the actual
stakes, plot, and decisions—not just a numeric label.
"""

from __future__ import annotations

MISSION_TEMPLATES: dict[str, dict[str, object]] = {
    "exploration": {
        "titles": {
            "simple": [
                "First Light Over Aurelia",
                "Mapping the Amber Rings",
                "Quiet Beacon at Drift Nine",
                "The Cartographer's Window",
                "Pathfinder to Moss Moon",
                "Sunlight Beyond the Veil",
            ],
            "moderate": [
                "Echoes Beneath the Ice Shell",
                "The Uncharted Corridor",
                "Shattered Compass of Oryn",
                "Beyond the Silent Relay",
                "Glass Dunes of Keplar-6",
                "Footprints in the Nebula",
            ],
            "complex": [
                "Doorway in the Dead Zone",
                "Cartography of a Dying Star",
                "The Vault Without a Map",
                "Edge of the Broken Horizon",
                "Sunken Cities of the Rift",
                "No Return Past Beacon Zero",
            ],
        },
        "locations": [
            "Outer Reach, Aurelia-4",
            "Lyra Corridor, Glass Rings of Tala",
            "Kestrel Sector, Moon Vesper-2",
            "Halcyon Drift, Outpost Nine",
            "Boreal Fringe, Ice Planet Nera",
            "Cinder Belt, Observatory Spire",
            "Vega Frontier, Canyon World Solis",
            "Helix Arm, Unmapped System R-14",
        ],
        "overviews": {
            "simple": [
                "Long-range scans just flagged a calm, breathable moon missing from older star charts. Your scout team is cleared to fly a low-risk survey, take surface readings, and log safe landing spots for future colony crews.",
                "A newly cleared trade lane opens straight into a quiet ring system glittering with ancient dust. Your crew's task is to drop a chain of guide beacons and capture clear imagery of the inner moons.",
                "An old mapping satellite drifted past a scenic ocean world before its camera finally powered down. You have been assigned to visit the planet, verify its orbit, and send back a complete starter survey.",
            ],
            "moderate": [
                "Deep probes detected rhythmic warmth beneath the frozen crust of a wandering planet, right as seasonal storms begin to gather. Your crew must enter the canyon network, track the heat source, and decide how much power to spare for return navigation.",
                "A forgotten survey map points toward a hidden pass through a dense dust nebula where standard radar struggles. Reaching the far side could unlock a shortcut for the entire sector, provided your fuel and patience hold out.",
                "Sensors uncovered neatly spaced metal arches rising from a barren ridge, far older than any recorded voyage. Your team needs to document the ruins carefully before drifting solar winds knock out orbital communications.",
            ],
            "complex": [
                "A spatial rift has torn open beside a collapsing star, briefly exposing a ringed megastructure that should not exist. With less than two hours before the opening seals shut, every step forward forces your crew to balance discovery against survival.",
                "Three previous scout teams vanished after crossing into a pitch-dark frontier where stars appear subtly out of place. Now you must chart the anomaly from the inside, untangle conflicting sensor readings, and survive whatever guards the far edge.",
                "An ancient navigation pillar just broadcast a brief star-map pointing toward a lost homeworld suspended inside a gravity storm. Reaching the core demands split-second route choices while hull stress and oxygen reserves tick down.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Chart three safe landing zones and transmit the survey map to command.",
                "Deploy a line of navigation beacons along the outer ring edge.",
                "Scan the planet's atmosphere and record clear surface photographs.",
            ],
            "moderate": [
                "Locate the hidden heat source beneath the ice crust and verify its origin.",
                "Plot a reliable transit route through the dust nebula without losing beacon lock.",
                "Record a full structural scan of the ancient arches before comms fade.",
            ],
            "complex": [
                "Map the interior of the anomaly and escape with verified telemetry before it collapses.",
                "Cross the warped starfield, uncover what stranded earlier scouts, and send back a warning.",
                "Activate the central navigation pillar and lock its coordinates before the gravity storm peaks.",
            ],
        },
        "secondary_objectives": [
            "Collect mineral samples from an untouched surface ridge.",
            "Tag any safe shelter caves for future survey teams.",
            "Recover memory cards from an outdated mapping drone.",
            "Measure magnetic shifts near the orbital horizon.",
            "Document traces of ancient tool marks along the canyon walls.",
            "Preserve enough reserve fuel to assist a stranded probe on exit.",
            "Calibrate long-range relay dishes for cleaner colony comms.",
            "Verify whether local plant life reacts to artificial light.",
        ],
        "challenges": {
            "simple": [
                "Mild static interference requiring manual antenna alignment.",
                "Scattered low-gravity rubble along the landing approach.",
                "Shifting daylight shadows that briefly hide survey markers.",
            ],
            "moderate": [
                "Dense dust pockets that cut sensor range in half.",
                "Limited shuttle fuel forcing careful route planning between landmarks.",
                "Unpredictable wind gusts threatening delicate surface equipment.",
            ],
            "complex": [
                "Severe gravity shear tearing away unanchored navigation beacons.",
                "Cascading radiation spikes that force periodic power shutdowns.",
                "Rapidly closing escape windows combined with shrinking oxygen reserves.",
            ],
        },
        "twists": {
            "simple": [
                "A lost student mapping probe waves into your camera feed, still faithfully recording its old route.",
                "The bright crystal ridge turns out to act like a natural mirror, doubling the sunset across the valley.",
                "What looked like an empty crater holds a shallow pool of warm freshwater perfect for future settlers.",
            ],
            "moderate": [
                "The old survey beacons were not moved by wind—someone rearranged them to steer visitors toward a safer valley.",
                "Deep inside the ridge, a dormant recording chimes in your own ship's radio format from fifty years ago.",
                "The supposed ice ridge is actually a sealed glass canopy covering an abandoned botanical dome.",
            ],
            "complex": [
                "Your live map begins drawing rooms that have not appeared yet, matching decisions your crew only just debated.",
                "The megastructure's beacon reveals it is holding the dying star together—activating it fully puts nearby colonies in danger.",
                "The missing scout crews are alive in a slowed pocket of space, and rescuing them may trap your own vessel inside.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Upload the verified survey data and return to base with the scout ship intact.",
                "Confirm all navigation beacons are online and broadcasting clearly.",
            ],
            "moderate": [
                "Deliver the complete route chart, core readings, and crew safely back to the orbital relay.",
                "Escape the nebula corridor with intact ruin scans and at least ten percent reserve fuel.",
            ],
            "complex": [
                "Transmit the verified anomaly coordinates, resolve the crew's critical choice, and exit before collapse.",
                "Save your vessel and recovered survey logs while preventing the rift from destabilizing the outer sector.",
            ],
        },
    },
    "rescue": {
        "titles": {
            "simple": [
                "A Light for Shuttle Four",
                "Quiet Tow from Orbit Seven",
                "Lost Rover at Red Ridge",
                "Pickup at Helios Dock",
                "Signal Home",
                "Cold Beacon Rescue",
            ],
            "moderate": [
                "Two Pods, One Window",
                "Stranded Under Iron Dust",
                "Falling Orbit of Station Nine",
                "Last Airlock Open",
                "Frozen Bridge Extraction",
                "Mayday Beneath the Rings",
            ],
            "complex": [
                "Countdown on Caldera Ring",
                "No One Left in the Fire",
                "Broken Spine Evacuation",
                "Six Minutes to Reentry",
                "The Last Lifeboat Choice",
                "Collapse at Northstar Station",
            ],
        },
        "locations": [
            "Helios Orbit, Dock 7",
            "Caldera Ring, Mining Sector 4",
            "Vespera Shoals, Relay Mast B",
            "Redline Frontier, Crater Basin",
            "Northstar Lagrange, Habitat 2",
            "Shattered Spur, Transport Lane",
            "Tundra Moon K-8, Research Outpost",
            "Amber Shelf, Orbital Med-Bay",
        ],
        "overviews": {
            "simple": [
                "A small cargo shuttle ran out of thruster fuel just outside the main harbor and is gently drifting in safe orbit. Your crew only needs to reach the craft, link a tow line, and guide its two calm pilots back to dock.",
                "A student survey rover slipped into a shallow gully during a quiet evening run. Communications still work clearly, so your team can drop down, winch the rover free, and bring the explorers home before supper.",
                "A weather station's outer door jammed after a minor power blip, trapping a pair of technicians inside the observation deck. The air supply is plenty strong, making this a clean and steady rescue run.",
            ],
            "moderate": [
                "A supply rig lost half its engines after grazing drifting rocks, stranding eight workers across two sealed modules. With power dropping steadily, your crew must choose the fastest entry path and keep docking energy balanced.",
                "An icy dust storm knocked out the lights at a hillside mining camp, separating the medics from their evacuation barge. You must locate the stranded team, restore local heaters, and lift off before visibility disappears.",
                "A communications ship caught its landing gear in an unpowered relay frame and started tipping slowly into a crater edge. Stabilizing the frame takes careful teamwork before a safe transfer can begin.",
            ],
            "complex": [
                "A fractured habitat ring is spinning out of control and losing altitude above a volcanic moon. Twelve survivors are split between flooding corridors and a failing reactor room, leaving your crew with agonizing triage choices.",
                "An emergency evacuation convoy broke apart mid-jump, scattering burning lifeboats across a debris-choked orbit. Every rescue burn costs precious coolant, and reaching the farthest pod may endanger the passengers already aboard.",
                "A runaway thermal leak is melting the primary spine of a deep-space hospital just as solar flares disrupt external locks. Your crew must enter manually, reroute life support, and haul everyone clear before hull collapse.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Attach a tow tether to the drifting shuttle and return both pilots safely to dock.",
                "Locate the stranded rover crew and escort them back to the landing pad.",
                "Clear the jammed outer hatch and bring the technicians back aboard.",
            ],
            "moderate": [
                "Extract all eight stranded workers across both powered-down modules.",
                "Reunite the separated camp team and launch the evacuation barge before the storm hits.",
                "Stabilize the tilted ship frame and transfer the crew safely onto your rescue vessel.",
            ],
            "complex": [
                "Evacuate all twelve survivors across the destabilizing ring before orbital breakup.",
                "Recover the scattered lifeboats while managing failing coolant and rescue capacity.",
                "Reach the hospital core, protect the remaining patients, and launch before containment fails.",
            ],
        },
        "secondary_objectives": [
            "Retrieve the damaged shuttle's flight recorder before detaching.",
            "Seal minor air leaks to slow pressure loss for follow-up crews.",
            "Save the camp's irreplaceable seed storage crate.",
            "Leave an emergency power beacon running for delayed cargo ships.",
            "Recover the stranded captain's field notes from the bridge.",
            "Assist an injured engineer through the low-gravity corridor.",
            "Secure loose medical stock before undocking.",
        ],
        "challenges": {
            "simple": [
                "Gentle rotational drift requiring a patient docking approach.",
                "Dim interior lamps inside the waiting bay.",
                "Intermittent static on the hand-held radio link.",
            ],
            "moderate": [
                "Rolling brownouts that reset door controls mid-transfer.",
                "Shrinking air supply inside the smaller shelter pod.",
                "Crosswinds pushing loose dust against the rescue ramp.",
            ],
            "complex": [
                "Active hull fragmentation forcing constant route changes under a tight clock.",
                "Critical cargo weight limits pitting medical supplies against extra passengers.",
                "Intense thermal vents cutting off the shortest corridor back to the airlock.",
            ],
        },
        "twists": {
            "simple": [
                "The stranded pilot refuses to leave until their tiny greenhouse pot of herbs is buckled safely into the copilot seat.",
                "The jammed hatch actually opens cleanly once a loose maintenance wrench is lifted out of the rail.",
                "A cheerful station drone tags along the entire trip, insisting on lighting your hallway home.",
            ],
            "moderate": [
                "The second distress ping turns out to come from an automated repair cart trying to protect a locker of spare medicine.",
                "One of the survivors has a key code needed to unlock the shuttle's shortcut tunnel—if you reach their pod first.",
                "Halfway through the tow, the station wakes up its backup heater and accidentally blasts your tether loose.",
            ],
            "complex": [
                "The captain refuses evacuation unless you risk an extra four minutes pulling a sealed cryo-pod holding the colony's only cure.",
                "The ship's damaged AI locked the outer bay deliberately because one lifeboat's hull is cracked and about to burst if opened.",
                "Another failing shuttle calls for help from the opposite orbit, leaving fuel to reach only one group directly.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Deliver the rescued crew safely to dock with zero injuries.",
                "Confirm the stranded craft is stabilized and every person is accounted for.",
            ],
            "moderate": [
                "Extract all trapped personnel and leave the sector before conditions block flight paths.",
                "Return the full crew and vital records to medical orbit with functioning life support.",
            ],
            "complex": [
                "Bring the maximum number of survivors through safe extraction while resolving the final triage dilemma before breakup.",
                "Escape the collapsing orbit with living passengers stabilized and your rescue vessel still able to navigate.",
            ],
        },
    },
    "mystery-investigation": {
        "titles": {
            "simple": [
                "The Repeating Chime",
                "Footsteps on Deck Three",
                "A Missing Cargo Crate",
                "Midnight Logbook",
                "Signal from Empty Orbit",
                "The Unscheduled Stop",
            ],
            "moderate": [
                "Ghost Freighter at Quay Nine",
                "Letters Never Sent",
                "Two Clocks in Sector Four",
                "The Silent Watchtower",
                "Echoes from an Empty Bridge",
                "Vanishing Relay",
            ],
            "complex": [
                "The Crew That Never Boarded",
                "Echoes of Yesterday's Wreck",
                "Seven Copies of the Truth",
                "Alibi Beyond the Rift",
                "The Locked Room in Orbit",
                "When the Beacon Spoke Back",
            ],
        },
        "locations": [
            "Orion Sector, Waypoint Six",
            "Archive Dock 3, Silent Ring",
            "Kite Relay, Outer Perimeter",
            "Glass Harbor, Berth 11",
            "Boreal Station, Lower Decks",
            "Meridian Belt, Derelict Freighter",
            "Cygnus Fringe, Listening Post",
            "Obsidian Orbit, Abandoned Lab",
        ],
        "overviews": {
            "simple": [
                "A quiet listening buoy keeps playing a soft three-note chime that matches no known fleet schedule. Everything around the station looks calm, so your crew can dock, check the maintenance logs, and trace where the odd tune began.",
                "A routine cargo freighter arrived on time with its crates neatly stacked, except one labeled spare telescope is nowhere to be found. You are asked to walk the loading bay, review friendly crew notes, and clear up the mix-up.",
                "A small relay tower stopped answering morning roll call yet left all its hallway lights glowing steadily. Boarding the station will let your team inspect the desk logs and solve the polite disappearance.",
            ],
            "moderate": [
                "An unmanned mail ship drifted back into harbor three months late, its tea mugs still warm and its route map scratched out by hand. Your team must piece together conflicting cabin entries before the tow crew wipes the ship's drive.",
                "Two sister stations orbiting opposite moons started recording identical footsteps in locked storage halls at the exact same minute. Uncovering the connection means comparing security clips while managing short battery reserves.",
                "A rescue alert led you to a spotless research vessel with every chair pushed neatly under the table and zero sign of departure. Clues scattered across the mess hall suggest the crew left calmly—just not toward any known port.",
            ],
            "complex": [
                "Your ship receives an encrypted warning recorded in your own captain's voice, insisting you avoid a station where vital coolant is waiting. Every clue inside contradicts the official flight manifest, and altering the station's logs rewrites incoming transmissions.",
                "Seven separate black boxes from ships lost decades apart just broadcast the exact same distress timestamp from inside a dark orbit. Entering the wreck field reveals clues deliberately arranged to mislead careless investigators.",
                "An orbital tribunal accuses a quiet colony doctor of sabotaging a jump-gate after witnesses vanish overnight. With political tensions boiling and airlocks locking automatically, your crew has one cycle to separate forged memories from fact.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Inspect the relay logs and identify the source of the repeating chime.",
                "Track down the missing crate and verify how it left the cargo bay.",
                "Restore the station's logbook index and confirm where the crew stepped away.",
            ],
            "moderate": [
                "Reconstruct the mail ship's true timeline before its main drive is cleared.",
                "Cross-check both stations' recordings to explain the synchronized footsteps.",
                "Discover why the research crew evacuated without logging a departure.",
            ],
            "complex": [
                "Trace the impossible voice warning, break its repeating loop, and save your vessel.",
                "Compare all seven black boxes to expose who orchestrated the disappearances.",
                "Uncover the real culprit behind the jump-gate sabotage before the tribunal locks down the dock.",
            ],
        },
        "secondary_objectives": [
            "Photograph unusual scratches near the docking hatch.",
            "Interview the station's remaining housekeeping bot for timeline gaps.",
            "Verify whether the backup clock drifted before the incident.",
            "Secure fragile handwritten journals before recycling crews arrive.",
            "Check hidden compartments behind the navigation panel.",
            "Preserve raw audio recordings without automatic noise cleanup.",
            "Identify which keycard last cycled the storage airlock.",
        ],
        "challenges": {
            "simple": [
                "Partially blurred camera timestamps that need careful sorting.",
                "A sleepy station computer requiring simple step-by-step password prompts.",
                "Misplaced paper tags scattered across neatly stacked boxes.",
            ],
            "moderate": [
                "Overwritten audio logs that only make sense when matched with power dips.",
                "Low hallway battery power forcing you to inspect one deck at a time.",
                "Two witnesses whose honest accounts disagree on the exact order of events.",
            ],
            "complex": [
                "Conflicting transmissions that shift details every time you open a sealed door.",
                "Time-sensitive evidence deletion running silently inside the station's core.",
                "Deteriorating life support combined with deliberately misleading security traps.",
            ],
        },
        "twists": {
            "simple": [
                "The mysterious chime turns out to be a homesick technician's coffee timer wired into the wrong loudspeaker.",
                "The missing crate was simply moved to the lounge by crew planning a surprise birthday telescope gift.",
                "The entire staff shifted down to the lower greenhouse to wait out a noisy antenna repair.",
            ],
            "moderate": [
                "The warm tea cups belong to a stowaway courier who has been quietly repairing the drifting ship for weeks.",
                "The synchronized footsteps come from an underground pipe vibration echoing through both stations' shared design flaw.",
                "The crew left calmly because they discovered a harmless comet trail worth photographing up close in their shuttle.",
            ],
            "complex": [
                "Every decision you log alters the very next warning signal arriving from your ship's future course.",
                "The original investigator listed on all seven black boxes is still standing on the bridge under a borrowed name.",
                "The sabotage was staged by the station's own safety AI to prevent an even worse jump-gate collapse.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Submit a clear incident note explaining the clue and confirm normal station service.",
                "Return the verified missing item and close the open cargo report.",
            ],
            "moderate": [
                "Deliver an accurate timeline backed by at least two matching pieces of evidence.",
                "Explain the hidden cause of the mystery and safely restore the station logs.",
            ],
            "complex": [
                "Expose the true sequence of events, resolve the anomaly or accusation, and exit with intact evidence and crew.",
                "Break the misleading signal cycle and return safely before conflicting orders lock your ship inside.",
            ],
        },
    },
    "survival": {
        "titles": {
            "simple": [
                "Long Night at Base Camp",
                "Dust Storm Shelter",
                "Reserve Battery Run",
                "Outpost Without a Sun",
                "Warmth on the Ridge",
                "Keeping the Lights On",
            ],
            "moderate": [
                "Thirst on Salt Flats",
                "Three Days Without Supply",
                "Cracked Dome, Cold Dawn",
                "Rationing the Quiet Hours",
                "Adrift Past the Belt",
                "Heatwave on Mercury Line",
            ],
            "complex": [
                "Zero Oxygen Horizon",
                "Blackout on a Frozen World",
                "When the Shield Breaks",
                "Final Cycle on Ashfall",
                "Last Drop of Coolant",
                "Adrift Between Suns",
            ],
        },
        "locations": [
            "Ashfall Crater, Shelter 5",
            "Salt Flats of Mirin-3",
            "Drift Line, Damaged Freighter",
            "Kestrel Glacier, Camp One",
            "Red Basin, Solar Array",
            "Outer Belt, Waystation Cold",
            "Cinder Moon, Low Orbit",
            "Valkyrie Rim, Emergency Pod",
        ],
        "overviews": {
            "simple": [
                "A passing windstorm tripped the main breaker at your quiet surface camp, delaying the morning supply drone by a few hours. With spare blankets and a working backup radio, your crew just needs to keep the shelter cozy until pickup.",
                "Your scout car picked up a punctured tire near a sunny gravel ridge with plenty of daylight left. Patching the wheel and staying hydrated makes for a crisp, straightforward field challenge.",
                "A dusty solar panel slowed water recycling at an otherwise peaceful outpost. Clearing the panels and checking reserve bottles will easily carry the team through the evening.",
            ],
            "moderate": [
                "A freak meteor shower cracked the greenhouse roof and stalled the primary rover two miles from home. Rationing stored food, sealing the leak, and choosing which gear to carry back will test your crew's planning.",
                "Heavy surface frost froze the fuel transfer lines just as supply shipments fell three days behind schedule. Your team must salvage spare heaters, trim power waste, and stretch every liter of water.",
                "An engine cough left your small transport drifting outside busy lanes with failing steering thrusters. Balancing battery life between heating and distress signals determines how smoothly help finds you.",
            ],
            "complex": [
                "A coronal blast crippled every primary generator on a bitterly cold frontier moon while surface ice swallows the landing pad. With oxygen scrubbers coughing and hours until total freeze, every watt saved decides who lasts until rescue.",
                "A massive rockslide buried your outpost's water tank and tore open the hull wall next to sleeping quarters. Under relentless aftershocks and toxic dust clouds, your crew must improvise shelter and reach the high-ridge transmitter alive.",
                "Your ship drifted into a dead shadow orbit with cracked coolant pipes, drifting hull debris, and barely enough power to run either life support or communications. Every repair risks losing the thin barrier keeping space outside.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Reset the shelter breaker and maintain comfortable power until the morning drone arrives.",
                "Patch the scout car tire and drive back to base before sunset.",
                "Brush clean the solar panels and restore normal water flow.",
            ],
            "moderate": [
                "Seal the cracked greenhouse panel and hike essential supplies back to main camp.",
                "Thaw the fuel lines and ration reserves to last through the three-day supply delay.",
                "Keep heat and distress beacons balanced until a passing ship picks up your ping.",
            ],
            "complex": [
                "Restore emergency heating, ration failing oxygen scrubbers, and guide rescue craft to the buried pad.",
                "Rebuild an airtight shelter after the rockslide and power the high-ridge beacon before air runs out.",
                "Stop the coolant leak and choose carefully between life support and outbound comms to survive recovery.",
            ],
        },
        "secondary_objectives": [
            "Inventory every sealed food pack for fair crew rationing.",
            "Move fragile seedlings away from the drafts near the door.",
            "Keep a written log of temperature drops every hour.",
            "Salvage usable wire from an inactive storage shed.",
            "Build a bright ground marker visible from low orbit.",
            "Protect the crew's emergency medical kit from freezing.",
            "Test hand-crank torches before nightfall arrives.",
        ],
        "challenges": {
            "simple": [
                "Dusty hinges slowing work outside the shelter.",
                "Low evening breeze cooling exposed tools quickly.",
                "Limited spare tape requiring neat, careful patching.",
            ],
            "moderate": [
                "Tight water and battery rations forcing tough daily cutbacks.",
                "Drifting grit blinding headlamps during outdoor repairs.",
                "Cold metal snapping spare fasteners unless warmed first.",
            ],
            "complex": [
                "Simultaneous drops in oxygen, heat, and hull pressure with zero spare parts.",
                "Repeated aftershocks threatening to collapse temporary seals mid-repair.",
                "Severe toxic dust clouds burning through external filter masks in minutes.",
            ],
        },
        "twists": {
            "simple": [
                "The backup radio picks up a cheerful shuttle pilot arriving two hours early with hot cocoa aboard.",
                "A forgotten tool crate buried under the workbench holds brand-new seals and extra glow sticks.",
                "The storm clears suddenly to reveal a harmless shimmering aurora across the crater rim.",
            ],
            "moderate": [
                "A dormant weather buoy near camp still stores a full emergency battery—if you dare brave the gusting valley.",
                "The supply drone actually landed safely a ridge away, waiting with half its cargo still intact.",
                "Closing the greenhouse slows air loss, yet cutting heat inside threatens the outpost's next food harvest.",
            ],
            "complex": [
                "The only working power cell sits inside the flooded generator room, forcing a high-risk dive while oxygen fades.",
                "Your distress beacon draws an unstable automated freighter whose braking rockets could shatter the remaining ice roof.",
                "One surviving escape pod has room for the entire crew's weight only if you abandon every single research log behind.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Keep the crew safe and comfortable until the morning pickup arrives.",
                "Return to base camp with working gear and calm spirits.",
            ],
            "moderate": [
                "Stabilize water, power, and shelter until full supply flights resume.",
                "Reach the recovery zone with essential rations intact and zero critical injuries.",
            ],
            "complex": [
                "Survive until extraction completes with functional air, stabilized injuries, and the final power dilemma resolved.",
                "Reach orbit alive before total freeze or hull collapse overtakes the outpost.",
            ],
        },
    },
    "combat-defense": {
        "titles": {
            "simple": [
                "Clearing the Stray Drones",
                "Quiet Guard at Gate One",
                "Target Practice Orbit",
                "Escort for the Seed Barge",
                "Harbor Watch",
                "Keeping the Lane Clear",
            ],
            "moderate": [
                "Ambush at Iron Pass",
                "Hold Relay Four",
                "Raiders in the Dust Line",
                "Shielding the Convoy",
                "Broken Perimeter",
                "Two Waves Before Dawn",
            ],
            "complex": [
                "Last Stand at Bastion Gate",
                "Siege of the Outer Ring",
                "No Breach Allowed",
                "Fire Over Saffron Depot",
                "Zero Shield Horizon",
                "Line in the Starfield",
            ],
        },
        "locations": [
            "Bastion Relay 4, Outer Rim",
            "Keystone Gate, Trade Lane",
            "Saffron Depot, Fuel Orbit",
            "Iron Corridor, Asteroid Pass",
            "Perimeter Arc 11, Colony Wall",
            "Watchtower Belt, Checkpoint C",
            "Valkyrie Crossing, Jump Dock",
            "Frontier Dome 2, High Ridge",
        ],
        "overviews": {
            "simple": [
                "A handful of stray practice drones drifted off a training course and keep bumping into outer harbor buoys. Your patrol ship needs to disable the rogue units gently and keep the shipping lane open for incoming grain haulers.",
                "Harbor control expects a quiet afternoon escort for a slow medical barge traveling between neighboring stations. Staying alert and sweeping harmless space junk keeps the crew confident and on schedule.",
                "One outer warning turret lost its auto-aim calibration during maintenance. Backing it up manually while clearing a few tumbling target pods makes for an approachable defense shift.",
            ],
            "moderate": [
                "Fast raider skiffs have been testing weak spots along a busy refinery corridor, darting away before heavy cruisers arrive. Your squadron must position shields wisely, protect fuel tankers, and outsmart their decoy runs.",
                "An early-warning outpost sits cut off from fleet backup while hostile jammer ships probe its blind spot. Balancing turret power and keeping the comms antenna standing buys precious time for reinforcements.",
                "A vital supply convoy must cross a cramped asteroid bottleneck rumored to hide pirate spotters. Choosing when to hold formation and when to push hard separates a clean pass from a costly scrap.",
            ],
            "complex": [
                "A coordinated strike fleet is converging on a civilian evacuation gate while transport shuttles are still spooling up their jump drives. With outer shields buckled and flank attacks hammering both power relays, every second counts.",
                "Hostile gunships launched a multi-angle siege against a crowded orbital colony depot carrying the sector's winter fuel. Overloaded reactors force brutal choices between reinforcing dome walls or intercepting incoming strike craft.",
                "Enemy raiders disabled the defense grid and planted kinetic decoys aimed directly at a packed shipyard. Under relentless jamming and dwindling hull armor, your crew must hold the line until fleet relief breaks through.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Disable all wandering practice drones without damaging nearby harbor buoys.",
                "Escort the medical barge safely from Beacon A to Station Dock.",
                "Back up the outer turret and clear incoming target pods from the lane.",
            ],
            "moderate": [
                "Repel the raider skiffs and keep all three fuel tankers intact through the corridor.",
                "Hold the early-warning relay online until sector reinforcements enter range.",
                "Guide the supply convoy safely past the asteroid ambush zone.",
            ],
            "complex": [
                "Defend the civilian jump-gate until every evacuation shuttle clears orbit.",
                "Protect the orbital depot's main fuel core against coordinated multi-front strikes.",
                "Restore manual point-defense coverage and intercept incoming kinetic threats before shipyard impact.",
            ],
        },
        "secondary_objectives": [
            "Keep civilian freighters out of active turret firing arcs.",
            "Tag fleeing scout ships to reveal their staging point.",
            "Preserve reserve shield capacitors for the final wave.",
            "Rescue any disabled patrol drones drifting clear of fire.",
            "Protect the outpost's backup solar wing from stray blasts.",
            "Log raider radio frequencies for intelligence analysts.",
            "Minimize debris scatter along the main shipping lane.",
        ],
        "challenges": {
            "simple": [
                "Slow manual targeting checks along the edge of sensor range.",
                "Wide drifting buoys requiring careful fire discipline.",
                "Short bursts of harmless static near the trade lane.",
            ],
            "moderate": [
                "Fast hit-and-run raiders weaving through asteroid shadows.",
                "Limited capacitor charge requiring alternating shield coverage.",
                "Decoy signals hiding which flank the next wave approaches from.",
            ],
            "complex": [
                "Simultaneous assaults on power conduits, civilian docks, and main shields.",
                "Heavy signal jamming wiping out automated targeting locks mid-battle.",
                "Near-empty hull reserves leaving zero margin for a single missed intercept.",
            ],
        },
        "twists": {
            "simple": [
                "The final stray drone stops immediately once you broadcast its original instructor recall whistle.",
                "A polite cargo tug offers to tow the last disabled pod off the lane for a free tank of fuel.",
                "Harbor sensors cheer loudly when the last target pod pops cleanly into harmless sparkles.",
            ],
            "moderate": [
                "One of the incoming raiders breaks formation, claiming it was forced to decoy while carrying stranded prisoners.",
                "A blown junction box forces you to keep either outer shields or long-range radar active during the final rush.",
                "The convoy's lead transport suffers a sudden thruster stutter, pulling your escort tighter into narrow cover.",
            ],
            "complex": [
                "Enemy scouts spoof friendly rescue transponders, slipping straight inside the inner shield ring right before evacuation.",
                "Fleet reinforcements arrive damaged and low on power, forcing you to stay forward and draw fire while they regroup.",
                "A hidden strike wing targets the civilian life-support dome instead of the gate, forcing an instant split of your defenders.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Clear all stray targets and report the shipping lane safe for regular traffic.",
                "Dock the escorted barge completely unharmed and on schedule.",
            ],
            "moderate": [
                "Drive off the raiders with convoy losses kept minimal and relay links intact.",
                "Hold the perimeter until fleet patrol ships take over guard duty.",
            ],
            "complex": [
                "Evacuate every civilian shuttle or protect the core depot while breaking the siege until reinforcements secure orbit.",
                "Prevent any fatal breach of the shipyard or colony dome with your command vessel still operational.",
            ],
        },
    },
    "recovery": {
        "titles": {
            "simple": [
                "Retrieving the Old Camera",
                "Crate in the Shallow Bay",
                "Lost Tool Chest",
                "Spare Part Pickup",
                "Recovered Ledger",
                "Bringing Home Beacon Two",
            ],
            "moderate": [
                "The Vault on Drift Six",
                "Claim Before the Tide",
                "Black Box of the Kestrel",
                "Locked Inside the Drydock",
                "Relic in the Rubble",
                "Race to the Derelict",
            ],
            "complex": [
                "Sunken Vault of the Founders",
                "Final Minute at the Wreck",
                "The Relic That Remembers",
                "Heist in the Breaker Yards",
                "Core Under Falling Sky",
                "Before the Hull Breaks",
            ],
        },
        "locations": [
            "Breaker Yards, Berth 12",
            "Sable Graveyard, Sector C",
            "Foundry Belt, Drydock 9",
            "Hollow Ring, Archive Vault",
            "Cassiopeia Wreck, Cargo Deck",
            "Slag Trench, Orbit Rim",
            "Drift Market Zero, Dockside",
            "Old Meridian, Cryo Chamber",
        ],
        "overviews": {
            "simple": [
                "A sturdy weather camera slipped loose from a survey platform and settled safely inside a calm debris pocket. Your crew needs to grab the unit with a magnetic arm, verify its lens is intact, and return it to the lab.",
                "An empty supply crate accidentally left behind a valuable calibration wrench during last week's move. Flying out to inspect the storage bay and haul it home makes for a crisp recovery errand.",
                "A retired navigation disk sits neatly bolted inside a powered-down harbor barge slated for recycling. Unbolting the disk before the scrap tug arrives keeps the station's historical museum happy.",
            ],
            "moderate": [
                "A pre-war survey ship finally drifted clear of thick dust clouds, exposing a sealed vault holding rare star-charts. Recovering them requires careful bulkhead cutting before rival collectors catch wind of the find.",
                "Three fragile plant-seed canisters remain locked inside an unpowered drydock slowly spinning near rocky debris. Balancing tether tension and battery life will decide how many canisters survive extraction.",
                "A freighter's flight-data core wedged beneath tilted cargo girders just outside a busy moon lane. Lifting the core safely takes smart leverage and calm nerves while minor shifting rumbles through the frame.",
            ],
            "complex": [
                "An ancient alien vault carrying priceless propulsion data is plunging toward a fiery planet entry in under an hour. With rival scavengers jamming comms and aging defense bots patrolling the halls, every tool choice matters.",
                "A shattered research cruiser holds an unstable prototype core alongside the only sealed hard drive explaining why the fleet vanished. Pulling both out triggers a brutal power surge that seals doors behind you.",
                "Deep inside a mine-strewn graveyard sits an unguarded archive rumored to hold lost colony blueprints. Every cut through the armored vault shakes loose falling girders and wakes automated locks guarding the core.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Recover the drifting weather camera intact and return it to orbital dock.",
                "Retrieve the missing calibration kit from the quiet storage bay.",
                "Remove the historical navigation disk before the recycling tug arrives.",
            ],
            "moderate": [
                "Extract the sealed star-chart vault ahead of competing recovery teams.",
                "Detach all three seed canisters safely from the tumbling drydock.",
                "Free the freighter's flight-data core from beneath the jammed cargo girders.",
            ],
            "complex": [
                "Pull the propulsion relic from the vault and escape before planetary burn-up.",
                "Secure both the unstable prototype core and the sealed hard drive despite locking corridors.",
                "Reach the center of the graveyard archive and extract the lost colony blueprints alive.",
            ],
        },
        "secondary_objectives": [
            "Log the serial number of any intact spare engine coils.",
            "Seal loose fuel valves to protect future salvage crews.",
            "Photograph unusual carvings on the outer vault door.",
            "Recover personal keepsakes left behind by the original crew.",
            "Mark dangerous floating cables with bright warning tape.",
            "Verify the recovered container matches the original manifest.",
            "Keep cargo mass balanced for a clean return docking.",
        ],
        "challenges": {
            "simple": [
                "Slow tumble on the floating barge demanding gentle matching speed.",
                "Dusty hatch latches needing a steady wrench turn.",
                "Mild glare reflecting off shiny outer hull plates.",
            ],
            "moderate": [
                "Compromised cargo cables threatening to snap under sudden pulls.",
                "Competitors racing along the same salvage lane for the prize.",
                "Aging hull panels drifting unpredictably past the exit hatch.",
            ],
            "complex": [
                "Live proximity mines and hostile maintenance drones sealing inner bulkheads.",
                "Collapsing gravity decks threatening to crush unbraced extraction rigs.",
                "A ticking atmospheric burn-up leaving minutes to haul heavy loot out.",
            ],
        },
        "twists": {
            "simple": [
                "The missing camera actually kept snapping photos the whole time, capturing a priceless comet pass.",
                "Inside the tool chest lies a friendly thank-you note and fresh coffee coupons from the last shift.",
                "The retired disk plays an upbeat old harbor anthem the moment it snaps onto power.",
            ],
            "moderate": [
                "Half the vault labels were purposely swapped decades ago, placing the real charts behind a plain pantry door.",
                "A rival crew arrives mid-job—only to offer a trade if you help free their jammed shuttle arm first.",
                "Removing the final latch powers up a quiet beacon announcing the wreck still belongs to a living colony.",
            ],
            "complex": [
                "The cargo manifest hid a second sealed pod emitting zero heat—and opening it reveals a surviving witness.",
                "Extracting the core triggers a chain countdown across the entire wreck, blocking the path you cut open on arrival.",
                "The blueprints inside prove the lost colony wasn't destroyed—someone deliberately erased its location from fleet maps.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Deliver the recovered item undamaged to the designated station desk.",
                "Confirm the salvage is properly tagged and stored aboard your vessel.",
            ],
            "moderate": [
                "Bring the intact target vault or canisters safely out of the debris belt ahead of rivals.",
                "Return the verified flight core with intact data logs and safe docking.",
            ],
            "complex": [
                "Escape the crumbling wreck before burn-up or lockdown with the target relic and surviving crew intact.",
                "Deliver the recovered blueprints or core safely while resolving the unexpected ownership or witness dilemma.",
            ],
        },
    },
    "diplomacy-first-contact": {
        "titles": {
            "simple": [
                "First Wave from Orbit",
                "Tea at Neutral Dock",
                "A Friendly Greeting",
                "Clearing the Harbor Line",
                "Sharing the Signal",
                "The Polite Envoy",
            ],
            "moderate": [
                "Water Rights on Opal Nine",
                "Bridge Between Two Flags",
                "Words Lost in Translation",
                "Escort to the Summit",
                "Quiet Terms at Solis",
                "The Third Chair",
            ],
            "complex": [
                "One Minute to Ceasefire",
                "Voices Across the Divide",
                "Treaty Under Fire",
                "The Last Peace Envoy",
                "Standoff at Twin Gates",
                "Fragile First Contact",
            ],
        },
        "locations": [
            "Port Solis, Neutral Lounge",
            "Opal Anchorage, Meeting Ring",
            "Concordia Dock, Hall Four",
            "Twin Gates, Buffer Zone",
            "Highbridge Habitat, Spire East",
            "Veridian Waypoint, Glass Atrium",
            "First Light Station, Outer Bay",
            "Starling Crossing, Arbitration Deck",
        ],
        "overviews": {
            "simple": [
                "A polite cargo guild just requested a brief chat to adjust morning docking turns so ships stop waiting in line. Acting as a calm host and recording both sides' wishes makes this a smooth, welcoming assignment.",
                "An unfamiliar probe answered your greeting with gentle light patterns that repeat in simple pairs. Spending an afternoon trading harmless flashes opens the door to friendly future conversations.",
                "Two neighboring colonies want to swap fresh orchard fruit for spare solar glass without extra customs hassle. Drafting a neat one-page agreement leaves everyone smiling at the dock.",
            ],
            "moderate": [
                "Rival asteroid mining teams disagree over who gets the rich ice vein floating along a shared boundary. Your crew must guide a fair discussion, catch subtle phrasing glitches, and keep tempers cool before ships lock engines.",
                "A cautious alien ship paused politely at the rim of the system, replying only with musical chords instead of words. Building a simple shared vocabulary demands patience, empathy, and creative problem-solving.",
                "An escort mission brings a skeptical colony envoy to a neutral station where rumor mills threaten to derail talks early. Checking facts quietly and maintaining transparent rules keeps negotiations alive.",
            ],
            "complex": [
                "Two heavily armed fleets sit nose-to-nose across a narrow buffer zone after an unexplained border blast. With rogue factions jamming talks and a mobilization countdown ticking, your crew has one chance to prove innocence and seal a truce.",
                "First contact with an ancient drifting civilization stalls when a hidden idiom turns a warm greeting into what sounds like a demand. Bridging two radically different minds while preventing panic back home takes courage and clarity.",
                "A peace summit falls under lock-down after a leaked draft treaty sparks anger across three habitats simultaneously. Navigating back-channel offers, saboteurs, and public distrust will decide whether the sector chooses peace or conflict.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Host both harbor leads and agree on a fair morning docking schedule.",
                "Reply to the friendly probe's light pattern and log a stable greeting loop.",
                "Draft a simple trade exchange covering fruit crates and solar glass.",
            ],
            "moderate": [
                "Broker a clear water-sharing pact accepted by both mining guilds.",
                "Build a working starter dictionary to exchange basic safe greetings with the alien crew.",
                "Escort the envoy safely into talks and keep both sides committed to the meeting.",
            ],
            "complex": [
                "Deliver verified proof behind the border blast and halt fleet mobilization before fire begins.",
                "Resolve the dangerous translation clash and establish a trusted peaceful channel.",
                "Expose the summit saboteur and secure a signed truce across all three habitats.",
            ],
        },
        "secondary_objectives": [
            "Record respectful cultural notes for future diplomatic crews.",
            "Double-check translation buffers for ambiguous polite words.",
            "Prepare neutral meeting seating that avoids favoring either side.",
            "Share clear public summaries so rumors stay calm outside.",
            "Verify every escort ship keeps weapons powered down in the zone.",
            "Preserve raw unedited audio of the historic first greeting.",
            "Set up a direct emergency hotline for follow-up talks.",
        ],
        "challenges": {
            "simple": [
                "Tight shuttle arrival windows requiring neat timekeeping.",
                "Mild formalities where greeting order keeps hosts happy.",
                "A slow translation screen needing patient pausing between sentences.",
            ],
            "moderate": [
                "Deep mistrust fueled by old, unresolved border stories.",
                "Conflicting schedule demands pulling delegations into tense side rooms.",
                "Unintentional tone slips caused by rigid machine translation.",
            ],
            "complex": [
                "Armed escorts locking targets directly outside the summit windows.",
                "Covert saboteurs feeding forged messages to trigger an instant walkout.",
                "Sector-wide countdowns demanding agreement before hardliners seize command.",
            ],
        },
        "twists": {
            "simple": [
                "Both harbor captains realize they attended the same pilot school and quickly swap warm stories over tea.",
                "The gentle light patterns turn out to mimic the cheerful beat of your ship's engine hum.",
                "A tiny bonus gift of spiced orchard jam seals the trade pact faster than any signature.",
            ],
            "moderate": [
                "A junior delegate quietly pulls you aside to share a practical compromise the lead negotiators haven't noticed yet.",
                "The alien ship wasn't asking for fuel—it was politely offering warning notes about a passing dust storm.",
                "One party accidentally brought an older draft of the map, explaining half the angry shouting in seconds.",
            ],
            "complex": [
                "A leaked internal memo proves a third faction staged the border incident specifically to profit from rising conflict.",
                "Both fleets demand control of the neutral dock during talks, threatening your crew's own safe exit.",
                "The alien envoy reveals they have been quietly watching humanity for generations—and today's choice sets the next century's terms.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Confirm both groups agree cheerfully on the new schedule or greeting exchange.",
                "Log the finished notes cleanly with station records.",
            ],
            "moderate": [
                "Deliver a mutually signed agreement or verified starter translation dictionary.",
                "Keep both delegations calm, safe, and committed to follow-up meetings.",
            ],
            "complex": [
                "Prevent open conflict, expose any hidden sabotage, and depart with an active truce or historic peace channel established.",
                "Resolve the standoff cleanly before fleet mobilization timers expire.",
            ],
        },
    },
    "scientific-discovery": {
        "titles": {
            "simple": [
                "Glow Inside the Tide Pool",
                "Testing the Quiet Lens",
                "Cloud Samples Above Tala",
                "Notes from the Glass Moss",
                "The Gentle Gravity Bump",
                "First Reading of Dawn",
            ],
            "moderate": [
                "Pulse of the Living Crystal",
                "Mirror Fog at Station Eight",
                "The Singing Ice Core",
                "Experiment Seven Drift",
                "Seeds in Zero Light",
                "Patterns in the Aurora",
            ],
            "complex": [
                "Paradox at the Event Rim",
                "When the Specimen Learned",
                "Collapse of Field Nine",
                "Starlight That Ages Backwards",
                "The Unbound Anomaly",
                "Breakthrough on the Brink",
            ],
        },
        "locations": [
            "Tala-4, Tidal Bio-Dome",
            "Station Eight, Research Ring",
            "Aurora Well, Upper Atmosphere",
            "Kepler Lab, Deep Orbit",
            "Glass Moss Canyon, Outpost 3",
            "Helix Array, Sensor Deck",
            "Boreal Core, Ice Cavern",
            "Horizon Spire, Zero-G Lab",
        ],
        "overviews": {
            "simple": [
                "A harmless patch of moon moss glows faint violet every time a shuttle door slides open. Your science crew gets to run gentle light tests, gather tiny leaf clippings, and log what makes the plants shine.",
                "High-altitude balloons spotted playful silver clouds drifting smoothly against the wind. Collecting a neat sample jar and recording air pressure makes for a crisp afternoon study.",
                "A new telescope lens just resolved clear rings around a nearby dwarf star. Taking a steady sequence of calibration shots will help researchers sharpen maps across the sector.",
            ],
            "moderate": [
                "Drilled ice cores from an ocean moon hum softly whenever warm lab lamps flicker nearby. Safely testing how the trapped crystals react to temperature changes could unlock a clean new power source.",
                "An experimental sensor buoy started measuring tiny bends in light inside a quiet patch of space. Recreating the reading while managing scarce coolant keeps your crew juggling curiosity and caution.",
                "Deep-space moss brought aboard began growing geometric bridges across empty petri dishes overnight. Deciding whether to isolate, nurture, or study the growth puts every team member on alert.",
            ],
            "complex": [
                "An unstable energy bubble born inside a prototype jump-ring is bending time around the lab deck, aging spare plants twice as fast as living crew. Shutting it down prematurely loses decades of breakthroughs; letting it run risks swallowing the ring.",
                "A captured deep-space organism quietly reorganized the lab's radio wires into a complex pulsing lattice overnight. With quarantine seals weakening and power dwindling, your crew must decode its intent before total containment failure.",
                "Instruments peering into a newborn star reveal pockets of light moving strangely backward along the sensor curve. Capturing decisive proof means flying dangerously close to the magnetic storm edge before the flare closes forever.",
            ],
        },
        "primary_objectives": {
            "simple": [
                "Run harmless light tests on the glowing moss and record its reaction time.",
                "Gather clean upper-cloud samples and log atmospheric readings.",
                "Complete a full set of sharp calibration photos with the new telescope lens.",
            ],
            "moderate": [
                "Measure how the singing ice crystals respond to controlled warming without cracking the sample.",
                "Trace the pocket bending light around the buoy and confirm it is repeatable.",
                "Contain the fast-growing moss cleanly while documenting its branching pattern.",
            ],
            "complex": [
                "Stabilize the unstable jump-ring bubble long enough to secure critical data without losing the lab.",
                "Safely isolate the wire-weaving organism and determine whether it is communicating or escaping.",
                "Capture verified proof of the backward starlight anomaly before the magnetic storm seals the window.",
            ],
        },
        "secondary_objectives": [
            "Store duplicate readings on an offline backup drive.",
            "Keep clean baseline control jars untouched for fair comparison.",
            "Photograph surprising color shifts under low light.",
            "Track crew sleep and stress logs during long observation shifts.",
            "Seal waste vials properly before departing the lab.",
            "Check neighboring instruments for unexpected interference.",
            "Draft a plain-language summary for non-scientist planners.",
        ],
        "challenges": {
            "simple": [
                "Delicate glass slides requiring steady hands in low gravity.",
                "Gentle glare drifting across the viewing dome.",
                "Strict labeling rules so samples never get mixed up.",
            ],
            "moderate": [
                "Rapid temperature shifts threatening fragile crystal specimens.",
                "Limited coolant capacity restricting how long scanners stay active.",
                "Unexpected static waves scrambling wireless lab displays.",
            ],
            "complex": [
                "Time-distorting bursts aging hardware and breaking standard safety timers.",
                "Weakening quarantine seals forcing constant manual overrides.",
                "Violent magnetic surges hammering navigation shields during peak sampling.",
            ],
        },
        "twists": {
            "simple": [
                "The moss doesn't just react to light—it dims politely like a nightlight when the room falls quiet.",
                "The silver clouds turn out to carry harmless sparkling grains of salt swept up from ancient dry lakes.",
                "One calibration photo accidentally catches a friendly new comet swinging into view.",
            ],
            "moderate": [
                "The singing crystals fall silent whenever the ship's hum stops, suggesting they tune themselves to steady rhythm.",
                "The light-bending bubble doubles gently to match the exact shape of the lab's coffee mug.",
                "Backups reveal the unusual moss only spreads toward unused metal bolts, cleanly repairing tiny hairline cracks.",
            ],
            "complex": [
                "The organism wasn't trying to escape—its woven radio lattice just sent a clean warning about an approaching solar blast.",
                "Saving the full breakthrough dataset requires venting the ring's outer lab wing, permanently abandoning expensive hardware.",
                "Telemetry reveals the anomaly isn't natural at all: something far older left it behind as a measurable test.",
            ],
        },
        "success_criteria": {
            "simple": [
                "Deliver clean samples and complete observation notes to the research desk.",
                "Confirm the new instrument calibration holds steady across three test shots.",
            ],
            "moderate": [
                "Preserve the intact specimen alongside repeatable measurements verified on backup drives.",
                "Complete the controlled test safely without damaging lab containment.",
            ],
            "complex": [
                "Extract verified breakthrough data, stabilize or safely seal the anomaly, and exit the lab with the crew unharmed.",
                "Resolve the containment dilemma cleanly while securing decisive scientific proof.",
            ],
        },
    },
}

class_name Tricks
## Trickliste. Richtungsindex: 0 neutral, 1 hoch, 2 hoch-rechts, 3 rechts, 4 runter-rechts, 5 runter, 6 runter-links, 7 links, 8 hoch-links
## Flip: [Name, Punkte, Dauer, Drehungen um Längsachse, Drehungen um Hochachse, Drehung um Querachse]
const FLIP := [
	["Kickflip", 200, .46, 1, 0, 0], ["Impossible", 350, .56, 0, 0, 1], ["Inward Heelflip", 400, .56, -1, .5, 0], ["Heelflip", 200, .46, -1, 0, 0],
	["Varial Heelflip", 350, .54, -1, -.5, 0], ["Pop Shove-It", 150, .42, 0, .5, 0], ["Varial Kickflip", 350, .54, 1, .5, 0], ["Kickflip", 200, .46, 1, 0, 0], ["Hardflip", 400, .56, 1, -.5, 0]]
## Zweiter Druck auf die Fliptaste während des Tricks
const DOUBLE := {"Kickflip": ["Double Kickflip", 500, .30, 1, 0, 0], "Heelflip": ["Double Heelflip", 500, .30, -1, 0, 0], "Pop Shove-It": ["360 Shove-It", 400, .28, 0, .5, 0], "Varial Kickflip": ["360 Flip", 700, .30, 0, .5, 0]}
## Grab: [Name, Punkte, Hand (0 hinten, 1 vorne), Griff längs, Griff quer (+ = Zehen), Board-Nicken, Board-Rollen, Körperhaltung]
const GRAB := [
	["Indy", 300, 0, .02, .1, .1, .15], ["Nosegrab", 300, 1, -.40, .0, -.35, .0], ["Crossbone", 400, 0, .30, -.1, .3, -.25], ["Indy", 300, 0, .02, .1, .1, .15],
	["Stalefish", 350, 0, .1, -.1, .1, -.3], ["Tailgrab", 300, 0, .40, .0, .4, .0], ["Method", 400, 1, .0, -.1, -.1, -.7], ["Melon", 300, 1, -.05, -.1, -.2, -.25], ["Madonna", 450, 1, -.38, .05, -.5, .3]]
## Grind: [Name, Punkte, Board-Gierwinkel, Nicken]
const GRIND := [
	["50-50", 100, 0.0, 0.0], ["Nosegrind", 150, 0.0, -.28], ["Crooked", 225, .38, -.26], ["Noseslide", 150, 1.57, 0.0],
	["Smith", 225, .30, .24], ["5-0", 150, 0.0, .28], ["Feeble", 225, -.30, .20], ["Tailslide", 150, -1.57, 0.0], ["Overcrook", 225, -.38, -.26]]
const LIP := ["Axle Stall", "Nose Stall", "Nose Stall", "Rock to Fakie", "Tail Stall", "Tail Stall", "Tail Stall", "Blunt to Fakie", "Nose Stall"]
## Specials: Eingabefolge (Richtungen) + Taste
const SPECIAL := [
	{keys = [3, 5], btn = "grab", name = "The 900", pts = 5000, dur = .92, kind = "spin"},
	{keys = [1, 5], btn = "grab", name = "Backflip Indy", pts = 4000, dur = .85, kind = "backflip"},
	{keys = [7, 3], btn = "flip", name = "Triple Kickflip", pts = 3200, dur = .70, kind = "flip3"},
	{keys = [5, 1], btn = "flip", name = "Kickflip McTwist", pts = 4200, dur = .88, kind = "mctwist"},
	{keys = [7, 5], btn = "grind", name = "Depot Darkslide", pts = 1200, dur = 0.0, kind = "dark"}]

# ================================================================ Snowboard: der ganze Körper dreht sich mit, die Füße bleiben in der Bindung
## [Name, Punkte, Dauer je Drehung, Achse (x quer, y hoch, z längs), Drehungen]
const S_FLIP := [
	["Backflip", 400, .84, Vector3(1, 0, 0), 1], ["Frontflip", 400, .84, Vector3(-1, 0, 0), 1], ["Misty Flip", 600, .90, Vector3(-.80, .60, 0), 1], ["Barrel Roll", 500, .82, Vector3(0, 0, -1), 1],
	["Cork 720", 800, .60, Vector3(.46, .86, .22), 2], ["Wildcat", 450, .84, Vector3(.93, 0, .36), 1], ["Rodeo", 600, .90, Vector3(.80, .60, 0), 1], ["Lincoln Loop", 500, .82, Vector3(0, 0, 1), 1], ["Underflip", 650, .90, Vector3(.70, -.62, .35), 1]]
## Noch einmal gedrückt: eine Drehung mehr
const S_MORE := {"Backflip": ["Double Backflip", 900], "Double Backflip": ["Triple Backflip", 1800], "Frontflip": ["Double Frontflip", 900], "Double Frontflip": ["Triple Frontflip", 1800], "Misty Flip": ["Double Misty", 1200], "Barrel Roll": ["Double Barrel Roll", 1000], "Cork 720": ["Cork 1080", 1500], "Cork 1080": ["Cork 1440", 2600], "Wildcat": ["Supercat", 1000], "Rodeo": ["Double Rodeo", 1200], "Lincoln Loop": ["Double Lincoln", 1000], "Underflip": ["Double Underflip", 1250]}
const S_GRAB := [
	["Indy", 300, 0, .02, .1, .1, .15], ["Nosegrab", 300, 1, -.52, .0, -.35, .0], ["Crail", 400, 0, -.40, .08, -.25, .12], ["Indy", 300, 0, .02, .1, .1, .15],
	["Stalefish", 350, 0, .05, -.1, .1, -.3], ["Tailgrab", 300, 0, .52, .0, .4, .0], ["Method", 400, 1, .0, -.1, -.1, -.7], ["Melon", 300, 1, -.05, -.1, -.2, -.25], ["Japan Air", 450, 1, -.10, .10, -.25, -.55]]
const S_GRIND := [
	["50-50", 100, 0.0, 0.0], ["Nosepress", 175, 0.0, -.20], ["Noseblunt", 250, 1.35, -.16], ["Boardslide", 175, 1.57, 0.0],
	["Tailblunt", 250, -1.35, .16], ["Tailpress", 175, 0.0, .20], ["Zeach", 225, -.40, .12], ["Lipslide", 200, -1.57, 0.0], ["Smith Press", 225, .40, -.12]]
const S_LIP := ["Hand Plant", "Nose Stall", "Nose Stall", "Lip Stall", "Tail Stall", "Tail Stall", "Tail Stall", "Rock to Fakie", "Nose Stall"]
const S_SPECIAL := [
	{keys = [3, 5], btn = "grab", name = "1080 Method", pts = 5000, dur = .95, kind = "spin"},
	{keys = [1, 5], btn = "grab", name = "Yeti Rocket", pts = 4000, dur = .85, kind = "snow", axis = Vector3(1, 0, 0), turns = 1},
	{keys = [7, 3], btn = "flip", name = "Triple Cork 1440", pts = 6000, dur = 1.35, kind = "snow", axis = Vector3(.50, .82, .28), turns = 3},
	{keys = [5, 1], btn = "flip", name = "Lawinensalto", pts = 4500, dur = 1.10, kind = "snow", axis = Vector3(1, .15, 0), turns = 2},
	{keys = [7, 5], btn = "grind", name = "Gletscherschliff", pts = 1200, dur = 0.0, kind = "dark"}]

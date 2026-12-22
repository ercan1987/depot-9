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

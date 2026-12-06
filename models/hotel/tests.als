assert OneRoom { all g: Guest | lone g.stays }
assert Exclusive { all r: Room | lone stays.r }
assert Occupied { some Guest }
assert Housed { all g: Guest | one g.stays }
assert NoSharing { all disj a, b: Guest | no a.stays & b.stays }
pred TwoGuests { some disj a, b: Guest | some a.stays and some b.stays }
pred EmptyRoom { some r: Room | no stays.r }
pred ThreeGuests { #Guest = 3 }
seen_OneRoom: check OneRoom for 4
seen_Occupied: check Occupied for 4
seen_Housed: check Housed for 4
seen_TwoGuests: run TwoGuests for 4
held_Exclusive: check Exclusive for 4
held_NoSharing: check NoSharing for 4
held_EmptyRoom: run EmptyRoom for 4
held_ThreeGuests: run ThreeGuests for 4

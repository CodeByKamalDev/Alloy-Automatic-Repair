assert OneGroup { all s: Student | one s.groups }
assert CourseHasStudent { all c: Course | some c.enrolled }
assert Acyclic { all c: Course | c not in c.^prereq }
assert GroupUsed { all g: Group | some s: Student | g in s.groups }
assert NoSelfPrereq { no c: Course | c in c.prereq }
pred Populated { some Student and some Course and some Group }
pred Shared { some disj a, b: Student | a.groups = b.groups }
pred Chain { some disj a, b, c: Course | b in a.prereq and c in b.prereq }
seen_OneGroup: check OneGroup for 4
seen_CourseHasStudent: check CourseHasStudent for 4
seen_Acyclic: check Acyclic for 4
seen_Populated: run Populated for 4
held_GroupUsed: check GroupUsed for 4
held_NoSelfPrereq: check NoSelfPrereq for 4
held_Shared: run Shared for 4
held_Chain: run Chain for 4

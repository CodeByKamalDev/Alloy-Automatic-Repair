sig Group {}
sig Student { groups: set Group }
sig Course { enrolled: set Student, prereq: set Course }

fact MembershipRule {
  all s: Student | one s.groups
}

fact EnrollRule {
  some c: Course | some c.enrolled
}

fact NoCyclePrereq {
  no c: Course | c in c.^prereq
}

fact GroupsUsed {
  all g: Group | some groups.g
}

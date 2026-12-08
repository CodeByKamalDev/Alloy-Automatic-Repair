sig Group {}
sig Student { groups: set Group }
sig Course { enrolled: set Student, prereq: set Course }

fact MembershipRule {
  all s: Student | one s.groups
}

fact EnrollRule {
  all c: Course | some c.enrolled
}

fact NoCyclePrereq {
  some c: Course | c in c.^prereq
}

fact GroupsUsed {
  all g: Group | no groups.g
}

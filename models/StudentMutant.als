
sig Student {
    group: set Group
}

sig Group {}

assert EveryStudentHasOneGroup {
    all s: Student | one s.group
}

run {} for exactly 3 Student, exactly 2 Group

check EveryStudentHasOneGroup
  for exactly 3 Student, exactly 2 Group

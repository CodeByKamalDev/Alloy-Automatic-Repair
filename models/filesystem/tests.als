assert RootHasNoParent { no Root.parent }
assert HasParent { all o: Obj - Root | one o.parent }
assert NoCycle { all d: Dir | d not in d.^parent }
assert ReachesRoot { all o: Obj | o = Root or Root in o.^parent }
assert RootIsOnlyTop { all o: Obj | no o.parent implies o = Root }
pred HasFile { some File }
pred Nested { some d: Dir - Root | d.parent != Root }
pred Siblings { some disj a, b: Obj | a.parent = b.parent }
seen_RootHasNoParent: check RootHasNoParent for 4
seen_HasParent: check HasParent for 4
seen_NoCycle: check NoCycle for 4
seen_HasFile: run HasFile for 4
held_ReachesRoot: check ReachesRoot for 4
held_RootIsOnlyTop: check RootIsOnlyTop for 4
held_Nested: run Nested for 4
held_Siblings: run Siblings for 4

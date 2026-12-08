pred t1 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and Node<:adj = tAtom0->tAtom1 + tAtom1->tAtom0 + tAtom1->tAtom1 }
assert Not_t1 { not t1 }
pred t11 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and Node<:adj = tAtom0->tAtom0 + tAtom0->tAtom1 + tAtom1->tAtom0 }
assert Not_t11 { not t11 }
pred t6 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and Node<:adj = tAtom0->tAtom0 + tAtom0->tAtom1 + tAtom1->tAtom0 + tAtom1->tAtom1 }
assert Not_t6 { not t6 }
pred t7 { some disj tAtom0, tAtom1, tAtom2 : Node | Node = tAtom0 + tAtom1 + tAtom2 and Node<:adj = tAtom0->tAtom0 + tAtom0->tAtom1 + tAtom0->tAtom2 + tAtom1->tAtom0 + tAtom1->tAtom1 + tAtom1->tAtom2 + tAtom2->tAtom0 + tAtom2->tAtom1 + tAtom2->tAtom2 }
assert Not_t7 { not t7 }
pred t9 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and no Node<:adj }
assert Not_t9 { not t9 }
pred t0 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and Node<:adj = tAtom0->tAtom1 + tAtom1->tAtom1 }
assert Not_t0 { not t0 }
pred t10 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and Node<:adj = tAtom0->tAtom0 + tAtom0->tAtom1 }
assert Not_t10 { not t10 }
pred t2 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and Node<:adj = tAtom0->tAtom1 + tAtom1->tAtom0 }
assert Not_t2 { not t2 }
pred t3 { some disj tAtom0, tAtom1 : Node | Node = tAtom0 + tAtom1 and Node<:adj = tAtom0->tAtom0 + tAtom1->tAtom1 }
assert Not_t3 { not t3 }
pred t4 { some tAtom0 : Node | Node = tAtom0 and Node<:adj = tAtom0->tAtom0 }
assert Not_t4 { not t4 }
pred t5 { no Node and no Node<:adj }
assert Not_t5 { not t5 }
pred t8 { some tAtom0 : Node | Node = tAtom0 and no Node<:adj }
assert Not_t8 { not t8 }
seen_t1: check Not_t1 for 3
seen_t11: check Not_t11 for 3
seen_t6: run t6 for 3
seen_t7: run t7 for 3
seen_t9: check Not_t9 for 3
held_t0: check Not_t0 for 3
held_t10: check Not_t10 for 3
held_t2: check Not_t2 for 3
held_t3: check Not_t3 for 3
held_t4: run t4 for 3
held_t5: run t5 for 3
held_t8: check Not_t8 for 3

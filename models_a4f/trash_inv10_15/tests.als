pred t0 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom1 + tAtom1->tAtom1 + tAtom2->tAtom0 }
assert Not_t0 { not t0 }
pred t4 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom2 + tAtom1->tAtom0 + tAtom1->tAtom1 + tAtom1->tAtom2 }
assert Not_t4 { not t4 }
pred t7 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom1 + tAtom1->tAtom1 + tAtom1->tAtom2 + tAtom2->tAtom0 + tAtom2->tAtom1 }
assert Not_t7 { not t7 }
pred t8 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom1 + tAtom1->tAtom1 + tAtom1->tAtom2 + tAtom2->tAtom0 }
assert Not_t8 { not t8 }
pred t1 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom2 + tAtom1->tAtom0 + tAtom1->tAtom1 }
assert Not_t1 { not t1 }
pred t2 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom2 + tAtom1->tAtom0 + tAtom2->tAtom2 }
assert Not_t2 { not t2 }
pred t3 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom0 + tAtom0->tAtom2 + tAtom1->tAtom0 + tAtom1->tAtom1 }
assert Not_t3 { not t3 }
pred t5 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom1 + tAtom1->tAtom0 + tAtom2->tAtom1 + tAtom2->tAtom2 }
assert Not_t5 { not t5 }
pred t6 { some disj tAtom0, tAtom1 : Protected, tAtom2 : Trash | File = tAtom0 + tAtom1 + tAtom2 and Protected = tAtom0 + tAtom1 and Trash = tAtom2 and File<:link = tAtom0->tAtom2 + tAtom1->tAtom0 + tAtom1->tAtom1 + tAtom2->tAtom1 }
assert Not_t6 { not t6 }
seen_t0: check Not_t0 for 3
seen_t4: run t4 for 3
seen_t7: check Not_t7 for 3
seen_t8: check Not_t8 for 3
held_t1: run t1 for 3
held_t2: run t2 for 3
held_t3: run t3 for 3
held_t5: check Not_t5 for 3
held_t6: check Not_t6 for 3

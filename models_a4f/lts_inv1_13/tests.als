pred t0 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 + tAtom4->tAtom1->tAtom4 + tAtom4->tAtom2->tAtom3 + tAtom4->tAtom2->tAtom4 }
assert Not_t0 { not t0 }
pred t10 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and no Init and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom0->tAtom4 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom1->tAtom4 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 }
assert Not_t10 { not t10 }
pred t4 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom4 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 }
assert Not_t4 { not t4 }
pred t6 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom1->tAtom3 + tAtom4->tAtom2->tAtom3 }
assert Not_t6 { not t6 }
pred t8 { some tAtom0 : Event, tAtom1 : State | Event = tAtom0 and Init = tAtom1 and State = tAtom1 and no State<:trans }
assert Not_t8 { not t8 }
pred t1 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom0->tAtom4 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom1->tAtom4 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 }
assert Not_t1 { not t1 }
pred t2 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and no Init and State = tAtom3 + tAtom4 and State<:trans = tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 + tAtom4->tAtom1->tAtom4 + tAtom4->tAtom2->tAtom3 + tAtom4->tAtom2->tAtom4 }
assert Not_t2 { not t2 }
pred t3 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom3 + tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 + tAtom4->tAtom1->tAtom4 + tAtom4->tAtom2->tAtom3 + tAtom4->tAtom2->tAtom4 }
assert Not_t3 { not t3 }
pred t5 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom1->tAtom3 }
assert Not_t5 { not t5 }
pred t7 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 }
assert Not_t7 { not t7 }
pred t9 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom3 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom0->tAtom4 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom1->tAtom4 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 }
assert Not_t9 { not t9 }
seen_t0: check Not_t0 for 3
seen_t10: check Not_t10 for 3
seen_t4: run t4 for 3
seen_t6: run t6 for 3
seen_t8: check Not_t8 for 3
held_t1: check Not_t1 for 3
held_t2: check Not_t2 for 3
held_t3: check Not_t3 for 3
held_t5: run t5 for 3
held_t7: run t7 for 3
held_t9: check Not_t9 for 3

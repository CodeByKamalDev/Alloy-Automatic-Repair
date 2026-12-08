pred t1 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom1->tAtom3 }
assert Not_t1 { not t1 }
pred t4 { some disj tAtom0, tAtom1, tAtom2 : Event, tAtom3 : State | Event = tAtom0 + tAtom1 + tAtom2 and no Init and State = tAtom3 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 }
assert Not_t4 { not t4 }
pred t7 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and no Init and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 }
assert Not_t7 { not t7 }
pred t0 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom4 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 }
assert Not_t0 { not t0 }
pred t2 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom0->tAtom3 + tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom1->tAtom3 + tAtom4->tAtom2->tAtom3 }
assert Not_t2 { not t2 }
pred t3 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 }
assert Not_t3 { not t3 }
pred t5 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom3 + tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 }
assert Not_t5 { not t5 }
pred t6 { some disj tAtom0, tAtom1, tAtom2 : Event, disj tAtom3, tAtom4 : State | Event = tAtom0 + tAtom1 + tAtom2 and Init = tAtom3 + tAtom4 and State = tAtom3 + tAtom4 and State<:trans = tAtom3->tAtom1->tAtom3 + tAtom3->tAtom2->tAtom3 + tAtom3->tAtom2->tAtom4 + tAtom4->tAtom0->tAtom3 + tAtom4->tAtom0->tAtom4 + tAtom4->tAtom1->tAtom3 + tAtom4->tAtom2->tAtom3 }
assert Not_t6 { not t6 }
seen_t1: run t1 for 3
seen_t4: check Not_t4 for 3
seen_t7: check Not_t7 for 3
held_t0: run t0 for 3
held_t2: run t2 for 3
held_t3: run t3 for 3
held_t5: check Not_t5 for 3
held_t6: check Not_t6 for 3

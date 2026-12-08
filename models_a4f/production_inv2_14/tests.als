pred t10 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, disj tAtom6, tAtom7 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 and Component<:cposition = tAtom0->tAtom3 + tAtom1->tAtom4 and Component<:parts = tAtom0->tAtom5 + tAtom0->tAtom0 + tAtom0->tAtom1 + tAtom1->tAtom0 and Robot<:rposition = tAtom6->tAtom3 + tAtom7->tAtom2 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t10 { not t10 }
pred t3 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, disj tAtom6, tAtom7, tAtom8 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 + tAtom8 and Component<:cposition = tAtom0->tAtom4 + tAtom1->tAtom3 and Component<:parts = tAtom0->tAtom5 + tAtom0->tAtom1 + tAtom1->tAtom0 and Robot<:rposition = tAtom6->tAtom4 + tAtom7->tAtom3 + tAtom8->tAtom2 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t3 { not t3 }
pred t5 { some tAtom0 : Component, disj tAtom1, tAtom2, tAtom3 : Position, tAtom4 : Product, tAtom5 : Resource, disj tAtom6, tAtom7 : Robot | Component = tAtom0 and Position = tAtom1 + tAtom2 + tAtom3 and Product = tAtom4 + tAtom5 + tAtom0 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 and Component<:cposition = tAtom0->tAtom3 and Component<:parts = tAtom0->tAtom4 and Robot<:rposition = tAtom6->tAtom2 + tAtom7->tAtom1 and ordering/first = tAtom1 and ordering/next = tAtom1->tAtom2 + tAtom2->tAtom3 }
assert Not_t5 { not t5 }
pred t6 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, disj tAtom6, tAtom7 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 and Component<:cposition = tAtom0->tAtom3 + tAtom1->tAtom4 and Component<:parts = tAtom1->tAtom5 and Robot<:rposition = tAtom6->tAtom3 + tAtom7->tAtom2 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t6 { not t6 }
pred t8 { some tAtom0 : Component, disj tAtom1, tAtom2, tAtom3 : Position, tAtom4 : Resource, disj tAtom5, tAtom6 : Robot | Component = tAtom0 and Position = tAtom1 + tAtom2 + tAtom3 and Product = tAtom4 + tAtom0 and Resource = tAtom4 and Robot = tAtom5 + tAtom6 and Component<:cposition = tAtom0->tAtom1 and Component<:parts = tAtom0->tAtom0 and Robot<:rposition = tAtom5->tAtom2 + tAtom6->tAtom1 and ordering/first = tAtom1 and ordering/next = tAtom1->tAtom2 + tAtom2->tAtom3 }
assert Not_t8 { not t8 }
pred t0 { some disj tAtom0, tAtom1, tAtom2 : Component, disj tAtom3, tAtom4, tAtom5 : Position, tAtom6 : Robot | Component = tAtom0 + tAtom1 + tAtom2 and Position = tAtom3 + tAtom4 + tAtom5 and Product = tAtom0 + tAtom1 + tAtom2 and no Resource and Robot = tAtom6 and Component<:cposition = tAtom0->tAtom5 + tAtom1->tAtom3 + tAtom2->tAtom4 and Component<:parts = tAtom0->tAtom1 + tAtom1->tAtom0 and Robot<:rposition = tAtom6->tAtom3 and ordering/first = tAtom3 and ordering/next = tAtom3->tAtom4 + tAtom4->tAtom5 }
assert Not_t0 { not t0 }
pred t1 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, disj tAtom6, tAtom7 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 and Component<:cposition = tAtom0->tAtom4 + tAtom1->tAtom3 and Component<:parts = tAtom0->tAtom5 + tAtom0->tAtom1 + tAtom1->tAtom0 and Robot<:rposition = tAtom6->tAtom3 + tAtom7->tAtom2 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t1 { not t1 }
pred t11 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, disj tAtom6, tAtom7 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 and Component<:cposition = tAtom0->tAtom4 + tAtom1->tAtom3 and Component<:parts = tAtom0->tAtom5 + tAtom0->tAtom0 + tAtom0->tAtom1 + tAtom1->tAtom0 and Robot<:rposition = tAtom6->tAtom3 + tAtom7->tAtom2 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t11 { not t11 }
pred t2 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, disj tAtom6, tAtom7, tAtom8 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 + tAtom8 and Component<:cposition = tAtom0->tAtom4 + tAtom1->tAtom3 and Component<:parts = tAtom0->tAtom5 + tAtom0->tAtom1 + tAtom1->tAtom0 and Robot<:rposition = tAtom6->tAtom3 + tAtom7->tAtom3 + tAtom8->tAtom2 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t2 { not t2 }
pred t4 { some tAtom0 : Component, disj tAtom1, tAtom2, tAtom3 : Position, tAtom4 : Resource, disj tAtom5, tAtom6 : Robot | Component = tAtom0 and Position = tAtom1 + tAtom2 + tAtom3 and Product = tAtom4 + tAtom0 and Resource = tAtom4 and Robot = tAtom5 + tAtom6 and Component<:cposition = tAtom0->tAtom1 and no Component<:parts and Robot<:rposition = tAtom5->tAtom2 + tAtom6->tAtom1 and ordering/first = tAtom1 and ordering/next = tAtom1->tAtom2 + tAtom2->tAtom3 }
assert Not_t4 { not t4 }
pred t7 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, disj tAtom6, tAtom7 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 + tAtom7 and Component<:cposition = tAtom0->tAtom4 + tAtom1->tAtom3 and Component<:parts = tAtom0->tAtom5 + tAtom0->tAtom1 and Robot<:rposition = tAtom6->tAtom3 + tAtom7->tAtom2 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t7 { not t7 }
pred t9 { some disj tAtom0, tAtom1 : Component, disj tAtom2, tAtom3, tAtom4 : Position, tAtom5 : Resource, tAtom6 : Robot | Component = tAtom0 + tAtom1 and Position = tAtom2 + tAtom3 + tAtom4 and Product = tAtom5 + tAtom0 + tAtom1 and Resource = tAtom5 and Robot = tAtom6 and Component<:cposition = tAtom0->tAtom4 + tAtom1->tAtom3 and Component<:parts = tAtom0->tAtom5 + tAtom0->tAtom0 + tAtom0->tAtom1 + tAtom1->tAtom0 and Robot<:rposition = tAtom6->tAtom3 and ordering/first = tAtom2 and ordering/next = tAtom2->tAtom3 + tAtom3->tAtom4 }
assert Not_t9 { not t9 }
seen_t10: check Not_t10 for 3
seen_t3: check Not_t3 for 3
seen_t5: run t5 for 3
seen_t6: run t6 for 3
seen_t8: check Not_t8 for 3
held_t0: check Not_t0 for 3
held_t1: check Not_t1 for 3
held_t11: check Not_t11 for 3
held_t2: check Not_t2 for 3
held_t4: run t4 for 3
held_t7: run t7 for 3
held_t9: check Not_t9 for 3

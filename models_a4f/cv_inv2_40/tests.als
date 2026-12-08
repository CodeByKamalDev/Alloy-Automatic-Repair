pred t11 { some disj tAtom0, tAtom1 : Id, disj tAtom2, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and no Institution and Source = tAtom2 + tAtom3 and User = tAtom2 + tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom2->tAtom4 + tAtom2->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom2->tAtom4 + tAtom2->tAtom5 + tAtom2->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom0 + tAtom6->tAtom1 and Work<:source = tAtom4->tAtom2 + tAtom5->tAtom2 + tAtom6->tAtom2 }
assert Not_t11 { not t11 }
pred t2 { some tAtom0 : Id, tAtom1 : User, disj tAtom2, tAtom3, tAtom4 : Work | Id = tAtom0 and no Institution and Source = tAtom1 and User = tAtom1 and Work = tAtom2 + tAtom3 + tAtom4 and User<:profile = tAtom1->tAtom2 + tAtom1->tAtom3 + tAtom1->tAtom4 and User<:visible = tAtom1->tAtom2 + tAtom1->tAtom3 + tAtom1->tAtom4 and Work<:ids = tAtom2->tAtom0 + tAtom3->tAtom0 + tAtom4->tAtom0 and Work<:source = tAtom2->tAtom1 + tAtom3->tAtom1 + tAtom4->tAtom1 }
assert Not_t2 { not t2 }
pred t5 { some disj tAtom0, tAtom1 : Id, tAtom2 : Institution, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and Institution = tAtom2 and Source = tAtom3 + tAtom2 and User = tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom1 + tAtom6->tAtom1 and Work<:source = tAtom4->tAtom3 + tAtom5->tAtom3 + tAtom6->tAtom3 }
assert Not_t5 { not t5 }
pred t7 { some disj tAtom0, tAtom1 : Id, tAtom2 : Institution, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and Institution = tAtom2 and Source = tAtom3 + tAtom2 and User = tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom0 + tAtom6->tAtom0 + tAtom6->tAtom1 and Work<:source = tAtom4->tAtom3 + tAtom5->tAtom3 + tAtom6->tAtom2 }
assert Not_t7 { not t7 }
pred t8 { some tAtom0 : Id, disj tAtom1, tAtom2 : User, tAtom3 : Work | Id = tAtom0 and no Institution and Source = tAtom1 + tAtom2 and User = tAtom1 + tAtom2 and Work = tAtom3 and User<:profile = tAtom2->tAtom3 and User<:visible = tAtom2->tAtom3 and Work<:ids = tAtom3->tAtom0 and Work<:source = tAtom3->tAtom1 }
assert Not_t8 { not t8 }
pred t0 { some disj tAtom0, tAtom1, tAtom2 : Id, disj tAtom3, tAtom4 : User, disj tAtom5, tAtom6, tAtom7 : Work | Id = tAtom0 + tAtom1 + tAtom2 and no Institution and Source = tAtom3 + tAtom4 and User = tAtom3 + tAtom4 and Work = tAtom5 + tAtom6 + tAtom7 and no User<:profile and User<:visible = tAtom4->tAtom7 and Work<:ids = tAtom5->tAtom2 + tAtom6->tAtom1 + tAtom6->tAtom2 + tAtom7->tAtom0 and Work<:source = tAtom5->tAtom4 + tAtom6->tAtom4 + tAtom7->tAtom3 }
assert Not_t0 { not t0 }
pred t1 { some disj tAtom0, tAtom1, tAtom2 : Id, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 + tAtom2 and no Institution and Source = tAtom3 and User = tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and Work<:ids = tAtom4->tAtom2 + tAtom5->tAtom1 + tAtom6->tAtom0 + tAtom6->tAtom2 and Work<:source = tAtom4->tAtom3 + tAtom5->tAtom3 + tAtom6->tAtom3 }
assert Not_t1 { not t1 }
pred t10 { some disj tAtom0, tAtom1 : Id, disj tAtom2, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and no Institution and Source = tAtom2 + tAtom3 and User = tAtom2 + tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom2->tAtom4 + tAtom2->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom2->tAtom4 + tAtom2->tAtom5 + tAtom2->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom1 + tAtom6->tAtom1 and Work<:source = tAtom4->tAtom2 + tAtom5->tAtom2 + tAtom6->tAtom2 }
assert Not_t10 { not t10 }
pred t3 { some disj tAtom0, tAtom1 : Id, tAtom2 : User, disj tAtom3, tAtom4, tAtom5 : Work | Id = tAtom0 + tAtom1 and no Institution and Source = tAtom2 and User = tAtom2 and Work = tAtom3 + tAtom4 + tAtom5 and User<:profile = tAtom2->tAtom3 + tAtom2->tAtom4 + tAtom2->tAtom5 and User<:visible = tAtom2->tAtom3 + tAtom2->tAtom4 + tAtom2->tAtom5 and Work<:ids = tAtom3->tAtom1 + tAtom4->tAtom1 + tAtom5->tAtom1 and Work<:source = tAtom3->tAtom2 + tAtom4->tAtom2 + tAtom5->tAtom2 }
assert Not_t3 { not t3 }
pred t4 { some tAtom0 : Id, tAtom1 : Institution, tAtom2 : User, disj tAtom3, tAtom4, tAtom5 : Work | Id = tAtom0 and Institution = tAtom1 and Source = tAtom2 + tAtom1 and User = tAtom2 and Work = tAtom3 + tAtom4 + tAtom5 and User<:profile = tAtom2->tAtom3 + tAtom2->tAtom4 + tAtom2->tAtom5 and User<:visible = tAtom2->tAtom3 + tAtom2->tAtom4 + tAtom2->tAtom5 and Work<:ids = tAtom3->tAtom0 + tAtom4->tAtom0 + tAtom5->tAtom0 and Work<:source = tAtom3->tAtom2 + tAtom4->tAtom2 + tAtom5->tAtom2 }
assert Not_t4 { not t4 }
pred t6 { some disj tAtom0, tAtom1 : Id, tAtom2 : Institution, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and Institution = tAtom2 and Source = tAtom3 + tAtom2 and User = tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom1 + tAtom6->tAtom0 and Work<:source = tAtom4->tAtom3 + tAtom5->tAtom3 + tAtom6->tAtom2 }
assert Not_t6 { not t6 }
pred t9 { some tAtom0 : Id, disj tAtom1, tAtom2 : User, disj tAtom3, tAtom4, tAtom5 : Work | Id = tAtom0 and no Institution and Source = tAtom1 + tAtom2 and User = tAtom1 + tAtom2 and Work = tAtom3 + tAtom4 + tAtom5 and User<:profile = tAtom1->tAtom3 + tAtom1->tAtom4 + tAtom2->tAtom5 and User<:visible = tAtom1->tAtom3 + tAtom1->tAtom4 + tAtom1->tAtom5 and Work<:ids = tAtom3->tAtom0 + tAtom4->tAtom0 + tAtom5->tAtom0 and Work<:source = tAtom3->tAtom1 + tAtom4->tAtom1 + tAtom5->tAtom1 }
assert Not_t9 { not t9 }
seen_t11: check Not_t11 for 3
seen_t2: run t2 for 3
seen_t5: run t5 for 3
seen_t7: run t7 for 3
seen_t8: check Not_t8 for 3
held_t0: run t0 for 3
held_t1: run t1 for 3
held_t10: check Not_t10 for 3
held_t3: run t3 for 3
held_t4: run t4 for 3
held_t6: run t6 for 3
held_t9: check Not_t9 for 3

pred t3 { some disj tAtom0, tAtom1 : Id, tAtom2 : Institution, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and Institution = tAtom2 and Source = tAtom3 + tAtom2 and User = tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom0 + tAtom6->tAtom0 + tAtom6->tAtom1 and Work<:source = tAtom4->tAtom3 + tAtom5->tAtom3 + tAtom6->tAtom2 }
assert Not_t3 { not t3 }
pred t5 { some tAtom0 : Id, disj tAtom1, tAtom2 : User, disj tAtom3, tAtom4, tAtom5 : Work | Id = tAtom0 and no Institution and Source = tAtom1 + tAtom2 and User = tAtom1 + tAtom2 and Work = tAtom3 + tAtom4 + tAtom5 and User<:profile = tAtom1->tAtom5 + tAtom2->tAtom3 + tAtom2->tAtom4 and User<:visible = tAtom1->tAtom3 + tAtom1->tAtom4 + tAtom2->tAtom5 and Work<:ids = tAtom3->tAtom0 + tAtom4->tAtom0 + tAtom5->tAtom0 and Work<:source = tAtom3->tAtom1 + tAtom4->tAtom1 + tAtom5->tAtom2 }
assert Not_t5 { not t5 }
pred t7 { some disj tAtom0, tAtom1 : Id, disj tAtom2, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and no Institution and Source = tAtom2 + tAtom3 and User = tAtom2 + tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom2->tAtom4 + tAtom2->tAtom5 + tAtom2->tAtom6 and User<:visible = tAtom2->tAtom5 + tAtom2->tAtom6 + tAtom3->tAtom4 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom1 + tAtom6->tAtom1 and Work<:source = tAtom4->tAtom2 + tAtom5->tAtom2 + tAtom6->tAtom2 }
assert Not_t7 { not t7 }
pred t0 { some tAtom0 : Id, tAtom1 : Institution, tAtom2 : User, disj tAtom3, tAtom4, tAtom5 : Work | Id = tAtom0 and Institution = tAtom1 and Source = tAtom2 + tAtom1 and User = tAtom2 and Work = tAtom3 + tAtom4 + tAtom5 and User<:profile = tAtom2->tAtom3 + tAtom2->tAtom4 + tAtom2->tAtom5 and User<:visible = tAtom2->tAtom3 + tAtom2->tAtom4 + tAtom2->tAtom5 and Work<:ids = tAtom3->tAtom0 + tAtom4->tAtom0 + tAtom5->tAtom0 and Work<:source = tAtom3->tAtom2 + tAtom4->tAtom2 + tAtom5->tAtom2 }
assert Not_t0 { not t0 }
pred t1 { some disj tAtom0, tAtom1 : Id, tAtom2 : Institution, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and Institution = tAtom2 and Source = tAtom3 + tAtom2 and User = tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom1 + tAtom6->tAtom1 and Work<:source = tAtom4->tAtom3 + tAtom5->tAtom3 + tAtom6->tAtom3 }
assert Not_t1 { not t1 }
pred t2 { some disj tAtom0, tAtom1 : Id, tAtom2 : Institution, tAtom3 : User, disj tAtom4, tAtom5, tAtom6 : Work | Id = tAtom0 + tAtom1 and Institution = tAtom2 and Source = tAtom3 + tAtom2 and User = tAtom3 and Work = tAtom4 + tAtom5 + tAtom6 and User<:profile = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and User<:visible = tAtom3->tAtom4 + tAtom3->tAtom5 + tAtom3->tAtom6 and Work<:ids = tAtom4->tAtom1 + tAtom5->tAtom1 + tAtom6->tAtom0 and Work<:source = tAtom4->tAtom3 + tAtom5->tAtom3 + tAtom6->tAtom2 }
assert Not_t2 { not t2 }
pred t4 { some tAtom0 : Id, tAtom1 : Institution, tAtom2 : User, tAtom3 : Work | Id = tAtom0 and Institution = tAtom1 and Source = tAtom1 + tAtom2 and User = tAtom2 and Work = tAtom3 and no User<:profile and User<:visible = tAtom2->tAtom3 and Work<:ids = tAtom3->tAtom0 and Work<:source = tAtom3->tAtom1 }
assert Not_t4 { not t4 }
pred t6 { some tAtom0 : Id, disj tAtom1, tAtom2 : User, disj tAtom3, tAtom4, tAtom5 : Work | Id = tAtom0 and no Institution and Source = tAtom1 + tAtom2 and User = tAtom1 + tAtom2 and Work = tAtom3 + tAtom4 + tAtom5 and User<:profile = tAtom1->tAtom3 + tAtom1->tAtom4 + tAtom1->tAtom5 and User<:visible = tAtom1->tAtom4 + tAtom1->tAtom5 + tAtom2->tAtom3 and Work<:ids = tAtom3->tAtom0 + tAtom4->tAtom0 + tAtom5->tAtom0 and Work<:source = tAtom3->tAtom1 + tAtom4->tAtom1 + tAtom5->tAtom1 }
assert Not_t6 { not t6 }
seen_t3: run t3 for 3
seen_t5: check Not_t5 for 3
seen_t7: check Not_t7 for 3
held_t0: run t0 for 3
held_t1: run t1 for 3
held_t2: run t2 for 3
held_t4: check Not_t4 for 3
held_t6: check Not_t6 for 3

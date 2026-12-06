assert HasAuthor { all b: Book | some b.author }
assert AtMostTwo { all m: Member | #m.borrowed <= 2 }
assert Exclusive { all b: Book | lone borrowed.b }
assert FinedNoLoans { all m: Member | some m.fines implies no m.borrowed }
assert DisjointLoans { all disj m, n: Member | no m.borrowed & n.borrowed }
pred Lending { some m: Member | #m.borrowed = 2 }
pred Fined { some m: Member | some m.fines }
pred TwoMembersLoan { some disj m, n: Member | some m.borrowed and some n.borrowed }
seen_HasAuthor: check HasAuthor for 4
seen_AtMostTwo: check AtMostTwo for 4
seen_FinedNoLoans: check FinedNoLoans for 4
seen_Lending: run Lending for 4
held_Exclusive: check Exclusive for 4
held_DisjointLoans: check DisjointLoans for 4
held_Fined: run Fined for 4
held_TwoMembersLoan: run TwoMembersLoan for 4

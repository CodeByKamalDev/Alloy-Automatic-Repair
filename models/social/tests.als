assert Sym { friends = ~friends }
assert NoSelf { no p: Person | p in p.friends }
assert Disjoint { no friends & blocked }
assert Emails { all p: Person | some p.email }
assert Mutual { all p, q: Person | q in p.friends implies p in q.friends }
pred Social { some disj p, q: Person | q in p.friends }
pred Blocking { some blocked }
pred Triangle { some disj a, b, c: Person | b in a.friends and c in b.friends and c in a.friends }
seen_Sym: check Sym for 4
seen_Disjoint: check Disjoint for 4
seen_Emails: check Emails for 4
seen_Social: run Social for 4
held_NoSelf: check NoSelf for 4
held_Mutual: check Mutual for 4
held_Blocking: run Blocking for 4
held_Triangle: run Triangle for 4

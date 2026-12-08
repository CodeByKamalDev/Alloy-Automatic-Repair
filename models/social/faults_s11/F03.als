sig Email {}
sig Person { friends: set Person, blocked: set Person, email: set Email }

fact Symmetric {
  friends = ~friends
}

fact Irreflexive {
  no p: Person | p in p.friends
}

fact NoBlockedFriends {
  some friends & blocked
}

fact HasEmail {
  all p: Person | some p.email
}

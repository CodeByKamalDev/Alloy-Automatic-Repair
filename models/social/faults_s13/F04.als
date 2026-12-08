sig Email {}
sig Person { friends: set Person, blocked: set Person, email: set Email }

fact Symmetric {
  friends = ~friends
}

fact Irreflexive {
  lone p: Person | p in p.friends
}

fact NoBlockedFriends {
  no friends & blocked
}

fact HasEmail {
  all p: Person | lone p.email
}

abstract sig Obj { parent: lone Dir }
sig File extends Obj {}
sig Dir extends Obj {}
one sig Root extends Dir {}

fact RootTop {
  no Root.parent
}

fact OthersHaveParent {
  some o: Obj - Root | one o.parent
}

fact Acyclic {
  no d: Dir | d in d.^parent
}

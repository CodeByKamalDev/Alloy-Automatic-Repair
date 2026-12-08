abstract sig Obj { parent: lone Dir }
sig File extends Obj {}
sig Dir extends Obj {}
one sig Root extends Dir {}

fact RootTop {
  no Root.parent
}

fact OthersHaveParent {
  all o: Obj - Root | one o.parent
}

fact Acyclic {
  some d: Dir | d in d.^parent
}

fact ReachRoot {
  all o: Obj - Root | Root in o.^parent
}

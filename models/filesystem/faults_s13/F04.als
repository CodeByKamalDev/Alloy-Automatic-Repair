abstract sig Obj { parent: lone Dir }
sig File extends Obj {}
sig Dir extends Obj {}
one sig Root extends Dir {}

fact RootTop {
  some Root.parent
}

fact OthersHaveParent {
  all o: Obj - Root | lone o.parent
}

fact Acyclic {
  no d: Dir | d in d.^parent
}

fact ReachRoot {
  all o: Obj - Root | Root in o.^parent
}

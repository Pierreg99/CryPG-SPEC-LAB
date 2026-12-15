abstract sig State {}
one sig Draft, Review, Approved, Rejected extends State {}
sig Workflow { edge: State -> State }
fact Allowed {
  all w: Workflow | w.edge in (Draft->Review + Review->Approved + Review->Rejected)
}
assert NoDirectApproval { all w: Workflow | Draft->Approved not in w.edge }
check NoDirectApproval for 4

abstract sig State {}
one sig Draft, Review, Approved, Rejected extends State {}
one sig Workflow { edge: State -> State }
fact Allowed {
  Workflow.edge = (Draft->Review + Review->Approved + Review->Rejected)
}
assert NoDirectApproval { Draft->Approved not in Workflow.edge }
check NoDirectApproval for 4
pred ApprovalReachable { Approved in Draft.^(Workflow.edge) }
run ApprovalReachable for 4
assert NeverApproved { Approved not in Draft.^(Workflow.edge) }
check NeverApproved for 4

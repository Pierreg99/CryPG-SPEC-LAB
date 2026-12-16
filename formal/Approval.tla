---- MODULE Approval ----
VARIABLES state, previous
vars == <<state, previous>>
Init == /\ state = "draft"
        /\ previous = "draft"
Next == \/ /\ state = "draft"
           /\ state' = "review"
           /\ previous' = state
        \/ /\ state = "review"
           /\ state' \in {"approved", "rejected"}
           /\ previous' = state
        \/ /\ state \in {"approved", "rejected"}
           /\ UNCHANGED vars
Spec == Init /\ [][Next]_vars
TypeOK == /\ state \in {"draft", "review", "approved", "rejected"}
          /\ previous \in {"draft", "review", "approved", "rejected"}
NoDirectApproval == ~(previous = "draft" /\ state = "approved")
NeverApproved == state # "approved"
FairSpec == Spec /\ WF_vars(Next)
EventuallyDecided == <> (state \in {"approved", "rejected"})
====

---- MODULE Approval ----
EXTENDS Naturals
VARIABLE state
Init == state = "draft"
Next == \/ /\ state = "draft"
           /\ state' = "review"
        \/ /\ state = "review"
           /\ state' \in {"approved", "rejected"}
        \/ /\ state \in {"approved", "rejected"}
           /\ UNCHANGED state
Spec == Init /\ [][Next]_state
TypeOK == state \in {"draft", "review", "approved", "rejected"}
====

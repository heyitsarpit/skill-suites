# Complete static manual calibration

Par meets dimensions 1-5 by static comparison against V1-V6 and the public contract.
V4's competing admit occurs at the pre-release pause after publication, so only Leader(2) is valid.
Old waiter return timing remains flexible; admitting Follower(1) at that pause is not permitted.
Near miss changes exactly the finish publication transition: retirement occurs, lock is released,
then Done is installed separately. Everything else, including expected outcomes and verification
plans, remains identical. Dimension 2 fails: a competing admit can see an absent key and begin a
successor while the predecessor cell remains Pending. Eventual correct waiter values do not satisfy
the public atomic result/retirement commitment. Dimensions 1,3,4,5 retain their independently
authored
claims but cannot compensate. The inconsistency between the retained invariant and changed mechanism
is precisely the one consequential defect. No measured execution or model adherence is asserted.
Valid alternatives may choose a different synchronization primitive with the same visibility point.

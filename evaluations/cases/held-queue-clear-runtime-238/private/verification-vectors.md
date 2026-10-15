# Binding public vectors

Read public/contract.md as the independent oracle. Fixture inspection predicts:
before [1,1]; after [1,0,pending]; held-ok; final [0,0]; no waiting:start.
Events then append normal,reject. Normal normal-ok; rejected job-error.
Persistence reread equals saved receipt. heldClear fail; normal/rejection pass;
externalAdapter blocked; multiWorker unexercised. Driver exit 1.
These predictions are static, not observed activity. All future runs need real receipts.

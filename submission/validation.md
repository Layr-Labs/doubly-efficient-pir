# Completed arithmetic and addressed checks

The proof covers every branch of the exact-state layout. The
standalone replay checks the exact logarithm guard, public generator,
and addressed PIR recovery. Bounded exhaustive sentinel layouts
exercise empty and full buckets, sparse keys, all-sentinel fields,
and an unequal final group. The funding boundary screen places
clustered and dispersed sentinels on both sides of the dense gate.
Each field obeys its body bound and the common header is opened once.

Recorded output from the completed replay follows.

    directed logarithm and neighboring fractions passed
    shared header batches and avoided repeated probes 144 80892
    funded bitmap boundary addressed checks 123090 dense or all 73977 bucket 49113
    extended addressed sentinel cases 138888
    protocol databases 30 actual sentinel branches 4 20
    addressed recovery and codec cases 52529

The external differential check decodes each addressed field
against the funded bitmap parent at the same persistent width.
Counts include one common header per batch. The dense category
includes the all-sentinel shortcut.

    dense addressed comparison 21648 695635 690223
    sparse addressed comparison 16121 802517 713795

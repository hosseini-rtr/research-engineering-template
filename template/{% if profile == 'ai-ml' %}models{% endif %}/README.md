# Models

Model registry notes: one file per model/version with architecture,
training configuration, dataset versions, metrics, and artifact location
(checkpoint digests; binaries stay out of Git by default).

Every trained model referenced by an experiment must be reproducible
from its recorded configuration + seed + data versions.

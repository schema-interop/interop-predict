# interop-predict overview

A tool for assessing whether described bioinformatics components can connect in a planned scenario. Predictions describe the support available in the metadata and the uncertainty that remains.

## Research topics

- [Bioinformatics](http://edamontology.org/topic_0091)
- [Workflows](http://edamontology.org/topic_0769)

## Programming languages

- Python >=3.12

## Functions and operations

- [Data retrieval](http://edamontology.org/operation_2422) - input: [Data](http://edamontology.org/data_0006) ([JSON](http://edamontology.org/format_3464) - Planned contract: component identities, connections, and optional execution context.); output: [Resource metadata](http://edamontology.org/data_2337) ([JSON](http://edamontology.org/format_3464))
- [Comparison](http://edamontology.org/operation_2424) - input: [Resource metadata](http://edamontology.org/data_2337); output: [Report](http://edamontology.org/data_2048) ([JSON](http://edamontology.org/format_3464))

## Interfaces

- Library (Stable)
- Command-line tool (Stable)

## Platform support

- Platform independent

# Command-line reference

## `fedskillgit demo`

```bash
fedskillgit demo [--output-dir PATH] [--config PATH]
```

With no config, the command generates self-contained synthetic inputs in the
output directory. This path works from a wheel and makes no network calls.

## `fedskillgit train`

```bash
fedskillgit train --config PATH
```

Starts or resumes a run. The output directory is defined by the config.
Existing state is loaded only when the semantic configuration identity matches.

## `fedskillgit eval`

```bash
fedskillgit eval --config PATH --skill PATH \
  --split validation|test [--output PATH]
```

Evaluates a frozen skill without modifying training state. `validation` uses
the exact reconstructed private-client partition. `test` evaluates the sealed
split once.

## `fedskillgit check-config`

```bash
fedskillgit check-config --config PATH [--require-data] [--json]
```

Checks paths, backend credentials, data loadability, and split disjointness.
Exit code is `0` for pass, `1` for failed health checks, and `2` for invalid
configuration or runtime errors.

## `fedskillgit --version`

Prints the installed package version.
